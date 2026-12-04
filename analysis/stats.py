"""Big-coil statistics for ZetaCoils CSV output.

Usage:
    python analysis/stats.py PATH [PATH ...] [--size flat|3d|reach] [--window 100000] [--block 1000] [--boot 400]

PATH can be a .csv or a .zip holding one .csv (the ZetaFunction/data zips work as is).
Join consecutive runs into one window with "+": first.zip+second.csv.
For each file (and each window of --window coils inside it) prints:
    B        mean number of non-big coils between consecutive big coils, = 1/p - 1
    p        fraction of coils that are big (strict local maximum of size)
    rho1/2   lag-1 / lag-2 correlation of log(size)
    B_cop    Gaussian-copula prediction of B from rho1, rho2
    N0       mean ln(t/2pi) (Keating-Snaith matrix size)
    Neff     N0 / sqrt(12*Lambda), Lambda = 1.57314 (Bogomolny et al. 2006)
Standard errors come from a moving-block bootstrap (blocks of --block coils),
because neighbouring coils are correlated.
"""
import argparse, io, json, math, os, sys, zipfile
import numpy as np

LAMBDA = 1.57314  # Bogomolny, Bohigas, Leboeuf, Monastra, J. Phys. A 39 (2006) 10743, arXiv:math/0602270
OWN_STREAM_FROM = 10 ** 12   # windows that start at this zero number or higher restart the bootstrap's random generator


def load(path):
    if path.endswith('.zip'):
        with zipfile.ZipFile(path) as z:
            name = [n for n in z.namelist() if n.endswith('.csv')][0]
            data = z.read(name)
        f = io.BytesIO(data)
    else:
        f = open(path, 'rb')
    header = f.readline().decode().strip().split(',')
    arr = np.loadtxt(f, delimiter=',', usecols=range(min(len(header), 10)), dtype=float)
    cols = {h: i for i, h in enumerate(header[:10])}
    return header, cols, arr


def big_flags(size):
    """Strict local maxima, interior coils only (first and last have one neighbour)."""
    b = np.zeros(len(size), dtype=bool)
    b[1:-1] = (size[1:-1] > size[:-2]) & (size[1:-1] > size[2:])
    return b


def B_from_flags(b):
    """Mean count of non-big coils between consecutive big coils, measured directly on the sequence."""
    idx = np.flatnonzero(b)
    if len(idx) < 2:
        return float('nan')
    return float(np.mean(np.diff(idx) - 1))


def corr(x, lag):
    a, c = x[:-lag], x[lag:]
    a = a - a.mean(); c = c - c.mean()
    return float((a * c).sum() / math.sqrt((a * a).sum() * (c * c).sum()))


def copula_B(r1, r2):
    """p = P(X0 > X-1, X0 > X1) for a stationary Gaussian sequence with lag correlations r1, r2.
    D1 = X0 - X-1, D2 = X0 - X1 are jointly Gaussian with corr r = (1 - 2 r1 + r2) / (2 (1 - r1)),
    so p = 1/4 + arcsin(r) / (2 pi), and B = 1/p - 1."""
    r = (1 - 2 * r1 + r2) / (2 * (1 - r1))
    p = 0.25 + math.asin(max(-1, min(1, r))) / (2 * math.pi)
    return 1 / p - 1, p


def stats(size, t):
    b = big_flags(size)
    ls = np.log(size)
    B = B_from_flags(b)
    p = float(b[1:-1].mean())
    r1, r2 = corr(ls, 1), corr(ls, 2)
    Bc, pc = copula_B(r1, r2)
    N0 = float(np.mean(np.log(t / (2 * math.pi))))
    return dict(n=len(size), B=B, B_from_p=1 / p - 1, p=p, rho1=r1, rho2=r2, B_cop=Bc, N0=N0,
                Neff=N0 / math.sqrt(12 * LAMBDA), t_lo=float(t[0]), t_hi=float(t[-1]))


def block_bootstrap(size, t, block, reps, rng):
    """Moving-block bootstrap of B, rho1, B_cop. Blocks keep local correlation; joins between blocks add
    a tiny bias to B that is negligible for blocks of 1000+ coils."""
    n = len(size)
    nb = n // block
    starts = np.arange(0, n - block + 1)
    out = {'B': [], 'rho1': [], 'rho2': [], 'B_cop': []}
    for _ in range(reps):
        pick = rng.choice(starts, nb)
        idx = (pick[:, None] + np.arange(block)[None, :]).ravel()
        s = size[idx]
        # big flags inside blocks only, so joins don't create fake neighbours
        b = np.zeros(len(s), bool)
        inner = (s[1:-1] > s[:-2]) & (s[1:-1] > s[2:])
        b[1:-1] = inner
        cut = np.zeros(len(s), bool); cut[::block] = True; cut[block - 1::block] = True
        b[cut] = False
        p = b[~cut].mean()
        ls = np.log(s)
        r1, r2 = corr(ls, 1), corr(ls, 2)
        out['B'].append(1 / p - 1); out['rho1'].append(r1); out['rho2'].append(r2); out['B_cop'].append(copula_B(r1, r2)[0])
    return {k: float(np.std(v, ddof=1)) for k, v in out.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('paths', nargs='+')
    ap.add_argument('--size', default='flat', choices=['flat', '3d', 'reach', 'gap'], help='gap = unfolded zero spacing (control)')
    ap.add_argument('--window', type=int, default=0, help='split each file into windows of this many coils (0 = whole file)')
    ap.add_argument('--block', type=int, default=1000)
    ap.add_argument('--boot', type=int, default=300)
    ap.add_argument('--json', default='')
    a = ap.parse_args()
    col = {'flat': 'flat_length', '3d': 'length_3d', 'reach': 'reach', 'gap': 'unfolded_gap'}[a.size]
    rng = np.random.default_rng(12345)
    rows = []
    for path in a.paths:
        # "a.zip+b.csv" joins consecutive runs into one window (coil numbers must continue without a gap)
        parts = [load(p) for p in path.split('+')]
        header, cols, arr = parts[0]
        for h2, c2, a2 in parts[1:]:
            last = int(arr[-1, cols['coil_start_zero']]); nxt = int(a2[0, c2['coil_start_zero']])
            if nxt != last + 1:
                sys.exit(f'cannot join {path}: coil {last} is followed by {nxt}')
            arr = np.vstack([arr, a2[:, [c2[h] for h in header[:arr.shape[1]]]]])
        size = arr[:, cols[col]]
        t = (arr[:, cols['start_t']] + arr[:, cols['end_t']]) / 2
        k0 = int(arr[0, cols['coil_start_zero']])
        if k0 >= OWN_STREAM_FROM:
            # A bootstrap error from 300 resamples is itself uncertain by a few percent, and it depends on the state of
            # the generator. Windows from zero #10^12 on restart it, so that their errors are the same whether they are
            # analysed alone or after other windows. The lower windows keep the shared stream they were first computed with.
            rng = np.random.default_rng(12345)
        W = a.window or len(size)
        for s0 in range(0, len(size) - W + 1, W):
            sz, tt = size[s0:s0 + W], t[s0:s0 + W]
            r = stats(sz, tt)
            r.update({f'se_{k}': v for k, v in block_bootstrap(sz, tt, a.block, a.boot, rng).items()})
            r['file'] = '+'.join(os.path.basename(p) for p in path.split('+')); r['first_zero'] = k0 + s0; r['size'] = a.size
            rows.append(r)
            print(f"{r['file']:<28} zeros #{r['first_zero']:>12,}  n={r['n']:>7,}  N0={r['N0']:6.3f}  Neff={r['Neff']:5.3f}  "
                  f"B={r['B']:.4f}±{r['se_B']:.4f}  rho1={r['rho1']:+.4f}  rho2={r['rho2']:+.4f}  B_cop={r['B_cop']:.4f}±{r['se_B_cop']:.4f}", flush=True)
    if a.json:
        json.dump(rows, open(a.json, 'w'), indent=1)


if __name__ == '__main__':
    main()
