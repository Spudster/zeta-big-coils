# Precise scan: p1e13a.csv

Coils #10,000,000,000,000 to #10,000,000,099,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,058. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.393, range -1.56 to +1.83. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0051 (standard deviation 0.0022). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0057. Smallest reach: 0.00022. Largest unfolded gap: 3.414.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,000,015,174 | 2445999559602.865931 | 0.0057 | 0.00031 |
| 10,000,000,031,937 | 2445999563549.440853 | 0.0253 | 0.00249 |
| 10,000,000,034,782 | 2445999564219.299273 | 0.0264 | 0.00022 |
| 10,000,000,079,174 | 2445999574670.636492 | 0.0144 | 0.00025 |
| 10,000,000,087,559 | 2445999576644.710733 | 0.0198 | 0.00097 |
| 10,000,000,099,083 | 2445999579357.978335 | 0.0213 | 0.00054 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 8.6e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1619 · 3D 2.1602 · reach 2.2379 · gap 1.8358

Run time: 219 s (209 s for the sums over n).
