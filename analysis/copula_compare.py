"""How much of zeta's deficit (B_CUE_limit - B) is already in the lag-1 / lag-2 correlations of log size?

Usage:
    python analysis/copula_compare.py --zeta results/phase2_flat.json --cue results/cue.json --size flat --out results/phase2_copula_flat

The Gaussian-copula prediction depends on rho1 and rho2 only through
    r = corr(X0 - X-1, X0 - X1) = (1 - 2 rho1 + rho2) / (2 (1 - rho1)),
the correlation of the two "drops" from a coil to its neighbours. A slowly varying component shared by
neighbouring coils raises rho1 and rho2 together and cancels out of r.
For CUE, rho1 and rho2 keep growing with N while B stays flat, so r (not rho1) is the quantity to compare.
Writes <out>.md.
"""
import argparse, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from cuelimit import cue_limit, NMIN


def r_of(r1, r2):
    return (1 - 2 * r1 + r2) / (2 * (1 - r1))


def copula_B(r1, r2):
    p = 0.25 + math.asin(max(-1, min(1, r_of(r1, r2)))) / (2 * math.pi)
    return 1 / p - 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--zeta', required=True)
    ap.add_argument('--cue', required=True)
    ap.add_argument('--size', default='flat', choices=['flat', 'reach', 'gap'])
    ap.add_argument('--nmin', type=int, default=NMIN, help='CUE sizes >= this enter the 1/N^2 fits that give the limits')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    Z = sorted(json.load(open(a.zeta)), key=lambda r: r['N0'])
    C = sorted(json.load(open(a.cue)), key=lambda r: r['N'])
    lines = [f"# Copula view of zeta vs CUE, size = {a.size}", "",
             "r = corr(X0 − X−1, X0 − X1) from the lag-1 and lag-2 correlations of log size. B_cop is the Gaussian-copula B.", "",
             "## CUE", "", "| N | ρ₁ | ρ₂ | r | B_cop | B measured |", "|---|---|---|---|---|---|"]
    for row in C:
        if row['N'] < 4: continue
        s = row[a.size]
        bc = copula_B(s['rho1'], s['rho2'])
        lines.append(f"| {row['N']} | {s['rho1']:+.4f} | {s['rho2']:+.4f} | {r_of(s['rho1'], s['rho2']):.4f} | {bc:.4f} | {s['B']:.4f} ± {s['se_B']:.4f} |")
    # limits from the fit value = limit + b/N^2 over N >= nmin (see cuelimit.py)
    LB = cue_limit(C, a.size, a.nmin, 'B'); LC = cue_limit(C, a.size, a.nmin, 'B_cop')
    Binf, Bcop_inf = LB['Binf'], LC['Binf']
    r_inf = math.sin(2 * math.pi * (1 / (Bcop_inf + 1) - 0.25))
    lines += ["", f"Limits from fits of the form limit + b/N² over N ≥ {a.nmin}: B limit {Binf:.4f} ± {LB['se']:.4f}; "
              f"copula B limit {Bcop_inf:.4f} ± {LC['se']:.4f} (error from the scatter), which corresponds to r = {r_inf:.4f}. "
              f"The copula reproduces {(Bcop_inf - 2) / (Binf - 2):.0%} of CUE's B − 2.", "",
              "## Zeta", "",
              "\"Share of B − 2\" is (B_cop − 2)/(B − 2): how much of the departure from independent sizes the copula reproduces.", "",
              "| first zero | N0 | ρ₁ | ρ₂ | r | B_cop ± se | B ± se | share of B − 2 | deficit B_lim − B | copula deficit B_cop,CUE − B_cop | share of deficit in copula |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in Z:
        d = Binf - r['B']; dc = Bcop_inf - r['B_cop']
        lines.append(f"| {r['first_zero']:,} | {r['N0']:.3f} | {r['rho1']:+.4f} | {r['rho2']:+.4f} | {r_of(r['rho1'], r['rho2']):.4f} | "
                     f"{r['B_cop']:.4f} ± {r['se_B_cop']:.4f} | {r['B']:.4f} ± {r['se_B']:.4f} | {(r['B_cop'] - 2) / (r['B'] - 2):.0%} | "
                     f"{d:.4f} | {dc:.4f} | {dc / d:.0%} |")
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
