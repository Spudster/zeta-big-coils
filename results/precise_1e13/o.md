# Precise scan: p1e13o.csv

Coils #10,000,001,400,000 to #10,000,001,499,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,055. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.392, range -1.52 to +1.68. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0060 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0205. Smallest reach: 0.00019. Largest unfolded gap: 3.070.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,001,424,923 | 2445999891506.643436 | 0.0210 | 0.00086 |
| 10,000,001,431,992 | 2445999893170.877347 | 0.0270 | 0.00049 |
| 10,000,001,434,145 | 2445999893677.694418 | 0.0296 | 0.00161 |
| 10,000,001,454,737 | 2445999898525.944144 | 0.0205 | 0.00019 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 3.7e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1771 · 3D 2.1756 · reach 2.2548 · gap 1.8476

Run time: 222 s (212 s for the sums over n).
