"""Which wavelengths carry zeta's deviation from random matrices? The same high-pass filter on zeta and on CUE.

Usage:
    python analysis/spectral_filter.py --out results/spectral_filter        (all windows and CUE; about an hour)

Idea. Write the unfolded zeros as x_n = n + u_n. The displacement u_n is, up to a constant, minus S(t) at the
zeros, and the explicit formula writes S as a sum of waves, one per prime power:
    u_n = const + (1/pi) sum_{p^k} sin(k t_n log p) / (k p^{k/2}) + ...
In units of "cycles per zero" the wave of p^k has frequency nu = k log p / N0, with N0 = log(t / 2 pi). So removing
all Fourier components of the sequence u_n with frequency below nu_c removes the push of every prime power below
e^{nu_c N0}. (nu = 1/2, the highest frequency a sequence can carry, corresponds to sqrt(t / 2 pi), where the
Riemann-Siegel sum stops.)

Removing waves from zeta alone would prove nothing: the zeros get more regular and B moves for that reason.
So the SAME filter is applied to CUE eigenangles (their displacement sequence, filtered at the same nu_c), and
the two filtered point sets are compared: B from the gaps, and B from coil sizes rebuilt from the filtered zeros
(K nearest zeros on each side plus a uniform background, as in zeros_only.py).

Reading the result. If the difference between CUE and zeta disappears once the slow waves are removed from both,
the small primes carry it. If it survives, it lives in the fast, local structure.

As a check that the filter removes what the explicit formula says, the slow part of zeta's displacement
(nu < nu_c) is correlated with the prime sum over p^k < e^{nu_c N0}.
"""
import argparse, json, math, os, sys, time
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):   # one math thread per worker process
    os.environ.setdefault(_v, '1')
import multiprocessing as mpc
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from zeros_only import WINDOWS, ROOT, load_window, unfolded, surrogate_flags, p_and_se

NU_LIST = [0.0, 0.03, 0.06, 0.10, 0.15, 0.20, 0.25, 0.30]
EDGE = 3000        # coils dropped at each end of a zeta window (the filter treats the window as periodic)


def highpass_seq(u, nu_c):
    """Remove the mean and all components with frequency below nu_c (cycles per index) from a long sequence."""
    U = np.fft.rfft(u)
    U[np.fft.rfftfreq(len(u)) < nu_c] = 0
    U[0] = 0
    return np.fft.irfft(U, len(u))


def zeta_task(args):
    x, lo, hi, K, M = args
    f = surrogate_flags(x, np.arange(lo, hi), [K], M)[K]
    return f[0], f[1]


def cue_task(args):
    seed, N, nmat, K, M, nus = args
    from cue import haar_angles
    rng = np.random.default_rng(seed)
    xu = haar_angles(N, nmat, rng) * N / (2 * math.pi)
    u = xu - np.arange(N)[None, :]
    Uf = np.fft.fft(u, axis=1)
    freq = np.abs(np.fft.fftfreq(N))
    out = {}
    for nu in nus:
        if nu == 0:
            xp = xu
        else:
            V = Uf.copy(); V[:, freq < nu] = 0; V[:, 0] = 0
            xp = np.arange(N)[None, :] + np.fft.ifft(V, axis=1).real
        gaps = np.diff(np.concatenate([xp, xp[:, :1] + N], axis=1), axis=1)
        neg = float((gaps <= 0).mean())
        xs = np.sort(xp, axis=1)
        gs = np.diff(np.concatenate([xs, xs[:, :1] + N], axis=1), axis=1)
        gbig = (gs > np.roll(gs, 1, axis=1)) & (gs > np.roll(gs, -1, axis=1))
        X = np.concatenate([xs - N, xs, xs + N], axis=1) + (10.0 * N) * np.arange(nmat)[:, None]
        centers = (np.arange(nmat)[:, None] * 3 * N + np.arange(N, 2 * N)[None, :]).ravel()
        f = surrogate_flags(X.ravel(), centers, [K], M)[K]
        out[nu] = (float(gbig.mean()), float(f[0].mean()), float(f[1].mean()), neg)
    return out


def prime_sum(t, P):
    """(1/pi) sum over prime powers p^k <= P of sin(k t log p) / (k p^{k/2})."""
    P = int(math.floor(P))
    s = np.zeros_like(t)
    if P < 2:
        return s
    sieve = np.ones(P + 1, bool); sieve[:2] = False
    for i in range(2, int(P ** 0.5) + 1):
        if sieve[i]: sieve[i * i::i] = False
    for p in np.flatnonzero(sieve):
        q, k = int(p), 1
        while q <= P:
            s += np.sin(k * t * math.log(p)) / (k * math.sqrt(q)); q *= int(p); k += 1
    return s / math.pi


def main():
    sys.stdout.reconfigure(errors='replace')   # Windows consoles default to cp1252; window names have superscripts
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--procs', type=int, default=max(1, (os.cpu_count() or 4) - 4))
    ap.add_argument('--K', type=int, default=64, help='zeros on each side used to rebuild a coil')
    ap.add_argument('--samples', type=int, default=32)
    ap.add_argument('--cue-n', type=int, default=256)
    ap.add_argument('--cue-mats', type=int, default=4000)
    ap.add_argument('--block', type=int, default=40000)
    ap.add_argument('--only', default='', help='comma-separated window numbers (from 0) for a quick run; default all')
    a = ap.parse_args()
    K = a.K
    which = [int(v) for v in a.only.split(',')] if a.only else list(range(len(WINDOWS)))
    res = {'nu': NU_LIST, 'K': K, 'windows': [], 'cue': {}}
    t0 = time.time()
    with mpc.Pool(a.procs) as pool:
        per = 100
        cue_jobs = pool.map_async(cue_task, [(7000 + i, a.cue_n, per, K, a.samples, NU_LIST) for i in range(a.cue_mats // per)])
        for i in which:
            name = WINDOWS[i][0]
            t, _, _, gap = load_window(i)
            x = unfolded(t, gap)
            n = len(x) - 1                                   # coils
            u = x - x[0] - np.arange(len(x))
            centres = np.arange(EDGE, n - EDGE)
            N0 = float(np.mean(np.log(t[centres] / (2 * math.pi))))
            w = dict(name=name, n=int(len(centres)), N0=N0, rows={}, prime_check={})
            for nu in NU_LIST:
                xp = (x - x[0]) if nu == 0 else np.arange(len(x)) + highpass_seq(u, nu)
                neg = float((np.diff(xp) <= 0).mean())
                xs = np.sort(xp)
                g = np.diff(xs)
                gb = (g[centres] > g[centres - 1]) & (g[centres] > g[centres + 1])
                tasks = []
                for s in range(centres[0], centres[-1] + 1, a.block):
                    e = min(s + a.block, centres[-1] + 1)
                    tasks.append((xs[s - K:e + 1 + K], K, e - s + K, K, a.samples))
                parts = pool.map(zeta_task, tasks)
                row = {'neg_gaps': neg}
                for key, flags in (('gap', gb), ('flat', np.concatenate([p[0] for p in parts])), ('reach', np.concatenate([p[1] for p in parts]))):
                    p, se = p_and_se(flags)
                    row[key] = dict(B=1 / p - 1, se=se / p ** 2)
                w['rows'][str(nu)] = row
                # does the slow part match the explicit formula? (first 200,000 zeros of the window)
                if nu in (0.10, 0.20):
                    m = min(len(x), 200000)
                    slow = (u - u.mean()) - highpass_seq(u, nu)
                    ps = prime_sum(t[:m], math.exp(nu * N0))
                    w['prime_check'][str(nu)] = dict(P=math.exp(nu * N0), corr=float(np.corrcoef(slow[EDGE:m - EDGE], ps[EDGE:m - EDGE])[0, 1]),
                                                     rms_slow=float(slow[EDGE:m - EDGE].std()), rms_primes=float(ps[EDGE:m - EDGE].std()))
            res['windows'].append(w)
            print(f"{name}: done ({time.time() - t0:.0f} s)", flush=True)
        cj = cue_jobs.get()
    for nu in NU_LIST:
        row = {'neg_gaps': float(np.mean([c[nu][3] for c in cj]))}
        for j, key in enumerate(('gap', 'flat', 'reach')):
            ps = np.array([c[nu][j] for c in cj]); B = 1 / ps - 1
            row[key] = dict(B=float(1 / ps.mean() - 1), se=float(B.std(ddof=1) / math.sqrt(len(B))))
        res['cue'][str(nu)] = row
    res['cue_N'] = a.cue_n; res['cue_coils'] = int(len(cj) * per * a.cue_n)
    json.dump(res, open(a.out + '.json', 'w'), indent=1)
    write_report(res, a.out)


def cue_at_nominal(res, key):
    """CUE's B at the nominal cuts, and the effective cuts. A matrix of size N has waves only at k/N, so the filter
    "below nu" removes a whole number m of them, which stands for a cut at (m + 1/2)/N: up to 1/(2N) away from nu.
    B falls steeply with the cut, so at the larger cuts that matters at the 0.005 level. This moves each CUE value
    from its effective cut to the nominal one along the quadratic through the three nearest measured points."""
    N, nus = res['cue_N'], res['nu']
    eff = [0.0 if nu == 0 else (math.ceil(nu * N - 1e-9) - 1 + 0.5) / N for nu in nus]      # m = largest k with k/N < nu
    B = [res['cue'][str(nu)][key]['B'] for nu in nus]
    out = {}
    for i, nu in enumerate(nus):
        if nu == 0:
            out[nu] = B[i]; continue
        j = min(max(i, 1), len(nus) - 2)
        out[nu] = float(np.polyval(np.polyfit(eff[j - 1:j + 2], B[j - 1:j + 2], 2), nu))
    return out, eff


def write_report(res, out):
    W = res['windows']
    lines = ["# The same high-pass filter on zeta and on CUE", "",
             f"Waves slower than ν_c cycles per zero are removed from the displacement of the zeros (see `analysis/spectral_filter.py`). "
             f"CUE: matrix size {res['cue_N']}, {res['cue_coils']:,} coils. Coil sizes are rebuilt from the {res['K']} nearest zeros on each side. "
             "For zeta at height N₀, ν_c removes the push of all prime powers below e^(ν_c·N₀).", "",
             "Prime bound e^(ν_c·N₀) for each window:", "",
             "| ν_c | " + " | ".join(f"{w['name']} (N₀ {w['N0']:.1f})" for w in W) + " |", "|---|" + "---|" * len(W)]
    for nu in res['nu'][1:]:
        lines.append(f"| {nu:g} | " + " | ".join(f"{math.exp(nu * w['N0']):,.1f}" for w in W) + " |")
    for key, title in (('gap', 'the gaps'), ('flat', 'rebuilt flat length'), ('reach', 'rebuilt reach')):
        lines += ["", f"## B from {title}", "", "| ν_c | CUE | " + " | ".join(w['name'] for w in W) + " |", "|---|---|" + "---|" * len(W)]
        for nu in res['nu']:
            c = res['cue'][str(nu)][key]
            lines.append(f"| {nu:g} | {c['B']:.4f} ± {c['se']:.4f} | " + " | ".join(f"{w['rows'][str(nu)][key]['B']:.4f} ± {w['rows'][str(nu)][key]['se']:.4f}" for w in W) + " |")
        nominal, eff = cue_at_nominal(res, key)
        lines += ["", f"### Shortfall, CUE minus zeta, from {title}", "",
                  "The last three columns: the mean of the row; the same mean with CUE's B moved from its effective cut to the nominal one "
                  "(see \"The cut on the CUE side\" below); and the largest change of zeta's own B against ν_c = 0 in any window.", "",
                  "| ν_c | " + " | ".join(w['name'] for w in W) + " | mean over the windows | mean, CUE at the nominal cut | largest change of zeta's B |",
                  "|---|" + "---|" * (len(W) + 3)]
        for nu in res['nu']:
            c = res['cue'][str(nu)][key]
            zb = [w['rows'][str(nu)][key]['B'] for w in W]
            moved = max(abs(w['rows'][str(nu)][key]['B'] - w['rows'][str(res['nu'][0])][key]['B']) for w in W)
            lines.append(f"| {nu:g} | " + " | ".join(
                f"{c['B'] - w['rows'][str(nu)][key]['B']:.4f} ± {math.hypot(c['se'], w['rows'][str(nu)][key]['se']):.4f}" for w in W)
                + f" | {c['B'] - sum(zb) / len(zb):.4f} | {nominal[nu] - sum(zb) / len(zb):.4f} | {moved:.4f} |")
        # where the cut lies below the prime-2 wave (log 2 / N0 cycles per zero) zeta has nothing to remove
        lines += ["", "Zeta's slowest wave is the prime 2's, at log 2 / N₀ cycles per zero. A cut below it should leave zeta's B alone; "
                  "a cut above it removes that wave. Largest change of zeta's B against ν_c = 0, for the two groups of windows:", "",
                  "| ν_c | windows with the cut below their prime-2 wave | largest change there | windows with the cut above it | largest change there |",
                  "|---|---|---|---|---|"]
        for nu in res['nu'][1:]:
            ch = [abs(w['rows'][str(nu)][key]['B'] - w['rows'][str(res['nu'][0])][key]['B']) for w in W]
            below = [i for i, w in enumerate(W) if nu < math.log(2) / w['N0']]
            above = [i for i in range(len(W)) if i not in below]
            def cell(idx): return f"{len(idx)} | " + (f"{max(ch[i] for i in idx):.4f}" if idx else "")
            lines.append(f"| {nu:g} | {cell(below)} | {cell(above)} |")
    N = res['cue_N']
    lines += ["", "## The cut on the CUE side", "",
              f"A matrix of size {N} has waves only at the frequencies k/{N}. \"Remove everything below ν_c\" therefore removes a whole number m of them, "
              f"which stands for a cut at (m + ½)/{N}: the effective cut. Zeta's sequences are long enough for its cut to be exact. "
              "B falls steeply with the cut at the larger ν_c, so the small mismatch matters there. The column \"CUE at the nominal cut\" in the shortfall "
              "tables moves each CUE value from its effective cut to ν_c along the quadratic through the three nearest measured points. "
              "It is a first-order correction, not a new measurement.", "",
              "| ν_c | waves removed, m | effective cut | " + " | ".join(f"CUE B ({t}): measured → at ν_c" for t in ('gaps', 'flat', 'reach')) + " |", "|---|---|---|---|---|---|"]
    noms = {key: cue_at_nominal(res, key) for key in ('gap', 'flat', 'reach')}
    for i, nu in enumerate(res['nu']):
        if nu == 0: continue
        e = noms['gap'][1][i]
        lines.append(f"| {nu:g} | {int(round(e * N - 0.5))} | {e:.4f} | " + " | ".join(
            f"{res['cue'][str(nu)][key]['B']:.4f} → {noms[key][0][nu]:.4f}" for key in ('gap', 'flat', 'reach')) + " |")
    lines += ["", "## Checks", "",
              "Share of gaps that came out negative after filtering (the points are then re-sorted):", "",
              "| ν_c | CUE | " + " | ".join(w['name'] for w in W) + " |", "|---|---|" + "---|" * len(W)]
    for nu in res['nu']:
        lines.append(f"| {nu:g} | {res['cue'][str(nu)]['neg_gaps']:.2%} | " + " | ".join(f"{w['rows'][str(nu)]['neg_gaps']:.2%}" for w in W) + " |")
    lines += ["", "Correlation between the slow part of zeta's displacement (ν < ν_c) and the explicit-formula sum over prime powers below e^(ν_c·N₀):", "",
              "| ν_c | " + " | ".join(w['name'] for w in W) + " |", "|---|" + "---|" * len(W)]
    for nu in ('0.1', '0.2'):
        lines.append(f"| {nu} | " + " | ".join((f"{w['prime_check'][nu]['corr']:.3f} (p^k < {w['prime_check'][nu]['P']:.1f})" if nu in w['prime_check'] else '') for w in W) + " |")
    open(out + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(lines))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--report':
        write_report(json.load(open(sys.argv[2] + '.json')), sys.argv[2])
    else:
        main()
