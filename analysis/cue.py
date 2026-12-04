"""Big-coil statistics for Haar-random unitary matrices (CUE), the random-matrix side of the comparison.

For a Haar unitary U (N x N) with eigenangles theta_1 < ... < theta_N, the characteristic polynomial
    Lam(x) = prod_k (1 - exp(i (theta_k - x)))
is zero exactly at the eigenangles, like zeta(1/2 + it) at its zeros. A "coil" is the curve Lam(x) for x between
two consecutive eigenangles (cyclically), and its size is the length of that curve in the complex plane ("flat"
length) or its maximum modulus ("reach"). Big coils and B are then defined exactly as for zeta.
"gap" uses the spacing between the two eigenangles as the size: a pure spacing statistic, used as a control.

Usage:
    python analysis/cue.py --N 3 4 5 6 8 10 12 16 20 24 32 40 --coils 200000 --samples 48 --json results/cue.json
"""
import argparse, json, math
import numpy as np


def haar_angles(N, count, rng):
    """Eigenangles of `count` Haar unitaries via QR of complex Ginibre matrices with the phase fix (Mezzadri 2007)."""
    Z = (rng.standard_normal((count, N, N)) + 1j * rng.standard_normal((count, N, N))) / math.sqrt(2)
    Q, R = np.linalg.qr(Z)
    d = np.diagonal(R, axis1=1, axis2=2)
    Q = Q * (d / np.abs(d))[:, None, :]
    ev = np.linalg.eigvals(Q)
    return np.sort(np.mod(np.angle(ev), 2 * math.pi), axis=1)


def coil_sizes(th, M):
    """th: (count, N) sorted angles. Returns flat lengths and reaches, shape (count, N); coil j runs th_j -> th_{j+1} (cyclic)."""
    count, N = th.shape
    nxt = np.concatenate([th[:, 1:], th[:, :1] + 2 * math.pi], axis=1)
    u = np.linspace(0, 1, M + 1)  # includes both endpoints, where Lam = 0
    x = th[:, :, None] + (nxt - th)[:, :, None] * u[None, None, :]          # (count, N, M+1)
    # Lam(x) = prod_k (1 - e^{i(th_k - x)}); do it in log space for stability
    diff = th[:, None, None, :] - x[:, :, :, None]                           # (count, N, M+1, N)
    terms = 1 - np.exp(1j * diff)
    absterm = np.abs(terms)
    absterm = np.where(absterm < 1e-300, 1e-300, absterm)
    logmag = np.log(absterm).sum(-1)
    phase = np.angle(terms).sum(-1)
    lam = np.exp(logmag) * np.exp(1j * phase)
    lam[:, :, 0] = 0
    lam[:, :, -1] = 0
    flat = np.abs(np.diff(lam, axis=2)).sum(-1)
    reach = np.abs(lam).max(-1)
    return flat, reach


def stats(size):
    """size: (count, N). Cyclic big flags within each matrix; correlations pooled over all coils."""
    b = (size > np.roll(size, 1, axis=1)) & (size > np.roll(size, -1, axis=1))
    p = b.mean()
    ls = np.log(size)
    ls = ls - ls.mean()
    var = (ls * ls).mean()
    r1 = (ls * np.roll(ls, -1, axis=1)).mean() / var
    r2 = (ls * np.roll(ls, -2, axis=1)).mean() / var
    return p, r1, r2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--N', type=int, nargs='+', default=[3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40])
    ap.add_argument('--coils', type=int, default=200000, help='coils per N (matrices = coils / N)')
    ap.add_argument('--samples', type=int, default=48, help='points per coil for the length')
    ap.add_argument('--batches', type=int, default=20)
    ap.add_argument('--seed', type=int, default=7)
    ap.add_argument('--json', default='')
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    out = []
    for N in a.N:
        per = max(1, a.coils // (N * a.batches))
        res = {'flat': [], 'reach': [], 'gap': []}
        for _ in range(a.batches):
            done = 0
            fl_all, re_all, gp_all = [], [], []
            chunk = max(1, int(2e6 // (N * N * (a.samples + 1))))
            while done < per:
                c = min(chunk, per - done)
                th = haar_angles(N, c, rng)
                fl, re = coil_sizes(th, a.samples)
                # gap = spacing between consecutive eigenangles (cyclic); mean spacing is 2 pi / N, no unfolding needed
                gp = np.diff(np.concatenate([th, th[:, :1] + 2 * math.pi], axis=1), axis=1)
                fl_all.append(fl); re_all.append(re); gp_all.append(gp); done += c
            for k, arr in (('flat', np.concatenate(fl_all)), ('reach', np.concatenate(re_all)), ('gap', np.concatenate(gp_all))):
                res[k].append(stats(arr))
        row = {'N': N, 'coils': per * a.batches * N}
        for k in ('flat', 'reach', 'gap'):
            v = np.array(res[k])  # (batches, 3)
            p = v[:, 0]; B = 1 / p - 1
            row[k] = dict(B=float(B.mean()), se_B=float(B.std(ddof=1) / math.sqrt(len(B))),
                          rho1=float(v[:, 1].mean()), rho2=float(v[:, 2].mean()))
        out.append(row)
        f, r, g = row['flat'], row['reach'], row['gap']
        print(f"N={N:3d} coils={row['coils']:>8,}  flat: B={f['B']:.4f}±{f['se_B']:.4f} rho1={f['rho1']:+.4f} rho2={f['rho2']:+.4f}   "
              f"reach: B={r['B']:.4f}±{r['se_B']:.4f} rho1={r['rho1']:+.4f}   gap: B={g['B']:.4f}±{g['se_B']:.4f} rho1={g['rho1']:+.4f}", flush=True)
    if a.json:
        json.dump(out, open(a.json, 'w'), indent=1)


if __name__ == '__main__':
    main()
