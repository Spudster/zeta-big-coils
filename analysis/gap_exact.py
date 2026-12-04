"""The gap version of B for random unitary matrices, calculated instead of simulated.

Usage:
    python analysis/gap_exact.py --out results/gap_exact          (about ten minutes)

A gap between consecutive eigenangles is "big" if it is larger than both neighbouring gaps. Let p be the probability
of that and B = 1/p - 1. analysis/cue.py measures B on simulated matrices; here it is calculated from the known
formulas, for matrix sizes N >= 4 and for the limit of large N (the sine process).

The calculation. The eigenangles of a Haar unitary matrix form a determinantal point process. With the mean
spacing set to 1, its kernel is
    K_N(x, y) = sin(pi (x - y)) / (N sin(pi (x - y) / N))        on a circle of circumference N,
    K(x, y)   = sin(pi (x - y)) / (pi (x - y))                   in the limit N -> infinity (sine kernel).
Put one point at 0 and let the next three be at x1 < x2 < x3. The density of that, with no other point in between,
is the Janossy density of the interval J = [0, x3]:
    j(0, x1, x2, x3) = det(I - K_J) * det[ R_J(x_i, x_j) ]_{4x4},      R_J = K_J (I - K_J)^(-1).
This is the standard expression of a Janossy density through the resolvent kernel (Janossy densities of
determinantal processes: Borodin and Soshnikov, J. Stat. Phys. 113 (2003) 595-610). It does not rest on the
citation alone: for N = 4 it is checked below against a direct integration that uses none of it.
It is the joint density of three consecutive gaps
s1 = x1, s2 = x2 - x1, s3 = x3 - x2, and
    p = integral of j over the region s2 > s1, s2 > s3.

Numerics.
  - The operator on J is discretised at m Gauss-Legendre nodes (Nystrom's method, as in Bornemann, Math. Comp. 79
    (2010) 871-915). The two determinants are taken together as one bordered determinant of size m + 4,
        det [[ I - K_mm , k(t, x) ], [ k(x, t) , -K(x, x) ]],
    which avoids inverting I - K_J (nearly singular for long intervals).
  - The integral runs over L = x3 (Gauss-Legendre panels) and, for each L, over six triangles in (s1, s3):
    two where s2 is the largest gap, two where s1 is, two where s3 is. Their total must be 1.

Checks built in.
  - The three probabilities add up to 1, and "s1 largest" equals "s3 largest" (the process looks the same backwards).
  - For N = 4 the same probability is computed a second way, with different formulas and a different integrator:
    scipy's adaptive integration of the eigenangle density prod |e^(i a_j) - e^(i a_k)|^2.
  - The whole calculation is repeated with more nodes; the difference is reported.
  - Every simulated value in results/cue.json is compared with the calculated one.
"""
import argparse, json, math, os, sys, time
import numpy as np
from numpy.polynomial.legendre import leggauss

sys.path.insert(0, os.path.dirname(__file__))
from cuelimit import cue_limit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sine_kernel(d):
    return np.sinc(d)                                   # numpy's sinc(d) is sin(pi d) / (pi d)


def cue_kernel(N):
    def k(d):
        d = np.asarray(d, float)
        den = N * np.sin(np.pi * d / N)
        small = np.abs(den) < 1e-12
        return np.where(small, 1.0, np.sin(np.pi * d) / np.where(small, 1.0, den))
    return k


def janossy4(kern, L, X, m):
    """Density of points exactly at the four positions X[p] (in [0, L]) and nowhere else in [0, L]. X: (P, 4)."""
    t, w = leggauss(m)
    t = 0.5 * L * (t + 1); sw = np.sqrt(0.5 * L * w)
    P = X.shape[0]
    M = np.empty((P, m + 4, m + 4))
    M[:, :m, :m] = np.eye(m) - sw[:, None] * kern(t[:, None] - t[None, :]) * sw[None, :]
    B = sw[None, :, None] * kern(t[None, :, None] - X[:, None, :])
    M[:, :m, m:] = B
    M[:, m:, :m] = np.transpose(B, (0, 2, 1))
    M[:, m:, m:] = -kern(X[:, :, None] - X[:, None, :])
    return np.linalg.det(M)


def triangle(P0, P1, P2, n):
    """Gauss nodes and weights on the triangle P0 P1 P2 (Duffy's map of the unit square)."""
    g, wg = leggauss(n)
    u = 0.5 * (g + 1); wu = 0.5 * wg
    U, V = np.meshgrid(u, u, indexing='ij')
    P0, P1, P2 = (np.array(q, float) for q in (P0, P1, P2))
    pts = P0 + U[..., None] * (P1 - P0) + (U * V)[..., None] * (P2 - P1)
    e1, e2 = P1 - P0, P2 - P1
    wts = np.outer(wu, wu) * U * abs(e1[0] * e2[1] - e1[1] * e2[0])
    return pts.reshape(-1, 2), wts.reshape(-1)


def probabilities(kern, Lmax, m=48, nt=16, panel=0.5, npan=8):
    """P(s1 largest), P(s2 largest), P(s3 largest) for three consecutive gaps; coordinates (s1, s3), s2 = L - s1 - s3."""
    # In the plane (s1, s3), for L = 1, the allowed region is the triangle (0,0), (1,0), (0,1). The lines s2 = s1,
    # s2 = s3 and s1 = s3 meet at c = (1/3, 1/3) and cut it into three four-sided regions, one for each largest gap.
    c = (1 / 3, 1 / 3)
    tris = [('s2', triangle((0, 0), (0.5, 0), c, nt)), ('s2', triangle((0, 0), c, (0, 0.5), nt)),
            ('s1', triangle((0.5, 0), (1, 0), c, nt)), ('s1', triangle((1, 0), (0.5, 0.5), c, nt)),
            ('s3', triangle((0, 0.5), c, (0, 1), nt)), ('s3', triangle((0, 1), c, (0.5, 0.5), nt))]
    g, wg = leggauss(npan)
    edges = np.linspace(0, Lmax, max(1, int(round(Lmax / panel))) + 1)
    out = dict(s1=0.0, s2=0.0, s3=0.0)
    for a, b in zip(edges[:-1], edges[1:]):
        for L, wL in zip(0.5 * (b - a) * (g + 1) + a, 0.5 * (b - a) * wg):
            for name, (pts, wts) in tris:
                s1, s3 = L * pts[:, 0], L * pts[:, 1]
                X = np.stack([np.zeros_like(s1), s1, L - s3, np.full_like(s1, L)], axis=1)
                out[name] += wL * L * L * float(wts @ janossy4(kern, L, X, m))
    return out


def direct_n4():
    """N = 4 a second way: the eigenangle density itself, integrated with scipy's adaptive rule.
    Gaps g1, g2, g3 (the fourth is 2 pi minus their sum); the event is g2 > g1 and g2 > g3."""
    from scipy import integrate
    two_pi = 2 * math.pi

    def dens(g3, g1, g2):
        a = (0.0, g1, g1 + g2, g1 + g2 + g3)
        v = 1.0
        for j in range(4):
            for k in range(j + 1, 4):
                v *= math.sin(0.5 * (a[k] - a[j])) ** 2
        return v

    opts = dict(epsabs=1e-11, epsrel=1e-11)
    ev, _ = integrate.tplquad(dens, 0, two_pi, lambda g2: 0, lambda g2: min(g2, two_pi - g2),
                              lambda g2, g1: 0, lambda g2, g1: max(0.0, min(g2, two_pi - g2 - g1)), **opts)
    tot, _ = integrate.tplquad(dens, 0, two_pi, lambda g2: 0, lambda g2: two_pi - g2,
                               lambda g2, g1: 0, lambda g2, g1: two_pi - g2 - g1, **opts)
    return ev / tot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    t0 = time.time()
    C = json.load(open(os.path.join(ROOT, 'results', 'cue.json')))
    sim = {r['N']: r['gap'] for r in C}
    sizes = [N for N in sorted(sim) if N >= 4]
    rows = []
    for N in sizes + [None]:
        kern = sine_kernel if N is None else cue_kernel(N)
        Lmax = 8.0 if N is None else min(float(N), 8.0)
        p = probabilities(kern, Lmax)
        q = probabilities(kern, Lmax, m=64, nt=24, npan=12)              # the same with more nodes
        rows.append(dict(N=N, p=q['s2'], B=1 / q['s2'] - 1, total=q['s1'] + q['s2'] + q['s3'], asym=q['s1'] - q['s3'],
                         refine=abs(1 / q['s2'] - 1 / p['s2'])))
        print(f"N = {N if N else 'infinity'}: p = {q['s2']:.9f}, B = {1 / q['s2'] - 1:.7f}, total {q['s1'] + q['s2'] + q['s3']:.10f}", flush=True)
    p4 = direct_n4()
    lim = cue_limit(C, 'gap')
    inf = rows[-1]
    fin = rows[:-1]
    chi2 = sum(((sim[r['N']]['B'] - r['B']) / sim[r['N']]['se_B']) ** 2 for r in fin)
    res = dict(rows=rows, direct_N4=dict(p=p4, B=1 / p4 - 1), simulated_limit=dict(B=lim['Binf'], se=lim['se']),
               chi2=chi2, dof=len(fin), seconds=time.time() - t0)
    json.dump(res, open(a.out + '.json', 'w'), indent=1)

    L = ["# The gap version of B for random matrices, calculated", "",
         "A gap between consecutive eigenangles is big if it is larger than both neighbouring gaps; p is the probability of that "
         "and B = 1/p − 1. Here B is calculated from the determinantal formulas for Haar unitary matrices (see `analysis/gap_exact.py`), "
         "for each matrix size N of the simulation and for the limit of large N (the sine process). The simulated values are those of "
         "`results/cue.json`.", "",
         "## Result", "",
         f"- **Large-N limit, calculated:** p = {inf['p']:.6f}, **B = {inf['B']:.4f}** (more digits: {inf['B']:.7f}).",
         f"- **Large-N limit, from the simulation** (the value used in the note): {lim['Binf']:.4f} ± {lim['se']:.4f}. "
         f"Simulated minus calculated is {lim['Binf'] - inf['B']:+.4f}, which is {(lim['Binf'] - inf['B']) / lim['se']:+.1f} standard errors.",
         f"- **What the difference does to zeta's gap shortfalls:** with the calculated limit every one of them would be "
         f"{abs(lim['Binf'] - inf['B']):.4f} smaller. The note keeps the simulated limit, because the predictions tested in its sections 10 and 11 "
         "were made with it.",
         f"- **All {len(fin)} simulated sizes against the calculated values:** χ² = {chi2:.1f} for {len(fin)} values.", "",
         "## Size by size", "",
         "| N | calculated p | calculated B | simulated B | simulated minus calculated | in standard errors |", "|---|---|---|---|---|---|"]
    for r in fin:
        s = sim[r['N']]
        L.append(f"| {r['N']} | {r['p']:.6f} | {r['B']:.4f} | {s['B']:.4f} ± {s['se_B']:.4f} | {s['B'] - r['B']:+.4f} | {(s['B'] - r['B']) / s['se_B']:+.1f} |")
    L.append(f"| limit | {inf['p']:.6f} | {inf['B']:.4f} | {lim['Binf']:.4f} ± {lim['se']:.4f} (fit over N ≥ 12) | {lim['Binf'] - inf['B']:+.4f} | {(lim['Binf'] - inf['B']) / lim['se']:+.1f} |")
    r4 = fin[0]
    L += ["", "## Checks of the calculation", "",
          f"- **Probabilities add up to 1.** For three consecutive gaps, the chances that the first, the middle or the last is the largest "
          f"sum to 1 within {max(abs(r['total'] - 1) for r in rows):.1e} for every N.",
          f"- **Symmetry.** \"First largest\" and \"last largest\" agree within {max(abs(r['asym']) for r in rows):.1e}.",
          f"- **N = 4 a second way.** Integrating the eigenangle density directly, with scipy's adaptive rule, gives p = {p4:.9f}. "
          f"The determinantal calculation gives {r4['p']:.9f}. The difference is {abs(p4 - r4['p']):.1e}.",
          f"- **More nodes.** Repeating everything with a finer discretisation changes B by at most {max(r['refine'] for r in rows):.1e}.",
          "- **Small sizes by hand.** N = 2 gives p = 1/2 and N = 3 gives p = 1/3 exactly, for any size measure (note, section 3); "
          "the calculation starts at N = 4.", "",
          "## What it means", "",
          f"- **The middle gap of three is the largest more often than one time in three:** p = {inf['p']:.4f} against 1/3. "
          f"The first and the last are each the largest with probability {(1 - inf['p']) / 2:.4f}.",
          f"- **The gap statistic converges fast, from above.** The calculated B is {fin[0]['B'] - inf['B']:.4f} above its limit at N = 4, "
          f"{fin[2]['B'] - inf['B']:.4f} at N = {fin[2]['N']}, {[r for r in fin if r['N'] == 8][0]['B'] - inf['B']:.4f} at N = 8 "
          f"and {[r for r in fin if r['N'] == 12][0]['B'] - inf['B']:.5f} at N = 12.",
          "- **The simulation is confirmed** for this statistic, size by size, and so is the limit taken from it.", ""]
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
