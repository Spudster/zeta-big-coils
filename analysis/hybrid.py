"""Coil statistics for the hybrid Euler-Hadamard model of zeta (Gonek, Hughes, Keating, Duke Math. J. 136 (2007) 507-549).

The model (their Theorem 1, eqs. (5)-(7), and Section 4, eq. (20)):
    zeta(1/2 + it) ~ P_X(1/2 + it) * Z_X(1/2 + it),
    P_X(s) = exp( sum_{n <= X} Lambda(n) v(e^{log n / log X}) / (n^s log n) ),
    Z_X(s) = exp( - sum_rho U((s - rho) log X) ),  U(z) = int u(y) E1(z log y) dy,
with the zeros rho replaced by the eigenangles of a Haar unitary matrix (periodised, as in their eq. (20)) and the
prime phases p^{-it} treated as independent uniform random phases ("splitting": primes independent of zeros).

Exact form used here. Write the weight as a density f(a) on a = log y in [0, 1] with distribution function F.
Using E1(ix) = int_1^inf e^{-ixs}/s ds, the periodised sum -sum_j U(i(theta + 2 pi j) log X) has Fourier series
-sum_{m>=1} F(m / log X) e^{-i m theta} / m, while one factor of the characteristic polynomial is
log(1 - e^{-i theta}) = -sum_m e^{-i m theta} / m. Hence
    log Z_X = log Lam_N(theta) + sum_{m >= 1} (1 - F(m / log X)) Tr(U^m) e^{-i m theta} / m,
i.e. the characteristic polynomial with its low Fourier modes (frequency < log X) tapered away, and
    log P_X = sum_{p^k <= X} (1 - F(k log p / log X)) e^{-i k (phi_p + t log p)} / (k p^{k/2}),
the primes supplying exactly those low frequencies. (v(e^{log n/log X}) = 1 - F(log n / log X).)
The model's zeros are the eigenangles: the primes change amplitudes only, never the zeros.

Frequencies are matched in t-units: the matrix size N sets the zero density, and t = theta * N / N0 so that the zero
density in t is N0 / 2 pi with N0 = log(t / 2 pi). CUE mode m therefore has t-frequency m N0 / N.
    --nmode match : N = round(N0)   (Gonek-Hughes-Keating's choice N = [log T])
    --nmode fixed : N = --nfixed    (large N: the zero process is close to its sine-kernel limit, isolating the primes)
--weight sharp  : u concentrated at y = e (their Theorem 1 as stated): CUE modes below log X removed, primes <= X kept.
--weight smooth : f(a) = 30 a^2 (1-a)^2 on [0, 1] (support [1, e], allowed by their remark after Theorem 1).

Usage:
    python analysis/hybrid.py --N0 10 15 20 --X 10 30 100 --coils 200000 --json results/hybrid.json
    python analysis/hybrid.py --check     # numerical check of the mode formula (needs scipy)
"""
import argparse, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from cue import haar_angles, stats


def F_weight(x, kind):
    x = np.clip(np.asarray(x, float), 0.0, 1.0)
    if kind == 'sharp':
        return (x >= 1.0).astype(float)
    return 10 * x ** 3 - 15 * x ** 4 + 6 * x ** 5  # CDF of 30 a^2 (1-a)^2


def prime_powers(X):
    """All prime powers n = p^k <= X as (n, p index, k, log p)."""
    X = int(math.floor(X))
    sieve = np.ones(X + 1, bool); sieve[:2] = False
    for i in range(2, int(X ** 0.5) + 1):
        if sieve[i]: sieve[i * i::i] = False
    primes = np.flatnonzero(sieve)
    out = []
    for j, p in enumerate(primes):
        q, k = p, 1
        while q <= X:
            out.append((q, j, k, math.log(p))); q *= p; k += 1
    return primes, out


def model_sizes(th, N0, X, kind, M, rng):
    """th: (count, N) sorted eigenangles. Returns flat lengths, reaches and gaps (count, N) for the hybrid model."""
    count, N = th.shape
    scale = N / N0                      # t = theta * scale
    L = math.log(X)
    nxt = np.concatenate([th[:, 1:], th[:, :1] + 2 * math.pi], axis=1)
    u = np.linspace(0, 1, M + 1)
    x = th[:, :, None] + (nxt - th)[:, :, None] * u[None, None, :]          # (count, N, M+1) angles
    diff = th[:, None, None, :] - x[:, :, :, None]
    terms = 1 - np.exp(1j * diff)
    a = np.abs(terms)
    logz = np.log(np.where(a < 1e-300, 1e-300, a)).sum(-1) + 1j * np.angle(terms).sum(-1)   # log Lam_N
    # remove (taper) the CUE's low modes: t-frequency m / scale < L
    m = 1
    while m / scale < L:
        w = 1.0 - float(F_weight(m / scale / L, kind))
        if w > 0:
            tr = np.exp(1j * m * th).sum(1)                                  # Tr U^m
            logz += w * tr[:, None, None] * np.exp(-1j * m * x) / m
        m += 1
    # add the primes: random phases phi_p, frequencies log n in t
    primes, pp = prime_powers(X)
    phi = rng.uniform(0, 2 * math.pi, (count, len(primes)))
    t = x * scale
    for n, j, k, lp in pp:
        w = 1.0 - float(F_weight(k * lp / L, kind))
        if w <= 0: continue
        logz += (w / (k * math.sqrt(n))) * np.exp(-1j * k * phi[:, j])[:, None, None] * np.exp(-1j * k * lp * t)
    z = np.exp(logz)
    z[:, :, 0] = 0; z[:, :, -1] = 0
    flat = np.abs(np.diff(z, axis=2)).sum(-1)
    reach = np.abs(z).max(-1)
    return flat, reach


def check_formula(L=3.0):
    """Numerical check of the mode formula against the direct periodised sum -sum_j U(i(theta + 2 pi j) L)
    for one eigenangle at 0, smooth weight. Needs scipy (complex exponential integral). The direct sum converges
    slowly in the quadrature, so the difference should shrink as the quadrature is refined."""
    from scipy.special import exp1
    def direct(theta, J, nq):
        xa, wa = np.polynomial.legendre.leggauss(nq); aa = (xa + 1) / 2; wa = wa / 2
        f = 30 * aa ** 2 * (1 - aa) ** 2
        tot = 0
        for j0 in range(-J, J + 1, 2000):
            j = np.arange(j0, min(j0 + 2000, J + 1))
            tot += -(exp1(1j * (theta + 2 * math.pi * j)[:, None] * L * aa[None, :]) * (f * wa)[None, :]).sum()
        return tot
    def modes(theta):
        s, m = np.log(1 - np.exp(-1j * theta)), 1
        while m < L:
            s += (1 - float(F_weight(m / L, 'smooth'))) * np.exp(-1j * m * theta) / m; m += 1
        return s
    for th in (0.3, 2.9):
        for J, nq in ((3000, 80), (3000, 400), (100000, 1000)):
            print(f"theta={th}  images +/-{J}  quadrature {nq}:  |direct - modes| = {abs(direct(th, J, nq) - modes(th)):.1e}", flush=True)


def main():
    if '--check' in sys.argv:
        check_formula(); return
    ap = argparse.ArgumentParser()
    ap.add_argument('--N0', type=float, nargs='+', required=True, help='heights as N0 = log(t / 2 pi)')
    ap.add_argument('--X', type=float, nargs='+', required=True, help='Euler product length(s); X <= 1 means no primes (pure CUE)')
    ap.add_argument('--weight', default='smooth', choices=['smooth', 'sharp'])
    ap.add_argument('--nmode', default='fixed', choices=['match', 'fixed'])
    ap.add_argument('--nfixed', type=int, default=64)
    ap.add_argument('--coils', type=int, default=200000)
    ap.add_argument('--samples', type=int, default=48)
    ap.add_argument('--batches', type=int, default=20)
    ap.add_argument('--seed', type=int, default=11)
    ap.add_argument('--json', default='')
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    out = []
    if a.json and os.path.exists(a.json):
        out = json.load(open(a.json))
    for N0 in a.N0:
        for X in a.X:
            N = int(round(N0)) if a.nmode == 'match' else a.nfixed
            key = dict(N0=N0, X=X, weight=a.weight, nmode=a.nmode, N=N)
            if any(all(r.get(k) == v for k, v in key.items()) for r in out):
                print('done already:', key); continue
            per = max(1, a.coils // (N * a.batches))
            res = {'flat': [], 'reach': []}
            for _ in range(a.batches):
                done, fl_all, re_all = 0, [], []
                chunk = max(1, int(2e6 // (N * N * (a.samples + 1))))
                while done < per:
                    c = min(chunk, per - done)
                    th = haar_angles(N, c, rng)
                    if X > 1:
                        fl, re = model_sizes(th, N0, X, a.weight, a.samples, rng)
                    else:
                        fl, re = model_sizes(th, N0, 1.0 + 1e-9, a.weight, a.samples, rng)
                    fl_all.append(fl); re_all.append(re); done += c
                for k, arr in (('flat', np.concatenate(fl_all)), ('reach', np.concatenate(re_all))):
                    res[k].append(stats(arr))
            row = dict(key, coils=per * a.batches * N)
            for k in ('flat', 'reach'):
                v = np.array(res[k]); p = v[:, 0]; B = 1 / p - 1
                row[k] = dict(B=float(B.mean()), se_B=float(B.std(ddof=1) / math.sqrt(len(B))),
                              rho1=float(v[:, 1].mean()), rho2=float(v[:, 2].mean()))
            out.append(row)
            f, r = row['flat'], row['reach']
            print(f"N0={N0:5.2f} X={X:6.1f} N={N:3d} {a.weight}/{a.nmode} coils={row['coils']:>8,}  "
                  f"flat B={f['B']:.4f}±{f['se_B']:.4f} rho1={f['rho1']:+.4f} rho2={f['rho2']:+.4f}   "
                  f"reach B={r['B']:.4f}±{r['se_B']:.4f}", flush=True)
            if a.json:
                json.dump(out, open(a.json, 'w'), indent=1)


if __name__ == '__main__':
    main()
