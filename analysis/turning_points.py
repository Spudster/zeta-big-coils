"""Fraction of turning points and B for any column of a ZetaCoils CSV (default: the zero gaps).

Usage:
    python analysis/turning_points.py ../ZetaFunction/data/coils1m_part1.zip+../ZetaFunction/data/coils1m_part2.zip --col unfolded_gap

A turning point is a strict local maximum or minimum of the sequence. Tarnopolski (Phys. Rev. E 100, 062144, 2019,
Sec. VI.B) reports the fraction of turning points T = 0.709 for the normalised spacings of the first 10^6 + 1 zeros.
This script reproduces that number from our data as a check of the peak counting, and gives B = 1/p - 1 for the gaps,
where p is the fraction of peaks (strict local maxima) as in stats.py.
"""
import argparse, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from stats import load


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('path', help='CSV or zip; join consecutive runs with +')
    ap.add_argument('--col', default='unfolded_gap')
    ap.add_argument('--max', type=int, default=0, help='use only the first this many values (0 = all)')
    a = ap.parse_args()
    parts = [load(p) for p in a.path.split('+')]
    x = np.concatenate([arr[:, cols[a.col]] for _, cols, arr in parts])
    if a.max: x = x[:a.max]
    mid, left, right = x[1:-1], x[:-2], x[2:]
    peaks = (mid > left) & (mid > right)
    troughs = (mid < left) & (mid < right)
    n = len(mid)
    p = peaks.mean()
    lx = np.log(x)
    r1 = np.corrcoef(lx[:-1], lx[1:])[0, 1]
    print(f"{os.path.basename(a.path)}  column {a.col}  values {len(x):,}")
    print(f"  fraction of turning points T = {(peaks.sum() + troughs.sum()) / n:.4f}  (peaks {p:.4f}, troughs {troughs.mean():.4f})")
    print(f"  B = 1/p - 1 = {1 / p - 1:.4f}   lag-1 correlation of log values = {r1:+.4f}")


if __name__ == '__main__':
    main()
