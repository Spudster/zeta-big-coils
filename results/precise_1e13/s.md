# Precise scan: p1e13s.csv

Coils #10,000,001,800,000 to #10,000,001,899,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,055. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.393, range -1.49 to +1.51. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0053 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0169. Smallest reach: 0.00020. Largest unfolded gap: 3.390.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,001,832,210 | 2445999987396.157987 | 0.0298 | 0.00024 |
| 10,000,001,856,888 | 2445999993206.225121 | 0.0184 | 0.00020 |
| 10,000,001,865,418 | 2445999995214.371329 | 0.0169 | 0.00066 |
| 10,000,001,869,019 | 2445999996062.106883 | 0.0296 | 0.00075 |
| 10,000,001,877,339 | 2445999998021.081206 | 0.0294 | 0.00107 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.5e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1653 · 3D 2.1638 · reach 2.2481 · gap 1.8388

Run time: 216 s (205 s for the sums over n).
