"""Large-N limit of a CUE statistic, used by every script that compares zeta with random matrices.

CUE's B approaches its limit like 1/N^2 (finite-size corrections of CUE local statistics are of that order:
Bornemann, Forrester, Mays, Stud. Appl. Math. 138 (2017)). For coil sizes the offset is still about -0.010 at
N = 12, so a plain average over N >= 12 sits below the true limit. The limit used everywhere is therefore the
intercept of the weighted fit

    B(N) = B_inf + b / N^2      over N >= nmin (default 12).

Why 12: the fitted b drifts when smaller matrices are included (about -1.44 from N >= 4, -0.69 from N >= 12 for
flat length), which signals a higher-order term at small N. From N >= 12 the intercept agrees with the fit that
adds a 1/N^4 term and with the direct high-precision runs at N = 48, 64 and 96.

Run this file to see how the estimate depends on the choices (written to <out>.md):
    python analysis/cuelimit.py --cue results/cue.json --out results/cue_limit
"""
import argparse, json, math, sys
import numpy as np

NMIN = 12


def copula_B(r1, r2):
    r = (1 - 2 * r1 + r2) / (2 * (1 - r1))
    return 1 / (0.25 + math.asin(max(-1, min(1, r))) / (2 * math.pi)) - 1


def _series(C, size, quantity, nmin):
    rows = sorted([r for r in C if r['N'] >= nmin], key=lambda r: r['N'])
    N = np.array([r['N'] for r in rows], float)
    if quantity == 'B':
        y = np.array([r[size]['B'] for r in rows]); se = np.array([max(r[size]['se_B'], 1e-4) for r in rows])
    else:  # copula B from the stored correlations; cue.json has no errors for them
        y = np.array([copula_B(r[size]['rho1'], r[size]['rho2']) for r in rows]); se = None
    return N, y, se


def _wls(X, y, se):
    """Weighted least squares. Without errors: unweighted, with the covariance scaled by the residual scatter."""
    w = np.ones(len(y)) if se is None else 1 / se ** 2
    cov = np.linalg.inv(X.T @ (X * w[:, None]))
    beta = cov @ X.T @ (w * y)
    chi2 = float((w * (y - X @ beta) ** 2).sum())
    dof = len(y) - X.shape[1]
    if se is None:
        cov = cov * chi2 / max(dof, 1); chi2 = float('nan')
    return beta, np.sqrt(np.diag(cov)), chi2, dof


def cue_limit(C, size, nmin=NMIN, quantity='B', powers=(2,)):
    """Intercept of B(N) = B_inf + sum_p b_p / N^p over N >= nmin. Returns a dict: Binf, se, b, se_b, chi2, dof, n."""
    N, y, se = _series(C, size, quantity, nmin)
    X = np.vstack([np.ones_like(N)] + [N ** -float(p) for p in powers]).T
    beta, bse, chi2, dof = _wls(X, y, se)
    return dict(Binf=float(beta[0]), se=float(bse[0]), b=float(beta[1]), se_b=float(bse[1]), chi2=chi2, dof=dof, n=len(N))


def plain_mean(C, size, nmin, quantity='B'):
    N, y, se = _series(C, size, quantity, nmin)
    if se is None:
        return float(y.mean()), float(y.std(ddof=1) / math.sqrt(len(y))), len(y)
    w = 1 / se ** 2
    return float((w * y).sum() / w.sum()), float(1 / math.sqrt(w.sum())), len(y)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cue', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    C = json.load(open(a.cue))
    sizes = [s for s in ('flat', 'reach', 'gap') if s in C[0]]
    lines = ["# CUE large-N limits", "", f"Input: `{a.cue}`. The value used by the other scripts is the 1/N² fit over N ≥ {NMIN} (bold).", ""]
    for q, qname in (('B', 'B (measured)'), ('B_cop', 'copula B (from ρ₁, ρ₂; no per-N errors, so its errors come from the scatter)')):
        for s in sizes:
            lines += [f"## {s}: {qname}", "", "| estimate | limit | 1/N² coefficient b | χ² / dof |", "|---|---|---|---|"]
            for nmin in (12, 32, 48):
                if sum(1 for r in C if r['N'] >= nmin) >= 2:
                    m, se, n = plain_mean(C, s, nmin, q)
                    lines.append(f"| plain mean over N ≥ {nmin} ({n} sizes) | {m:.4f} ± {se:.4f} | | |")
            for nmin in (4, 6, 8, 12, 16):
                f = cue_limit(C, s, nmin, q)
                chi = '' if math.isnan(f['chi2']) else f"{f['chi2']:.1f} / {f['dof']}"
                val = f"{f['Binf']:.4f} ± {f['se']:.4f}"
                lines.append(f"| fit B∞ + b/N², N ≥ {nmin} ({f['n']} sizes) | {'**' + val + '**' if nmin == NMIN else val} | {f['b']:+.3f} ± {f['se_b']:.3f} | {chi} |")
            f = cue_limit(C, s, 6, q, powers=(2, 4))
            chi = '' if math.isnan(f['chi2']) else f"{f['chi2']:.1f} / {f['dof']}"
            lines.append(f"| fit B∞ + b/N² + c/N⁴, N ≥ 6 | {f['Binf']:.4f} ± {f['se']:.4f} | {f['b']:+.3f} ± {f['se_b']:.3f} | {chi} |")
            lines.append("")
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
