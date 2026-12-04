# Precise scan: p1e13e.csv

Coils #10,000,000,400,000 to #10,000,000,499,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,057. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.393, range -1.54 to +1.56. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0055 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0118. Smallest reach: 0.00013. Largest unfolded gap: 3.097.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,000,409,252 | 2445999652382.461998 | 0.0198 | 0.00022 |
| 10,000,000,421,001 | 2445999655148.699807 | 0.0118 | 0.00013 |
| 10,000,000,424,820 | 2445999656047.713232 | 0.0285 | 0.00056 |
| 10,000,000,437,590 | 2445999659054.218581 | 0.0211 | 0.00087 |
| 10,000,000,455,664 | 2445999663309.410708 | 0.0168 | 0.00045 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 7.3e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1634 · 3D 2.1618 · reach 2.2465 · gap 1.8354

Run time: 222 s (211 s for the sums over n).
