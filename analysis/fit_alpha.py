"""Fit how zeta's B approaches the CUE limit: deficit d = B_inf - B = c / N0^alpha.

Usage:
    python analysis/fit_alpha.py --zeta results/phase2_flat.json --cue results/cue.json --size flat --out results/phase2_alpha_flat

Differences from the quick fit in compare.py:
- The CUE limit's uncertainty is one shared offset for every window, so it goes into the covariance
  as a fully correlated term (Cov_ij = se_i^2 delta_ij + se_inf^2), not as independent per-window noise.
- The fit is done on d itself (not log d), with alpha profiled on a grid and c solved exactly for each alpha.
  The 1-sigma range of alpha is where chi2 rises by 1 above its minimum.
- It also fits d = a/N0 + b/N0^2 (a 1/N0 law with the next correction) and d = a/N0^2 + b/N0^3 (1/N0^2 leading,
  as BBLM predict for spacing statistics, with its next correction), as alternatives to a pure power.
- At fixed alpha = 1 and 2 it also fits the zeta limit freely (B = B_lim - c / N0^alpha, no CUE input),
  to see whether the extrapolated zeta limit agrees with the CUE value.
- Every fit is repeated without the first window (zeros 1-500k), whose heights spread over N0 = 1..10.8,
  and without the highest window.
- The windows below zero #10^12 are fitted on their own first. The predictions of the note for #10^12 came from
  those fits, and the window there was scanned afterwards as a test. The same holds one step up: the predictions
  for #10^13 came from the fits to the windows below #10^13. Then all windows are fitted together.
Only numpy is needed.
"""
import argparse, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from cuelimit import cue_limit as _cue_limit, NMIN

NEW_FROM = 10 ** 12     # windows from this zero number on were scanned after the predictions of the note were written down
TESTS = (10 ** 12, 10 ** 13, 10 ** 14)    # a window starting at one of these was scanned as a test of fits to the windows below it
PREDICTED_IN = {10 ** 12: 6, 10 ** 13: 10, 10 ** 14: 11}   # the section of docs/note.md that recorded the predictions for it
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')


def zero_name(n):
    """10**12 -> '10¹²'."""
    e = len(str(n)) - 1
    return '10' + str(e).translate(SUP) if n == 10 ** e else f'{n:,}'


def cue_limit(C, size, nmin=NMIN, quantity='B'):
    """CUE large-N limit and its standard error: intercept of B = B_inf + b/N^2 over N >= nmin (see cuelimit.py)."""
    L = _cue_limit(C, size, nmin, quantity)
    return L['Binf'], L['se']


def gls(X, y, cov):
    """Generalised least squares y = X beta. Returns beta, cov(beta), chi2."""
    Ci = np.linalg.inv(cov)
    cb = np.linalg.inv(X.T @ Ci @ X)
    beta = cb @ X.T @ Ci @ y
    r = y - X @ beta
    return beta, cb, float(r @ Ci @ r)


def profile_alpha(N0, d, cov, grid):
    chi = np.empty(len(grid)); cs = np.empty(len(grid))
    for i, al in enumerate(grid):
        beta, _, c2 = gls((N0 ** -al)[:, None], d, cov)
        chi[i] = c2; cs[i] = beta[0]
    j = int(np.argmin(chi))
    inside = grid[chi <= chi[j] + 1]
    return grid[j], cs[j], chi[j], float(inside.min()), float(inside.max()), chi, cs


def n0_of_zero(n):
    """N0 = ln(t/2pi) at zero number n, from the smooth count n = x (ln x - 1) + 7/8 with x = t/2pi (Newton)."""
    x = n / math.log(n)
    for _ in range(60):
        x -= (x * (math.log(x) - 1) + 0.875 - n) / math.log(x)
    return math.log(x)


def fit_block(Z, Binf, Binf_se, label):
    N0 = np.array([r['N0'] for r in Z]); B = np.array([r['B'] for r in Z]); se = np.array([r['se_B'] for r in Z])
    n = len(Z)
    d = Binf - B
    cov = np.diag(se ** 2) + Binf_se ** 2
    grid = np.linspace(-1.0, 5.0, 6001)
    al, c, chimin, lo, hi, chi, cs = profile_alpha(N0, d, cov, grid)
    edge = ' (range reaches the grid edge)' if lo <= grid[0] or hi >= grid[-1] else ''
    out = [f"### {label} ({n} windows, N0 = {N0.min():.2f} to {N0.max():.2f})", "",
           f"Free α, CUE limit fixed at {Binf:.4f} ± {Binf_se:.4f} (correlated): **α = {al:.2f}** "
           f"(1σ range {lo:.2f} to {hi:.2f}{edge}), c = {c:.3f}, χ² = {chimin:.2f} for {n - 2} dof", ""]
    out.append("| fixed α | c | χ² | dof | p-value (approx.) |")
    out.append("|---|---|---|---|---|")
    for fa in (0.5, 1.0, 1.5, 2.0):
        beta, _, c2 = gls((N0 ** -fa)[:, None], d, cov)
        out.append(f"| {fa:g} | {beta[0]:.3f} | {c2:.2f} | {n - 1} | {chi2_sf(c2, n - 1):.3g} |")
    # leading 1/N0 with a subleading 1/N0^2 correction (same number of parameters as the free power law)
    beta, cb, c2 = gls(np.vstack([N0 ** -1.0, N0 ** -2.0]).T, d, cov)
    fitA = (beta, cb, (-1.0, -2.0))
    out += ["", f"1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = {beta[0]:.3f} ± {math.sqrt(cb[0, 0]):.3f}, "
            f"b = {beta[1]:.2f} ± {math.sqrt(cb[1, 1]):.2f}, χ² = {c2:.2f} for {n - 2} dof (p = {chi2_sf(c2, n - 2):.2g})"]
    # the alternative with 1/N0^2 leading (as for spacing statistics via BBLM) plus its next correction
    beta, cb, c2 = gls(np.vstack([N0 ** -2.0, N0 ** -3.0]).T, d, cov)
    fitB = (beta, cb, (-2.0, -3.0))
    out += ["", f"1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = {beta[0]:.2f} ± {math.sqrt(cb[0, 0]):.2f}, "
            f"b = {beta[1]:.1f} ± {math.sqrt(cb[1, 1]):.1f}, χ² = {c2:.2f} for {n - 2} dof (p = {chi2_sf(c2, n - 2):.2g})"]
    # what the two forms predict higher up (the errors are the fit's own; they share the same data, so they are correlated)
    out += ["", "Extrapolated deficit under each two-term form:", "",
            "| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |", "|---|---|---|---|---|"]
    for zn in (1e11, 1e12, 1e13, 1e14, 1e15):
        x0 = n0_of_zero(zn)
        pr = []
        for beta, cb, pw in (fitA, fitB):
            g = np.array([x0 ** pw[0], x0 ** pw[1]])
            pr.append((float(g @ beta), float(math.sqrt(g @ cb @ g))))
        out.append(f"| 10^{int(round(math.log10(zn)))} | {x0:.2f} | {pr[0][0]:.4f} ± {pr[0][1]:.4f} | {pr[1][0]:.4f} ± {pr[1][1]:.4f} | {pr[0][0] - pr[1][0]:.4f} |")
    out += ["", "Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:", "",
            "| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |", "|---|---|---|---|---|---|---|"]
    for fa in (1.0, 2.0):
        X = np.vstack([np.ones(n), -(N0 ** -fa)]).T
        beta, cb, c2 = gls(X, B, np.diag(se ** 2))
        bl, bl_se = beta[0], math.sqrt(cb[0, 0])
        diff_se = math.hypot(bl_se, Binf_se)
        out.append(f"| {fa:g} | {bl:.4f} ± {bl_se:.4f} | {beta[1]:.3f} | {c2:.2f} | {n - 2} | {chi2_sf(c2, n - 2):.2g} | "
                   f"{bl - Binf:+.4f} ± {diff_se:.4f} ({(bl - Binf) / diff_se:+.1f}σ) |")
    return out, dict(alpha=al, alpha_lo=lo, alpha_hi=hi, c=c, chi2=chimin, n=n)


def chi2_sf(x, k):
    """Upper tail of chi-square with k dof (regularised gamma, series/continued fraction). No scipy needed."""
    if x <= 0: return 1.0
    a, z = k / 2, x / 2
    if z < a + 1:
        s = term = 1 / a; ap = a
        for _ in range(500):
            ap += 1; term *= z / ap; s += term
            if abs(term) < abs(s) * 1e-14: break
        return max(0.0, 1 - s * math.exp(-z + a * math.log(z) - math.lgamma(a)))
    b = z + 1 - a; c = 1 / 1e-300; dd = 1 / b; h = dd
    for i in range(1, 500):
        an = -i * (i - a); b += 2
        dd = an * dd + b; dd = 1e-300 if abs(dd) < 1e-300 else dd
        c = b + an / c; c = 1e-300 if abs(c) < 1e-300 else c
        dd = 1 / dd; de = dd * c; h *= de
        if abs(de - 1) < 1e-14: break
    return math.exp(-z + a * math.log(z) - math.lgamma(a)) * h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--zeta', required=True)
    ap.add_argument('--cue', required=True)
    ap.add_argument('--size', default='flat', choices=['flat', 'reach', 'gap'])
    ap.add_argument('--nmin', type=int, default=NMIN, help='CUE sizes >= this enter the 1/N^2 fit that gives the limit')
    ap.add_argument('--quantity', default='B', choices=['B', 'B_cop'],
                    help='B_cop fits the Gaussian-copula B instead; its CUE limit comes from the same 1/N^2 fit applied to '
                         'the copula B of each N (errors from the scatter, because cue.json stores none for rho1, rho2)')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    Z = sorted(json.load(open(a.zeta)), key=lambda r: r['N0'])
    C = json.load(open(a.cue))
    Binf, Binf_se = cue_limit(C, a.size, a.nmin, a.quantity)
    if a.quantity == 'B':
        src = f"CUE limit = intercept of the fit B = B∞ + b/N² over N ≥ {a.nmin}"
    else:
        src = f"CUE copula limit = intercept of the fit copula B = B∞ + b/N² over N ≥ {a.nmin} (se from the scatter)"
        Z = [dict(r, B=r['B_cop'], se_B=r['se_B_cop']) for r in Z]
    lines = [f"# Zeta deficit fit, size = {a.size}, quantity = {a.quantity}", "",
             f"Inputs: `{a.zeta}`, `{a.cue}`. {src}: {Binf:.4f} ± {Binf_se:.4f}.", "",
             "| first zero | n | N0 | B ± se | deficit |", "|---|---|---|---|---|"]
    for r in Z:
        lines.append(f"| {r['first_zero']:,} | {r['n']:,} | {r['N0']:.3f} | {r['B']:.4f} ± {r['se_B']:.4f} | {Binf - r['B']:.4f} |")
    lines.append("")
    res = {}

    def family(rows, label, tag, with_top=True):
        """The fits on these windows, then without the lowest window, then without the highest."""
        nonlocal lines
        blk, res[tag] = fit_block(rows, Binf, Binf_se, label)
        lines += blk + [""]
        rest = [r for r in rows if r['first_zero'] != 1]
        if len(rest) >= 3 and len(rest) < len(rows):
            blk, res[tag + '_no_first'] = fit_block(rest, Binf, Binf_se, label + ", without zeros 1–500k")
            lines += blk + [""]
        if with_top and len(rows) >= 5:
            blk, res[tag + '_no_top'] = fit_block(rows[:-1], Binf, Binf_se, label + ", without the highest of them")
            lines += blk + [""]

    stages = [T for T in TESTS if 3 <= len([r for r in Z if r['first_zero'] < T]) < len(Z)]
    if stages:
        if len(stages) == 1:
            lines += ["The windows below zero #10¹² come first: the note's predictions for #10¹² were made from fits to them (section 6), "
                      "before the window there was scanned. The fits to all windows follow.", ""]
        elif len(stages) == 2:
            lines += ["Two windows were scanned as tests. The note's predictions for zero #10¹² were made from fits to the windows below it "
                      "(section 6), and its predictions for zero #10¹³ from fits to the windows below that (section 10), each before the "
                      "window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, all windows.", ""]
        else:
            where = ", ".join(f"zero #{zero_name(T)} (section {PREDICTED_IN[T]})" for T in stages)
            order = ", ".join(f"the windows below #{zero_name(T)}" for T in stages)
            lines += [f"{len(stages)} windows were scanned as tests: those from {where}. The section named is the one of the note that "
                      "recorded the predictions, each time from fits to the windows below the tested one and before the window there was "
                      f"scanned. So the fits come in that order: {order}, all windows.", ""]
        for k, T in enumerate(stages):
            low = [r for r in Z if r['first_zero'] < T]
            # the first stage keeps its old tags; "without the highest" of a later stage is the stage before it
            family(low, f"Windows below zero #{zero_name(T)}", 'lower' if T == NEW_FROM else f'lower_1e{len(str(T)) - 1}', with_top=k == 0)
        family(Z, "All windows", 'all', with_top=False)      # without the highest window is the block above
    else:
        family(Z, "All windows", 'all')
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    json.dump(dict(size=a.size, quantity=a.quantity, Binf=Binf, Binf_se=Binf_se, fits=res), open(a.out + '.json', 'w'), indent=1)
    sys.stdout.reconfigure(errors='replace')  # Windows pipes default to cp1252
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
