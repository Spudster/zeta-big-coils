# Precise scan: p1e14n.csv

Coils #100,000,001,300,000 to #100,000,001,399,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,061. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.398, range -1.45 to +1.51. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0032 (standard deviation 0.0013). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0117. Smallest reach: 0.00008. Largest unfolded gap: 3.141.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,001,308,728 | 22514484506946.294125 | 0.0295 | 0.00131 |
| 100,000,001,309,179 | 22514484507044.229534 | 0.0117 | 0.00008 |
| 100,000,001,323,077 | 22514484510065.008446 | 0.0267 | 0.00126 |
| 100,000,001,331,086 | 22514484511806.014829 | 0.0262 | 0.00287 |
| 100,000,001,346,498 | 22514484515155.769670 | 0.0230 | 0.00063 |
| 100,000,001,375,415 | 22514484521441.030286 | 0.0277 | 0.00158 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.4e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1678 · 3D 2.1658 · reach 2.2452 · gap 1.8469

Run time: 614 s (595 s for the sums over n).
