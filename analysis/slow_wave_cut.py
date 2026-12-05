"""How much of zeta's shortfall is due to slow waves that random matrices have and zeta cannot have?

Usage:
    python analysis/slow_wave_cut.py --out results/slow_wave_cut            (about 20 minutes)
    python analysis/slow_wave_cut.py --report results/slow_wave_cut         (rewrite the report from the saved JSON)

The displacement of zeta's zeros is a sum of waves, one per prime power, with frequency k log p / N0 cycles per
zero (see spectral_filter.py). The slowest is the wave of the prime 2, at nu_2 = log 2 / N0. Zeta has no wave
slower than that. CUE has waves at every frequency.

So for each window this script removes from CUE every wave slower than 0.98 nu_2 (just below the prime-2 line) and
compares (nu_2 is taken at the TOP of the window, where it is lowest, so that the cut lies below the prime-2 wave
everywhere in the window; this matters only for the wide lowest window):
    plain CUE  ->  CUE without those slow waves  ->  zeta.
The first step is the part of the shortfall that comes from waves zeta cannot have. As a check the same filter is
applied to zeta, which should not change (it has nothing there to remove).

The cut on the CUE side. A matrix of size N has waves only at the frequencies k/N, so a cut can only remove a whole
number m of them (k = 1 .. m). Each wave stands for a band of width 1/N, so "the m slowest waves removed" is a cut
at (m + 1/2)/N. With N = 256 that is a step of 0.004 cycles per zero, too coarse for cuts of 0.03 to 0.06: taking
the nearest step would misplace the cut by up to 4%, and the slow-wave part, which goes like the square of the
cut, by up to 8%. So CUE's B is measured for every m in the range needed, and its value at a window's cut is
interpolated linearly in (cut)^2 between the two neighbouring m, batch by batch.

B is measured from coil sizes rebuilt from the K nearest points on each side (zeros_only.py) and from the gaps.
"""
import argparse, json, math, os, sys, time
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):   # one math thread per worker process
    os.environ.setdefault(_v, '1')
import multiprocessing as mpc
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from zeros_only import WINDOWS, ROOT, load_window, unfolded, p_and_se
from spectral_filter import cue_task, zeta_task, highpass_seq, EDGE

FRACTION = 0.98                 # cut just below the prime-2 line
PREDICT = (1e11, 1e12, 1e13, 1e14)    # zero numbers for which the slow-wave part is also worked out
from fit_alpha import NEW_FROM  # windows from this zero number on were scanned after the predictions were written down
SIZES = ('gap', 'flat', 'reach')


def main():
    sys.stdout.reconfigure(errors='replace')
    from fit_alpha import n0_of_zero
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--procs', type=int, default=max(1, (os.cpu_count() or 4) - 4))
    ap.add_argument('--K', type=int, default=64)
    ap.add_argument('--samples', type=int, default=32)
    ap.add_argument('--cue-n', type=int, default=256)
    ap.add_argument('--cue-mats', type=int, default=4000)
    ap.add_argument('--block', type=int, default=40000)
    ap.add_argument('--only', default='', help='comma-separated window numbers (from 0); default all')
    a = ap.parse_args()
    K, N = a.K, a.cue_n
    t0 = time.time()
    wins = []
    for i, (name, _) in enumerate(WINDOWS):
        t, _, _, gap = load_window(i)
        n = len(t) - 1
        N0 = float(np.mean(np.log(t[EDGE:n - EDGE] / (2 * math.pi))))
        N0top = float(np.log(t[n - EDGE] / (2 * math.pi)))
        wins.append(dict(name=name, N0=N0, N0top=N0top, nu_cut=FRACTION * math.log(2) / N0top, t=t, gap=gap))
    if a.only:
        wins = [wins[int(v)] for v in a.only.split(',')]
    predict = [dict(zero=z, N0=n0_of_zero(z), nu_cut=FRACTION * math.log(2) / n0_of_zero(z)) for z in PREDICT]

    # the CUE side: every number m of removed waves that brackets one of the cuts
    def edge(m): return (m + 0.5) / N                               # cut that "the m slowest waves removed" stands for
    def m_below(nu): return int(math.floor(nu * N - 0.5))           # largest m with edge(m) <= nu
    need = [w['nu_cut'] for w in wins] + [p['nu_cut'] for p in predict]
    ms = list(range(max(1, min(m_below(v) for v in need)), max(m_below(v) for v in need) + 2))
    nus = [0.0] + [edge(m) for m in ms]

    res = dict(K=K, fraction=FRACTION, cue_N=N, windows=[])
    with mpc.Pool(a.procs) as pool:
        per = 100
        cue_jobs = pool.map_async(cue_task, [(11000 + i, N, per, K, a.samples, nus) for i in range(a.cue_mats // per)])
        for w in wins:
            t = w.pop('t')
            x = unfolded(t, w.pop('gap'))
            n = len(x) - 1
            u = x - x[0] - np.arange(len(x))
            centres = np.arange(EDGE, n - EDGE)
            rows = {}
            for label, nu in (('plain', 0.0), ('cut', w['nu_cut'])):
                xs = np.sort((x - x[0]) if nu == 0 else np.arange(len(x)) + highpass_seq(u, nu))
                g = np.diff(xs)
                gb = (g[centres] > g[centres - 1]) & (g[centres] > g[centres + 1])
                tasks = []
                for s in range(centres[0], centres[-1] + 1, a.block):
                    e = min(s + a.block, centres[-1] + 1)
                    tasks.append((xs[s - K:e + 1 + K], K, e - s + K, K, a.samples))
                parts = pool.map(zeta_task, tasks)
                row = {}
                for key, flags in (('gap', gb), ('flat', np.concatenate([p[0] for p in parts])), ('reach', np.concatenate([p[1] for p in parts]))):
                    p, se = p_and_se(flags)
                    row[key] = dict(B=1 / p - 1, se=se / p ** 2)
                rows[label] = row
            w['zeta'] = rows
            res['windows'].append(w)
            print(f"{w['name']}: done ({time.time() - t0:.0f} s)", flush=True)
        cj = cue_jobs.get()

    nb = len(cj)
    def batches(nu, j): return 1 / np.array([c[nu][j] for c in cj]) - 1          # B of each batch of matrices
    def pooled(nu, j): return float(1 / np.mean([c[nu][j] for c in cj]) - 1)      # B of all matrices together
    def sem(v): return float(np.std(v, ddof=1) / math.sqrt(nb))

    def at_cut(nu):
        """CUE's B with every wave slower than nu removed, and the slow-wave part (plain CUE minus that).
        Interpolated linearly in nu^2 between the two neighbouring numbers of removed waves. Plain and cut CUE are
        the same matrices, so the error of the part is that of the paired difference, batch by batch."""
        m = min(max(m_below(nu), ms[0]), ms[-2]); e0, e1 = edge(m), edge(m + 1)
        wgt = (nu ** 2 - e0 ** 2) / (e1 ** 2 - e0 ** 2)
        cut, part = {}, {}
        for j, key in enumerate(SIZES):
            b = (1 - wgt) * batches(e0, j) + wgt * batches(e1, j)
            B = (1 - wgt) * pooled(e0, j) + wgt * pooled(e1, j)
            cut[key] = dict(B=B, se=sem(b))
            part[key] = dict(d=pooled(0.0, j) - B, se=sem(batches(0.0, j) - b))
        return cut, part, dict(m=m, weight=wgt)

    res['cue_plain'] = {key: dict(B=pooled(0.0, j), se=sem(batches(0.0, j))) for j, key in enumerate(SIZES)}
    res['cue_lattice'] = []
    for m in ms:
        row = dict(m=m, cut=edge(m))
        for j, key in enumerate(SIZES):
            row[key] = dict(B=pooled(edge(m), j), se=sem(batches(edge(m), j)),
                            part=pooled(0.0, j) - pooled(edge(m), j), part_se=sem(batches(0.0, j) - batches(edge(m), j)))
        res['cue_lattice'].append(row)
    for w in res['windows']:
        w['cue_cut'], w['part'], w['interp'] = at_cut(w['nu_cut'])
    for p in predict:
        _, p['part'], p['interp'] = at_cut(p['nu_cut'])
    res['predict'] = predict
    res['cue_coils'] = int(nb * per * N)
    json.dump(res, open(a.out + '.json', 'w'), indent=1)
    write_report(res, a.out)


def write_report(res, out):
    NL = chr(10)
    W = res['windows']; LAT = res['cue_lattice']; N = res['cue_N']
    lines = ["# Slow waves that random matrices have and zeta cannot have", "",
             f"For each window, every wave slower than {res['fraction']:g} × log 2 / N₀ cycles per zero (just below the prime-2 wave, zeta's slowest; N₀ taken at the top of the window) "
             f"is removed from the CUE eigenangles (matrix size {N}, {res['cue_coils']:,} coils). The same filter applied to zeta is the check: "
             f"it should change nothing. Coil sizes are rebuilt from the {res['K']} nearest points on each side (see `analysis/slow_wave_cut.py`).", "",
             f"**The cut on the CUE side.** A matrix of size {N} has waves only at the frequencies k/{N}, so only a whole number m of them can be removed. "
             f"Removing the m slowest stands for a cut at (m + ½)/{N}. CUE's B is measured for every m needed (table at the end), and its value at a window's cut "
             "is interpolated linearly in (cut)² between the two neighbouring m.", ""]
    for key, title in (('flat', 'rebuilt flat length'), ('reach', 'rebuilt reach'), ('gap', 'the gaps')):
        c = res['cue_plain'][key]
        lines += [f"## B from {title}", "",
                  f"Plain CUE: {c['B']:.4f} ± {c['se']:.4f}.", "",
                  "| window | N₀ | cut, cycles per zero | zeta | zeta after the same cut (check) | CUE without the slow waves | shortfall | part due to the slow waves | share | remainder |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        for w in W:
            z, zc, cc, pt = w['zeta']['plain'][key], w['zeta']['cut'][key], w['cue_cut'][key], w['part'][key]
            short = c['B'] - z['B']; rem = cc['B'] - z['B']
            lines.append(f"| {w['name']} | {w['N0']:.2f} | {w['nu_cut']:.4f} | {z['B']:.4f} ± {z['se']:.4f} | {zc['B']:.4f} | {cc['B']:.4f} ± {cc['se']:.4f} | "
                         f"{short:.4f} | {pt['d']:.4f} ± {pt['se']:.4f} | {pt['d'] / short:.0%} | {rem:.4f} ± {math.hypot(cc['se'], z['se']):.4f} |")
        moved = max(abs(w['zeta']['cut'][key]['B'] - w['zeta']['plain'][key]['B']) for w in W)
        q, dev = part_law(res, key)
        x = np.array([1 / w['N0'] ** 2 for w in W]); y = np.array([w['part'][key]['d'] for w in W])
        coef = float((x * y).sum() / (x * x).sum())
        lines += ["", f"- **Check:** the same cut changes zeta's B by at most {moved:.4f} in any window.",
                  "- **Error of the slow-wave part:** that of a paired difference, since plain and cut CUE are the same matrices.",
                  f"- **How it scales:** over the {len(LAT)} measured numbers of removed waves (table at the end) the part is close to {q:.2f} × (cut)², "
                  f"with a largest deviation of {dev:.4f}. With the cut at {res['fraction']:g} × log 2 / N₀ that is "
                  f"{q * (res['fraction'] * math.log(2)) ** 2:.2f} / N₀², N₀ being taken at the top of the window.",
                  f"- **Against the mean N₀ of each window** (the one used in the fits of the shortfall): the {len(W)} parts above are close to "
                  f"{coef:.2f} / N₀², with a largest deviation of {np.abs(y - coef * x).max():.4f}. The two coefficients differ because the lowest window is wide.", ""]
    lines += remainder_section(res)
    lines += ["## CUE with its m slowest waves removed", "",
              "The measurements behind the interpolation. \"Part\" is plain CUE minus this row (paired error).", "",
              "| m | cut = (m + ½)/N | flat: B | flat: part | reach: B | reach: part | gaps: B | gaps: part |", "|---|---|---|---|---|---|---|---|"]
    for r in LAT:
        lines.append(f"| {r['m']} | {r['cut']:.4f} | " + " | ".join(
            f"{r[k]['B']:.4f} ± {r[k]['se']:.4f} | {r[k]['part']:.4f} ± {r[k]['part_se']:.4f}" for k in ('flat', 'reach', 'gap')) + " |")
    lines.append("")
    open(out + '.md', 'w', encoding='utf-8').write(NL.join(lines) + NL)
    print(NL.join(lines))


def part_law(res, key):
    """Least-squares q in: slow-wave part = q * cut^2, over the measured numbers of removed waves; and the largest deviation."""
    e = np.array([r['cut'] for r in res['cue_lattice']]); d = np.array([r[key]['part'] for r in res['cue_lattice']])
    q = float((e ** 2 * d).sum() / (e ** 4).sum())
    return q, float(np.abs(d - q * e ** 2).max())


def true_rows(res, key):
    """The rows of results/phase2_<key>.json that go with res['windows'], in the same order.
    None if they do not line up (a partial run with --only)."""
    T = sorted(json.load(open(os.path.join(ROOT, 'results', f'phase2_{key}.json'))), key=lambda r: r['N0'])
    return T if len(T) == len(res['windows']) else None


def lower_windows(res, below=NEW_FROM):
    """Indices of the windows that lie below zero number `below` (default NEW_FROM: the ones the predictions for
    #10^12 were made from)."""
    from fit_alpha import n0_of_zero
    top = n0_of_zero(below)
    return [i for i, w in enumerate(res['windows']) if w['N0top'] < top]


def two_part(res, key, lower_only=False, below=None):
    """The two-part picture on the scanner's own values of B (results/phase2_<key>.json):
    B plus the slow-wave part of its window should be one level L, so that B(N0) = L - q * (fraction * log 2 / N0)^2.
    lower_only: use only the windows below zero number NEW_FROM. That is the sample the predictions for #10^12 were
    made from, so with it this returns what draft 2 of the note had.
    below: use only the windows below that zero number (10**13 gives the nine windows of draft 3).
    Returns L with its error from zeta (se_zeta), from the CUE sample behind the slow-wave parts (se_cue; they all
    come from one sample, so their errors are taken as fully shared between windows) and both together (se),
    the chi-square of "one level" (zeta errors only), and q from part_law."""
    T = true_rows(res, key)
    if T is None:
        return None
    idx = lower_windows(res, below) if below else lower_windows(res) if lower_only else list(range(len(T)))
    W = [res['windows'][i] for i in idx]; T = [T[i] for i in idx]
    part = np.array([w['part'][key]['d'] for w in W]); part_se = np.array([w['part'][key]['se'] for w in W])
    Bt = np.array([r['B'] for r in T]); st = np.array([r['se_B'] for r in T])
    Lw = Bt + part; w2 = 1 / st ** 2
    L = float((w2 * Lw).sum() / w2.sum()); se_z = float(1 / math.sqrt(w2.sum()))
    se_c = float((w2 * part_se).sum() / w2.sum())
    return dict(L=L, se_zeta=se_z, se_cue=se_c, se=math.hypot(se_z, se_c), chi2=float((w2 * (Lw - L) ** 2).sum()),
                dof=len(W) - 1, n=len(W), q=part_law(res, key)[0])


def remainder_section(res):
    """Does the remainder change with height? The windows below zero #10^12 first (the analysis was made on them),
    then each later window against them, then the windows below zero #10^13 (what the note had before the window
    there was scanned), then all windows together."""
    from cuelimit import cue_limit
    from fit_alpha import chi2_sf, gls, cue_limit as limit_pair, TESTS, PREDICTED_IN, zero_name
    W = res['windows']
    C = json.load(open(os.path.join(ROOT, 'results', 'cue.json')))
    N0 = np.array([w['N0'] for w in W])
    low = lower_windows(res); new = [i for i in range(len(W)) if i not in low]
    # later test stages: the windows below zero #10^13 were what the note had when the window there was scanned
    stages = [(T, lower_windows(res, T)) for T in TESTS if T > NEW_FROM]
    stages = [(T, idx) for T, idx in stages if len(low) < len(idx) < len(W)]
    # the sections of the note that recorded the predictions for the later windows, as "6 and 10" or "6, 10 and 11"
    sec = [str(PREDICTED_IN[T]) for T in TESTS][:max(len(new), 1)]
    secs = sec[0] if len(sec) == 1 else ', '.join(sec[:-1]) + ' and ' + sec[-1]
    lines = ["## The remainder: does it change with height?", "",
             "The windows below zero #10¹² are the ones this analysis was first made on. " +
             ("The window from #10¹² was scanned afterwards, as a test of what the analysis predicted (note, section 6). "
              "So the lower windows come first here, then the new window against them, then all windows together." if len(new) < 2 else
              "The windows from #10¹² on were scanned afterwards, as tests of what the note predicted (its sections " + secs + "). "
              "So the lower windows come first here, then each later window against them, then all windows together."), "",
             "The errors of the remainder are partly shared between windows (the same CUE sample is used for every cut), so the trend "
             "tests below are, if anything, conservative.", ""]
    for key, title in (('flat', 'flat length'), ('reach', 'reach'), ('gap', 'gaps')):
        rem = np.array([w['cue_cut'][key]['B'] - w['zeta']['plain'][key]['B'] for w in W])
        zse = np.array([w['zeta']['plain'][key]['se'] for w in W])
        pse = np.array([w['part'][key]['se'] for w in W])
        se = np.array([math.hypot(w['cue_cut'][key]['se'], w['zeta']['plain'][key]['se']) for w in W])

        def level_and_trend(idx):
            r, s, x = rem[idx], se[idx], N0[idx]
            wt = 1 / s ** 2
            mean = float((wt * r).sum() / wt.sum()); mean_se = float(1 / math.sqrt(wt.sum()))
            chi_const = float((wt * (r - mean) ** 2).sum())
            # power law rem = c / N0^beta: weighted regression of log(rem) on log(N0)
            lx, ly, lw = np.log(x), np.log(r), (r / s) ** 2
            X = np.vstack([np.ones_like(lx), lx]).T
            cov = np.linalg.inv(X.T @ (X * lw[:, None])); beta = cov @ X.T @ (lw * ly)
            # the same mean, with the part of its error that comes from zeta alone, and the mean error of the slow-wave parts
            mean_zse = float(math.sqrt((wt ** 2 * zse[idx] ** 2).sum()) / wt.sum())
            return mean, mean_se, chi_const, -float(beta[1]), float(math.sqrt(cov[1, 1])), mean_zse, float((wt * pse[idx]).sum() / wt.sum())

        def level_lines(idx, what):
            mean, mean_se, chi_const, b_pow, b_se, _, _ = level_and_trend(idx)
            return [f"- **Remainder, weighted mean over {what}:** {mean:.4f} ± {mean_se:.4f}. A constant fits with χ² = {chi_const:.1f} "
                    f"for {len(idx) - 1} degrees of freedom (probability {chi2_sf(chi_const, len(idx) - 1):.2g}).",
                    f"- **Trend over {what}:** fitting remainder ∝ N₀^(−β) gives β = {b_pow:.2f} ± {b_se:.2f}. β = 0 means no change with height; β = 1 would be a 1/N₀ decay."]

        lines += [f"### {title}", ""]
        lines += level_lines(low, f"the {len(low)} windows below zero #10¹²" if new else f"the {len(low)} windows")
        if new:
            mean, _, _, _, _, mean_zse, mean_pse = level_and_trend(low)
            for i in new:
                # zeta's errors are independent between windows; the CUE errors are shared, and only the slow-wave parts differ
                e = math.sqrt(zse[i] ** 2 + mean_zse ** 2 + max(pse[i], mean_pse) ** 2)
                lines.append(f"- **The window {W[i]['name']}** (N₀ = {N0[i]:.2f}): remainder {rem[i]:.4f} ± {se[i]:.4f}. That is {rem[i] - mean:+.4f} ± {e:.4f} "
                             f"against the mean of the lower windows ({(rem[i] - mean) / e:+.1f} standard errors). The error of this difference leaves out what "
                             "the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.")
            for Ts, idx in stages:
                lines += level_lines(idx, f"the {len(idx)} windows below zero #{zero_name(Ts)}")
            lines += level_lines(list(range(len(W))), f"all {len(W)} windows")
        T = None if key == 'gap' else true_rows(res, key)
        if T is None:
            lines.append("")
            continue
        tp = two_part(res, key, lower_only=True)
        L, L_tot = tp['L'], tp['se']
        lim = cue_limit(C, key)
        lines += [f"- **The same picture on the true values of B** (`phase2_{key}.json`, the {tp['n']} windows below zero #10¹²): "
                  "B plus the slow-wave part of its window should be one number. "
                  f"It is {L:.4f} ± {L_tot:.4f} (± {tp['se_zeta']:.4f} from zeta and ± {tp['se_cue']:.4f} from the CUE sample behind the slow-wave parts, "
                  f"taken as shared by all windows), with χ² = {tp['chi2']:.1f} for {tp['dof']} degrees of freedom (probability {chi2_sf(tp['chi2'], tp['dof']):.2g}). "
                  f"That is {lim['Binf'] - L:.4f} ± {math.hypot(lim['se'], L_tot):.4f} below the CUE limit {lim['Binf']:.4f}.",
                  "- **What this two-part picture predicts higher up** (true B = that number minus the slow-wave part measured for the cut at that height, "
                  "assuming the remainder stays where it is):"]
        for p in res['predict']:
            pc, ps_ = p['part'][key]['d'], p['part'][key]['se']
            e = math.hypot(tp['se_zeta'], max(tp['se_cue'], ps_))          # the CUE errors are shared, not independent
            lines.append(f"  - zero #10^{int(round(math.log10(p['zero'])))} (N₀ = {p['N0']:.2f}, cut {p['nu_cut']:.4f}): slow-wave part {pc:.4f} ± {ps_:.4f}, "
                         f"B = {L - pc:.4f} ± {e:.4f}, shortfall {lim['Binf'] - L + pc:.4f} ± {math.hypot(lim['se'], e):.4f}.")
        for i in new:
            r, w = T[i], W[i]
            pc, ps_ = w['part'][key]['d'], w['part'][key]['se']
            S = r['B'] + pc
            e = math.sqrt(r['se_B'] ** 2 + tp['se_zeta'] ** 2 + max(tp['se_cue'], ps_) ** 2)
            lines.append(f"- **The window {w['name']} on the true values:** B = {r['B']:.4f} ± {r['se_B']:.4f}, slow-wave part {pc:.4f} ± {ps_:.4f}, "
                         f"together {S:.4f}. That is {S - L:+.4f} ± {e:.4f} against the level of the lower windows ({(S - L) / e:+.1f} standard errors). "
                         f"The remainder there is {lim['Binf'] - S:.4f} ± {math.sqrt(r['se_B'] ** 2 + ps_ ** 2 + lim['se'] ** 2):.4f}, "
                         f"against {lim['Binf'] - L:.4f} ± {math.hypot(lim['se'], L_tot):.4f} in the lower windows.")
        if new:
            for Ts, idx in stages:
                ts = two_part(res, key, below=Ts)
                lines.append(f"- **One level for the {ts['n']} windows below zero #{zero_name(Ts)}:** {ts['L']:.4f} ± {ts['se']:.4f}, with χ² = {ts['chi2']:.1f} "
                             f"for {ts['dof']} degrees of freedom (probability {chi2_sf(ts['chi2'], ts['dof']):.2g}).")
            ta = two_part(res, key)
            lines.append(f"- **One level for all {ta['n']} windows:** {ta['L']:.4f} ± {ta['se']:.4f}, with χ² = {ta['chi2']:.1f} for {ta['dof']} degrees of freedom "
                         f"(probability {chi2_sf(ta['chi2'], ta['dof']):.2g}).")
        # the remainder on the true values in each window, and what a 1/N0 law for the whole shortfall makes of it
        Binf, Binf_se = limit_pair(C, key)
        Tl = [T[i] for i in low]
        n0l = np.array([r['N0'] for r in Tl]); dl = Binf - np.array([r['B'] for r in Tl])
        covl = np.diag(np.array([r['se_B'] for r in Tl]) ** 2) + Binf_se ** 2
        beta, _, _ = gls(np.vstack([n0l ** -1.0, n0l ** -2.0]).T, dl, covl)
        lines += ["", f"**The remainder on the true values, window by window ({title}).** Remainder = CUE limit − B − slow-wave part. "
                  f"The last column is what the form a/N₀ + b/N₀² for the whole shortfall, fitted to the {len(low)} windows below zero #10¹² "
                  f"(a = {beta[0]:.3f}, b = {beta[1]:.2f}), leaves after the slow-wave part of the same window is taken off.", "",
                  "| window | N₀ | shortfall (true B) | slow-wave part | remainder | remainder implied by a/N₀ + b/N₀² |", "|---|---|---|---|---|---|"]
        for r, w in zip(T, W):
            pc, ps_ = w['part'][key]['d'], w['part'][key]['se']
            d = Binf - r['B']
            lines.append(f"| {w['name']} | {r['N0']:.2f} | {d:.4f} ± {math.hypot(r['se_B'], Binf_se):.4f} | {pc:.4f} ± {ps_:.4f} | "
                         f"{d - pc:.4f} ± {math.sqrt(r['se_B'] ** 2 + ps_ ** 2 + Binf_se ** 2):.4f} | {beta[0] / r['N0'] + beta[1] / r['N0'] ** 2 - pc:.4f} |")
        lines.append("")
    return lines


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--report':
        sys.stdout.reconfigure(errors='replace')
        write_report(json.load(open(sys.argv[2] + '.json')), sys.argv[2])
    else:
        main()
