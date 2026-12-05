# Precise scan: p1e14e.csv

Coils #100,000,000,400,000 to #100,000,000,499,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,059. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.398, range -1.56 to +1.66. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0030 (standard deviation 0.0012). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0102. Smallest reach: 0.00010. Largest unfolded gap: 3.252.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,000,402,231 | 22514484309913.372476 | 0.0249 | 0.00090 |
| 100,000,000,408,364 | 22514484311246.302303 | 0.0203 | 0.00041 |
| 100,000,000,414,435 | 22514484312566.153319 | 0.0127 | 0.00021 |
| 100,000,000,434,919 | 22514484317018.417314 | 0.0147 | 0.00010 |
| 100,000,000,449,748 | 22514484320241.545790 | 0.0102 | 0.00076 |
| 100,000,000,493,117 | 22514484329667.936502 | 0.0272 | 0.00170 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.5e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1755 · 3D 2.1738 · reach 2.2514 · gap 1.8412

Run time: 609 s (589 s for the sums over n).
