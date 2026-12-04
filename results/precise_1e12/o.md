# Precise scan: p1e12o.csv

Coils #1,000,001,400,000 to #1,000,001,499,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,049. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.387, range -1.47 to +1.57. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0070 (standard deviation 0.0026). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0213. Smallest reach: 0.00114. Largest unfolded gap: 3.119.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,001,476,698 | 267653774743.328543 | 0.0289 | 0.00147 |
| 1,000,001,476,880 | 267653774789.898336 | 0.0213 | 0.00230 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 7.9e-11. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1727 · 3D 2.1704 · reach 2.2506 · gap 1.8402

Run time: 105 s (92 s for the sums over n).
