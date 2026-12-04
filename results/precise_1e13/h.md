# Precise scan: p1e13h.csv

Coils #10,000,000,700,000 to #10,000,000,799,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,055. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.392, range -1.51 to +1.56. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0054 (standard deviation 0.0022). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0251. Smallest reach: 0.00022. Largest unfolded gap: 3.056.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,000,720,561 | 2445999725675.245806 | 0.0295 | 0.00059 |
| 10,000,000,737,693 | 2445999729708.723997 | 0.0254 | 0.00081 |
| 10,000,000,762,655 | 2445999735585.728847 | 0.0251 | 0.00096 |
| 10,000,000,787,136 | 2445999741349.396406 | 0.0274 | 0.00106 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 6.8e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1705 · 3D 2.1690 · reach 2.2523 · gap 1.8409

Run time: 226 s (215 s for the sums over n).
