"""Summarise the hybrid-model scan against zeta.

Usage:
    python analysis/hybrid_report.py --scan results/hybrid_scan.json --zeta results/phase2_flat.json --size flat --out results/hybrid_report_flat

For each model height N0 it interpolates zeta's B (linearly in N0 between the neighbouring zeta windows), then finds
X* where the model's B equals zeta's (linear interpolation of B in log X between the bracketing scan points), with a
1-sigma range from the model and zeta errors. It also reports M* = N0 / (e^gamma log X*), the number of zeros in the
model's Hadamard part (Gonek-Hughes-Keating: the zero product has degree about log T / (e^gamma log X)).
Writes <out>.md.
"""
import argparse, json, math, sys
import numpy as np

EG = math.exp(0.5772156649015329)


def zeta_at(Z, N0):
    xs = np.array([r['N0'] for r in Z]); ys = np.array([r['B'] for r in Z]); se = np.array([r['se_B'] for r in Z])
    o = np.argsort(xs); xs, ys, se = xs[o], ys[o], se[o]
    if N0 <= xs[0]: i = 0
    elif N0 >= xs[-1]: i = len(xs) - 2
    else: i = int(np.searchsorted(xs, N0)) - 1
    w = (N0 - xs[i]) / (xs[i + 1] - xs[i])
    return float(ys[i] + w * (ys[i + 1] - ys[i])), float(math.hypot((1 - w) * se[i], w * se[i + 1]))


def crossing(lx, B, target):
    """log X where the piecewise-linear B(log X) first falls to target (B decreases with X), or nan."""
    for i in range(len(lx) - 1):
        lo, hi = min(B[i], B[i + 1]), max(B[i], B[i + 1])
        if lo <= target <= hi and B[i] != B[i + 1]:
            return lx[i] + (target - B[i]) / (B[i + 1] - B[i]) * (lx[i + 1] - lx[i])
    return float('nan')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scan', required=True)
    ap.add_argument('--zeta', required=True)
    ap.add_argument('--size', default='flat', choices=['flat', 'reach'])
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    R = json.load(open(a.scan)); Z = json.load(open(a.zeta))
    lines = [f"# Hybrid model vs zeta, size = {a.size}", "",
             f"Scan: `{a.scan}`; zeta: `{a.zeta}`. Model B ± se for each height N0 and Euler-product length X.", ""]
    for mode, weight in sorted({(r['nmode'], r['weight']) for r in R}):
        rows = [r for r in R if r['nmode'] == mode and r['weight'] == weight]
        Xs = sorted({r['X'] for r in rows}); N0s = sorted({r['N0'] for r in rows})
        Ns = sorted({r['N'] for r in rows})
        lines += [f"## Matrix size: {mode} (N = {'round(N0)' if mode == 'match' else Ns[0]}), weight {weight}", "",
                  "| N0 | " + " | ".join(f"X = {x:g}" for x in Xs) + " | zeta B (interpolated) | X* | M* = N0/(e^γ log X*) |",
                  "|---|" + "---|" * len(Xs) + "---|---|---|"]
        for N0 in N0s:
            d = {r['X']: r[a.size] for r in rows if r['N0'] == N0}
            zb, zse = zeta_at(Z, N0)
            lx = np.log(np.array([x for x in Xs if x > 1]))
            B = np.array([d[x]['B'] for x in Xs if x > 1]); se = np.array([d[x]['se_B'] for x in Xs if x > 1])
            l0 = crossing(lx, B, zb)
            if math.isfinite(l0):
                i = int(np.searchsorted(lx, l0)) - 1; i = min(max(i, 0), len(lx) - 2)
                slope = (B[i + 1] - B[i]) / (lx[i + 1] - lx[i])
                sl = math.hypot(zse, math.hypot(se[i], se[i + 1]) / math.sqrt(2)) / abs(slope)
                xs = f"{math.exp(l0):.1f} ({math.exp(l0 - sl):.1f}–{math.exp(l0 + sl):.1f})"
                ms = f"{N0 / (EG * l0):.2f} ({N0 / (EG * (l0 + sl)):.2f}–{N0 / (EG * (l0 - sl)):.2f})" if l0 - sl > 0 else "n/a"
            else:
                xs, ms = "none in range", "n/a"
            lines.append(f"| {N0:g} | " + " | ".join(f"{d[x]['B']:.4f} ± {d[x]['se_B']:.4f}" for x in Xs) +
                         f" | {zb:.4f} ± {zse:.4f} | {xs} | {ms} |")
        lines.append("")
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
