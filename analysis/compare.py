"""Compare zeta's B(T) with CUE's B(N): limit value, how fast each approaches it, and the matching matrix size.

Usage:
    python analysis/compare.py --zeta results/flat_whole.json --cue results/cue.json --size flat --out results/compare_flat
Writes <out>.md (tables + fits) and <out>.png (plot) if matplotlib is available.
"""
import argparse, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from cuelimit import cue_limit, NMIN

LAMBDA = 1.57314


def wls(x, y, se):
    """Weighted least squares y = a + b x. Returns a, b, se_a, se_b, chi2, dof."""
    w = 1 / np.asarray(se) ** 2
    X = np.vstack([np.ones_like(x), x]).T
    W = np.diag(w)
    cov = np.linalg.inv(X.T @ W @ X)
    beta = cov @ X.T @ W @ y
    res = y - X @ beta
    chi2 = float((res ** 2 * w).sum())
    return float(beta[0]), float(beta[1]), float(math.sqrt(cov[0, 0])), float(math.sqrt(cov[1, 1])), chi2, len(y) - 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--zeta', required=True)
    ap.add_argument('--cue', required=True)
    ap.add_argument('--size', default='flat', choices=['flat', 'reach', 'gap'])
    ap.add_argument('--out', required=True)
    ap.add_argument('--nmin', type=int, default=NMIN, help='CUE sizes >= this enter the fit B = B_inf + b/N^2 that gives the limit')
    a = ap.parse_args()
    Z = json.load(open(a.zeta))
    C = sorted(json.load(open(a.cue)), key=lambda r: r['N'])
    cN = np.array([r['N'] for r in C], float)
    cB = np.array([r[a.size]['B'] for r in C])
    cse = np.array([max(r[a.size]['se_B'], 1e-4) for r in C])
    L = cue_limit(C, a.size, a.nmin)   # limit = intercept of B = B_inf + b/N^2 over N >= nmin (see cuelimit.py)
    Binf, Binf_se, cb, cbse = L['Binf'], L['se'], L['b'], L['se_b']
    zN0 = np.array([r['N0'] for r in Z]); zB = np.array([r['B'] for r in Z]); zse = np.array([r['se_B'] for r in Z])
    lines = [f"# Zeta vs CUE: B for size = {a.size}\n",
             f"CUE limit, from the fit B = B_inf + b/N² over N ≥ {a.nmin}: **B_inf = {Binf:.4f} ± {Binf_se:.4f}**, "
             f"b = {cb:.3f} ± {cbse:.3f} (chi2/dof = {L['chi2']:.1f}/{L['dof']})\n",
             "## Zeta windows\n",
             "\"CUE at N_eff\" is the measured CUE curve read off at N = N_eff (linear interpolation between the simulated sizes): "
             "what identifying zeta with CUE of size N_eff would give for this statistic. N_eff is far too small here for a "
             "leading-order 1/N² formula to apply, so the measured curve is used instead.\n",
             "| first zero | N0 = ln(t/2π) | Neff (BBLM) | B ± se | CUE at N_eff | deficit B_inf − B | deficit × N0 | deficit × N0² | CUE N with same B |",
             "|---|---|---|---|---|---|---|---|---|"]
    order = np.argsort(cN)
    for r in Z:
        d = Binf - r['B']
        # invert CUE curve by linear interpolation over 3 <= N <= 20 (first bracketing pair; works for rising or falling curves)
        k = (cN >= 3) & (cN <= 20)
        xs, ys = cN[k], cB[k]
        nm = float('nan')
        for i in range(len(xs) - 1):
            if min(ys[i], ys[i + 1]) <= r['B'] <= max(ys[i], ys[i + 1]) and ys[i] != ys[i + 1]:
                nm = xs[i] + (r['B'] - ys[i]) / (ys[i + 1] - ys[i]) * (xs[i + 1] - xs[i]); break
        bblm = float(np.interp(r['Neff'], cN, cB))
        lines.append(f"| {r['first_zero']:,} | {r['N0']:.3f} | {r['Neff']:.3f} | {r['B']:.4f} ± {r['se_B']:.4f} | {bblm:.4f} | {d:.4f} | {d * r['N0']:.3f} | {d * r['N0'] ** 2:.2f} | {nm:.2f} |")
    # power-law fit of zeta deficit: log d = log c - alpha log N0
    d = Binf - zB
    ok = d > 0
    if ok.sum() >= 2:
        lse = np.sqrt((zse[ok] / d[ok]) ** 2 + (Binf_se / d[ok]) ** 2)
        A, Bc, Ase, Bse, chi, dof = wls(np.log(zN0[ok]), np.log(d[ok]), lse)
        lines += ["", f"Zeta deficit fit d = c / N0^α: **α = {-Bc:.2f} ± {Bse:.2f}**, c = {math.exp(A):.3f} (chi2/dof = {chi:.2f}/{dof}).",
                  "α ≈ 1 means zeta approaches the random-matrix value like 1/ln(t/2π); CUE itself approaches like 1/N²."]
        # fixed alpha = 1 and 2 for comparison
        for al in (1, 2):
            x = zN0[ok] ** -al
            w = 1 / (zse[ok] ** 2 + Binf_se ** 2)
            c = float((w * x * d[ok]).sum() / (w * x * x).sum())
            chi2 = float((w * (d[ok] - c * x) ** 2).sum())
            lines.append(f"- fixed α = {al}: c = {c:.3f}, chi2 = {chi2:.1f} for {ok.sum() - 1} dof")
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    sys.stdout.reconfigure(errors='replace')  # Windows pipes default to cp1252, which lacks π, α, χ
    print('\n'.join(lines))
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7.5, 4.6), dpi=140)
        k = cN >= 3
        ax.errorbar(cN[k], cB[k], yerr=cse[k], fmt='o-', color='#1240e0', ms=4, lw=1.2, label='CUE, matrix size N')
        ax.errorbar(zN0, zB, yerr=zse, fmt='s', color='#ff6a2b', ms=6, label='Riemann zeta, N0 = ln(t/2π)')
        zx = np.array([r['Neff'] for r in Z])
        ax.errorbar(zx, zB, yerr=zse, fmt='s', mfc='none', color='#ff6a2b', ms=6, label='zeta plotted at BBLM N_eff')
        ax.axhline(Binf, color='#1240e0', ls=':', lw=1, label=f'CUE limit {Binf:.3f}')
        ax.axhline(2, color='#8a93a6', ls='--', lw=1, label='independent sizes (exactly 2)')
        ax.set_xscale('log'); ax.set_xlabel('matrix size N (log scale)'); ax.set_ylabel('B: smaller coils between big coils')
        ax.set_title(f'B for coil size = {a.size}')
        ax.legend(fontsize=8, frameon=False, loc='lower right')
        for s in ('top', 'right'): ax.spines[s].set_visible(False)
        fig.tight_layout(); fig.savefig(a.out + '.png')
    except Exception as e:
        print('plot skipped:', e)


if __name__ == '__main__':
    main()
