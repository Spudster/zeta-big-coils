"""How local is zeta's deviation from random matrices? Coil sizes rebuilt from the nearest zeros only.

Usage:
    python analysis/zeros_only.py --out results/zeros_only            (all windows and CUE; about a quarter of an hour)

Background. Z(t) is determined by its zeros, so rebuilding coil sizes from ALL zeros must reproduce B. The question
with content is how many nearby zeros are needed. For each coil k and each K we use only the zeros k-K .. k+1+K
(K on each side of the coil), in unfolded units (mean spacing 1), and replace all other zeros by a uniform
background of density 1:

    log|F(u)| = sum_{j=k-K}^{k+1+K} log|u - x_j|  -  (u-a)(log(u-a) - 1)  -  (b-u)(log(b-u) - 1),
    a = x_{k-K} - 1/2,  b = x_{k+1+K} + 1/2.

The two background terms are minus the integral of log|u - v| over a < v < b: a uniform density over the whole
line contributes a constant, so the zeros outside (a, b) contribute that constant minus the integral over (a, b).
Without them a truncated product would be biased towards larger neighbours. Coil k is "big" if its size is larger
than the sizes of coils k-1 and k+1, all three computed from the SAME set of zeros. Sizes: reach = max |F|, and
flat length = length of the curve F(u) e^{-i pi u} (theta advances by pi per unit of unfolded length).

The same construction is applied to CUE eigenangles (matrix size --cue-n, close to the large-N limit). The
difference between CUE and zeta at each K shows over what range of zeros the deviation builds up. K = 1 uses four
zeros; large K must approach the true-Z values.
"""
import argparse, json, math, os, sys, time
# One math-library thread per process: this script runs many worker processes, and letting each of them start a
# full set of BLAS threads (for the CUE eigenvalue step) makes them fight over the cores. Must precede numpy.
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
import multiprocessing as mpc
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZF = os.path.join(ROOT, '..', 'ZetaFunction', 'data')
DATA = os.path.join(ROOT, 'data')
WINDOWS = [
    ('zeros 1–500k', [os.path.join(ZF, 'coils1m_part1.zip')]),
    ('zeros 500k–1M', [os.path.join(ZF, 'coils1m_part2.zip')]),
    ('from #10⁷', [os.path.join(ZF, 'coils1e7.zip'), os.path.join(DATA, 'z1e7b.csv')]),
    ('from #3×10⁷', [os.path.join(DATA, 'z3e7.csv')]),
    ('from #10⁸', [os.path.join(ZF, 'coils1e8.zip'), os.path.join(DATA, 'z1e8b.csv')]),
    ('from #3×10⁸', [os.path.join(DATA, 'z3e8.csv')]),
    ('from #10⁹', [os.path.join(DATA, 'z1e9.csv')]),
    ('from #10¹⁰', [os.path.join(DATA, 'z1e10.csv')]),
    ('from #10¹²', [os.path.join(DATA, f'p1e12{c}.csv') for c in 'abcdefghijklmnopqrst']),   # analysis/precise_scan.py
    ('from #10¹³', [os.path.join(DATA, f'p1e13{c}.csv') for c in 'abcdefghijklmnopqrst']),   # the same
    ('from #10¹⁴', [os.path.join(DATA, f'p1e14{c}.csv') for c in 'abcdefghijklmnopqrst']),   # the same
]
K_LIST = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 100]


def theta(t):
    return t / 2 * np.log(t / (2 * math.pi)) - t / 2 - math.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)


def unfolded(t, gap):
    """Unfolded positions of the zeros of a window (mean spacing 1), up to a constant shift.
    Normally theta(t)/pi. Near zero #10^12 a double cannot hold t to the six decimals of the data files: its last
    bit is 3e-5 there, which is 1e-4 mean spacings. So above t = 1e11 the positions are built up from the file's
    unfolded gaps instead (each good to 5e-7), counted from the first zero of the window. Everything that uses
    these positions depends on differences only."""
    if t[0] < 1e11:
        return theta(t) / math.pi
    return np.concatenate([[0.0], np.cumsum(gap)])


def load_window(i):
    """Zeros (heights t, n+1 of them), true flat lengths and reaches (n) of window i. Cached in data/."""
    cache = os.path.join(DATA, f'zeros_cache_{i}.npz')
    if os.path.exists(cache):
        z = np.load(cache)
        return z['t'], z['flat'], z['reach'], z['gap']
    from stats import load
    ts, fl, re, gp = [], [], [], []
    last = None
    for p in WINDOWS[i][1]:
        header, cols, arr = load(p)
        if last is not None and int(arr[0, cols['coil_start_zero']]) != last + 1:
            sys.exit(f'cannot join {p}: gap in coil numbers')
        last = int(arr[-1, cols['coil_start_zero']])
        ts.append(arr[:, cols['start_t']]); fl.append(arr[:, cols['flat_length']]); re.append(arr[:, cols['reach']])
        gp.append(arr[:, cols['unfolded_gap']]); end_last = arr[-1, cols['end_t']]
    t = np.concatenate(ts + [np.array([end_last])])
    out = (t, np.concatenate(fl), np.concatenate(re), np.concatenate(gp))
    np.savez(cache, t=out[0], flat=out[1], reach=out[2], gap=out[3])
    return out


def surrogate_flags(x, centers, K_list=K_LIST, M=32):
    """x: sorted unfolded positions. centers: indices k of coils (x[k], x[k+1]); needs k - Kmax >= 0 and
    k + 1 + Kmax < len(x). Returns {K: (big by flat length, big by reach)} as boolean arrays over centers."""
    k = np.asarray(centers)
    Kmax, Kset = max(K_list), set(K_list)
    x0 = x[k]                                            # local coordinates: precision and phases
    frac = np.arange(1, M) / M
    U = np.empty((len(k), 3, M - 1))
    for c in range(3):                                   # coils k-1, k, k+1
        lo, hi = x[k - 1 + c] - x0, x[k + c] - x0
        U[:, c, :] = lo[:, None] + (hi - lo)[:, None] * frac[None, :]
    L = np.zeros_like(U)
    phase = np.exp(-1j * math.pi * U)
    out = {}
    for K in range(1, Kmax + 1):
        for m in ((-1, 0, 1, 2) if K == 1 else (-K, K + 1)):
            L += np.log(np.abs(U - (x[k + m] - x0)[:, None, None]))
        if K in Kset:
            ua = U - (x[k - K] - x0 - 0.5)[:, None, None]
            ub = (x[k + 1 + K] - x0 + 0.5)[:, None, None] - U
            logF = L - ua * (np.log(ua) - 1) - ub * (np.log(ub) - 1)
            logF -= logF.max(axis=(1, 2), keepdims=True)
            F = np.exp(logF)
            reach = F.max(axis=2)
            P = F * phase
            flat = np.abs(P[:, :, 0]) + np.abs(np.diff(P, axis=2)).sum(axis=2) + np.abs(P[:, :, -1])
            out[K] = ((flat[:, 1] > flat[:, 0]) & (flat[:, 1] > flat[:, 2]),
                      (reach[:, 1] > reach[:, 0]) & (reach[:, 1] > reach[:, 2]))
    return out


def zeta_task(args):
    x, lo, hi, K_list, M = args                          # x is a padded slice; centres lo..hi-1 index into it
    fl = surrogate_flags(x, np.arange(lo, hi), K_list, M)
    return {K: (v[0], v[1]) for K, v in fl.items()}


def cue_task(args):
    seed, N, nmat, K_list, M = args
    from cue import haar_angles
    rng = np.random.default_rng(seed)
    th = haar_angles(N, nmat, rng)
    xu = th * N / (2 * math.pi)                          # unfolded, period N
    X = np.concatenate([xu - N, xu, xu + N], axis=1) + (10.0 * N) * np.arange(nmat)[:, None]
    centers = (np.arange(nmat)[:, None] * 3 * N + np.arange(N, 2 * N)[None, :]).ravel()
    fl = surrogate_flags(X.ravel(), centers, K_list, M)
    gaps = np.diff(np.concatenate([xu, xu[:, :1] + N], axis=1), axis=1)
    gbig = (gaps > np.roll(gaps, 1, axis=1)) & (gaps > np.roll(gaps, -1, axis=1))
    return {K: (float(v[0].mean()), float(v[1].mean())) for K, v in fl.items()}, float(gbig.mean())


def p_and_se(flags, block=1000):
    """Fraction of True and its standard error from the spread of block means (neighbouring coils are correlated)."""
    nb = len(flags) // block
    bm = flags[:nb * block].reshape(nb, block).mean(axis=1)
    return float(flags.mean()), float(bm.std(ddof=1) / math.sqrt(nb))


def main():
    sys.stdout.reconfigure(errors='replace')   # Windows consoles default to cp1252; window names have superscripts
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--procs', type=int, default=max(1, (os.cpu_count() or 4) - 4))
    ap.add_argument('--samples', type=int, default=32, help='steps per coil')
    ap.add_argument('--cue-n', type=int, default=256)
    ap.add_argument('--cue-mats', type=int, default=4000, help='number of CUE matrices (coils = mats x N)')
    ap.add_argument('--block', type=int, default=40000, help='coils per worker task')
    a = ap.parse_args()
    Kmax = max(K_LIST)
    res = {'K': K_LIST, 'samples': a.samples, 'windows': [], 'cue': {}}
    t0 = time.time()
    with mpc.Pool(a.procs) as pool:
        # CUE first (queued; results collected at the end)
        per = 100
        cue_jobs = pool.map_async(cue_task, [(5000 + i, a.cue_n, per, K_LIST, a.samples) for i in range(a.cue_mats // per)])
        for i, (name, _) in enumerate(WINDOWS):
            t, flat, reach, gap = load_window(i)
            n = len(flat)
            x = unfolded(t, gap)
            centres = np.arange(Kmax, n - Kmax)           # k - Kmax >= 0, k + 1 + Kmax <= n
            tasks = []
            for s in range(centres[0], centres[-1] + 1, a.block):
                e = min(s + a.block, centres[-1] + 1)
                pad_lo = s - Kmax
                tasks.append((x[pad_lo:e + 1 + Kmax], s - pad_lo, e - pad_lo, K_LIST, a.samples))
            parts = pool.map(zeta_task, tasks)
            true_big = {'flat': (flat[centres] > flat[centres - 1]) & (flat[centres] > flat[centres + 1]),
                        'reach': (reach[centres] > reach[centres - 1]) & (reach[centres] > reach[centres + 1])}
            w = dict(name=name, n=int(len(centres)), N0=float(np.mean(np.log(t[centres] / (2 * math.pi)))), flat={}, reach={})
            for si, sname in enumerate(('flat', 'reach')):
                p, se = p_and_se(true_big[sname])
                w[sname]['true'] = dict(B=1 / p - 1, se=se / p ** 2)
                for K in K_LIST:
                    f = np.concatenate([pt[K][si] for pt in parts])
                    p, se = p_and_se(f)
                    w[sname][str(K)] = dict(B=1 / p - 1, se=se / p ** 2, agree=float((f == true_big[sname]).mean()))
            g = gap[centres]
            p, se = p_and_se((g > gap[centres - 1]) & (g > gap[centres + 1]))
            w['gap'] = dict(B=1 / p - 1, se=se / p ** 2)
            res['windows'].append(w)
            print(f"{name}: {len(centres):,} coils done ({time.time() - t0:.0f} s)", flush=True)
        cj = cue_jobs.get()
    for si, sname in enumerate(('flat', 'reach')):
        res['cue'][sname] = {}
        for K in K_LIST:
            ps = np.array([c[0][K][si] for c in cj]); B = 1 / ps - 1
            res['cue'][sname][str(K)] = dict(B=float(1 / ps.mean() - 1), se=float(B.std(ddof=1) / math.sqrt(len(B))))
    ps = np.array([c[1] for c in cj]); B = 1 / ps - 1
    res['cue']['gap'] = dict(B=float(1 / ps.mean() - 1), se=float(B.std(ddof=1) / math.sqrt(len(B))))
    res['cue']['N'] = a.cue_n; res['cue']['coils'] = int(len(cj) * per * a.cue_n)
    json.dump(res, open(a.out + '.json', 'w'), indent=1)
    write_report(res, a.out)


def write_report(res, out):
    from cuelimit import cue_limit
    C = json.load(open(os.path.join(ROOT, 'results', 'cue.json')))
    W = res['windows']
    lines = ["# Coil sizes rebuilt from the nearest zeros only", "",
             f"Each coil is rebuilt from the K zeros on each side of it plus a uniform background (see `analysis/zeros_only.py`), "
             f"{res['samples']} steps per coil. CUE: matrix size {res['cue']['N']}, {res['cue']['coils']:,} coils. "
             "\"true Z\" is the value from the real function (the scanner for zeta, the large-N limit for CUE).", ""]
    for sname, title in (('flat', 'flat length'), ('reach', 'reach')):
        lim = cue_limit(C, sname)
        lines += [f"## B from {title}", "",
                  "| K | CUE | " + " | ".join(f"{w['name']} (N₀ {w['N0']:.1f})" for w in W) + " |",
                  "|---|---|" + "---|" * len(W)]
        for K in res['K']:
            c = res['cue'][sname][str(K)]
            lines.append(f"| {K} | {c['B']:.4f} ± {c['se']:.4f} | " + " | ".join(f"{w[sname][str(K)]['B']:.4f} ± {w[sname][str(K)]['se']:.4f}" for w in W) + " |")
        lines.append(f"| true Z | {lim['Binf']:.4f} ± {lim['se']:.4f} | " + " | ".join(f"{w[sname]['true']['B']:.4f} ± {w[sname]['true']['se']:.4f}" for w in W) + " |")
        lines += ["", f"### Shortfall, CUE minus zeta, from {title}", "",
                  "| K | " + " | ".join(w['name'] for w in W) + " |", "|---|" + "---|" * len(W)]
        for K in res['K']:
            c = res['cue'][sname][str(K)]
            lines.append(f"| {K} | " + " | ".join(f"{c['B'] - w[sname][str(K)]['B']:.4f} ± {math.hypot(c['se'], w[sname][str(K)]['se']):.4f}" for w in W) + " |")
        lines.append("| true Z | " + " | ".join(f"{lim['Binf'] - w[sname]['true']['B']:.4f} ± {math.hypot(lim['se'], w[sname]['true']['se']):.4f}" for w in W) + " |")
        # how much of the true shortfall is present at each K, and how much the rebuilt B still moves once K >= 12
        true_short = np.array([lim['Binf'] - w[sname]['true']['B'] for w in W])
        lines += ["", f"### How the shortfall builds up with K, {title}", "",
                  "Shortfall at K as a share of the true shortfall of the same window.", "",
                  "| K | mean over the windows | lowest window | highest window |", "|---|---|---|---|"]
        for K in res['K']:
            c = res['cue'][sname][str(K)]
            sh = np.array([c['B'] - w[sname][str(K)]['B'] for w in W]) / true_short
            lines.append(f"| {K} | {sh.mean():.0%} | {sh.min():.0%} | {sh.max():.0%} |")
        big = [K for K in res['K'] if K >= 12]
        spread = lambda vals: max(vals) - min(vals)
        lines += ["", f"Range (highest minus lowest) of the rebuilt B over K = {big[0]} to {big[-1]}: "
                  f"CUE {spread([res['cue'][sname][str(K)]['B'] for K in big]):.4f}; zeta, window by window: "
                  + ", ".join(f"{spread([w[sname][str(K)]['B'] for K in big]):.4f}" for w in W) + "."]
        lines += ["", f"### Share of coils classified as by the true Z, {title}", "",
                  "| K | " + " | ".join(w['name'] for w in W) + " |", "|---|" + "---|" * len(W)]
        for K in res['K']:
            lines.append(f"| {K} | " + " | ".join(f"{w[sname][str(K)]['agree']:.1%}" for w in W) + " |")
        lines.append("")
    limg = cue_limit(C, 'gap')
    lines += ["## For reference: B from the gaps (no reconstruction)", "",
              "| | CUE (this run) | CUE limit | " + " | ".join(w['name'] for w in W) + " |", "|---|---|---|" + "---|" * len(W),
              f"| B | {res['cue']['gap']['B']:.4f} ± {res['cue']['gap']['se']:.4f} | {limg['Binf']:.4f} ± {limg['se']:.4f} | "
              + " | ".join(f"{w['gap']['B']:.4f} ± {w['gap']['se']:.4f}" for w in W) + " |", ""]
    open(out + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(lines))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--report':
        write_report(json.load(open(sys.argv[2] + '.json')), sys.argv[2])
    else:
        main()
