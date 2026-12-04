# Precise scan: p1e13d.csv

Coils #10,000,000,300,000 to #10,000,000,399,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,055. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.393, range -1.53 to +1.60. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0056 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0257. Smallest reach: 0.00049. Largest unfolded gap: 3.560.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,000,317,117 | 2445999630690.624926 | 0.0277 | 0.00064 |
| 10,000,000,318,679 | 2445999631058.298282 | 0.0257 | 0.00210 |
| 10,000,000,382,963 | 2445999646193.176159 | 0.0299 | 0.00049 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 7.0e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1674 · 3D 2.1654 · reach 2.2465 · gap 1.8342

Run time: 226 s (214 s for the sums over n).
