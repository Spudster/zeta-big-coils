"""Check scanner zeros against mpmath's zetazero (independent, arbitrary-precision Riemann-Siegel).

Usage:
    python analysis/spotcheck.py PATH [PATH ...] [--n 10] [--seed 1]
For each file: the first coil plus --n random coils. Compares start_t with Im(zetazero(k)) and reports the largest
difference. Differences far below the local zero spacing (about 2*pi/ln(t/2pi)) mean the numbering and positions are right.
"""
import argparse, io, math, os, zipfile
import numpy as np
import mpmath as mp


def rows(path):
    if path.endswith('.zip'):
        z = zipfile.ZipFile(path); f = io.TextIOWrapper(z.open([n for n in z.namelist() if n.endswith('.csv')][0]))
    else:
        f = open(path)
    head = f.readline().strip().split(',')
    ia, it = head.index('coil_start_zero'), head.index('start_t')
    out = []
    for line in f:
        p = line.split(',')
        out.append((int(p[ia]), float(p[it])))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('paths', nargs='+')
    ap.add_argument('--n', type=int, default=10)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--rows', type=int, nargs='*', default=None,
                    help='instead of random coils, check these row numbers (0 = first coil) and print each difference')
    a = ap.parse_args()
    mp.mp.dps = 30
    rng = np.random.default_rng(a.seed)
    for path in a.paths:
        R = rows(path)
        if a.rows is not None:
            print(os.path.basename(path))
            for i in a.rows:
                if i >= len(R): continue
                k, t = R[i]
                ref = float(mp.im(mp.zetazero(k)))
                spacing = 2 * math.pi / math.log(max(t, 7.0) / (2 * math.pi))
                print(f"  zero #{k:>9,}  t = {t:>14.6f}  scanner - mpmath = {t - ref:+.2e}  ({abs(t - ref) / spacing:.1e} of the local spacing)", flush=True)
            continue
        pick = [0] + list(rng.choice(len(R), min(a.n, len(R) - 1), replace=False))
        worst = 0.0
        for i in pick:
            k, t = R[i]
            ref = float(mp.im(mp.zetazero(k)))
            worst = max(worst, abs(ref - t))
        tt = R[0][1]
        spacing = 2 * math.pi / math.log(tt / (2 * math.pi))
        print(f"{os.path.basename(path):<24} zeros #{R[0][0]:,}  checked {len(pick)}  max |scanner - mpmath| = {worst:.2e}  "
              f"(local spacing {spacing:.3f}, ratio {worst / spacing:.1e})", flush=True)


if __name__ == '__main__':
    main()
