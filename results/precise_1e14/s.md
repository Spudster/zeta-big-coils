# Precise scan: p1e14s.csv

Coils #100,000,001,800,000 to #100,000,001,899,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,059. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.398, range -1.62 to +1.64. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0040 (standard deviation 0.0014). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0234. Smallest reach: 0.00037. Largest unfolded gap: 3.292.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,001,811,306 | 22514484616184.738494 | 0.0234 | 0.00045 |
| 100,000,001,826,806 | 22514484619553.854665 | 0.0289 | 0.00096 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 3.0e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1695 · 3D 2.1674 · reach 2.2519 · gap 1.8393

Run time: 607 s (587 s for the sums over n).
