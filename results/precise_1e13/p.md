# Precise scan: p1e13p.csv

Coils #10,000,001,500,000 to #10,000,001,599,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,058. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.393, range -1.61 to +1.56. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0056 (standard deviation 0.0022). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0175. Smallest reach: 0.00025. Largest unfolded gap: 3.241.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,001,508,752 | 2445999911242.921825 | 0.0295 | 0.00207 |
| 10,000,001,537,129 | 2445999917924.005560 | 0.0234 | 0.00053 |
| 10,000,001,552,224 | 2445999921477.630552 | 0.0175 | 0.00025 |
| 10,000,001,554,318 | 2445999921970.524168 | 0.0286 | 0.00049 |
| 10,000,001,582,443 | 2445999928592.256139 | 0.0221 | 0.00082 |
| 10,000,001,585,854 | 2445999929395.412498 | 0.0283 | 0.00165 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 3.4e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1703 · 3D 2.1692 · reach 2.2468 · gap 1.8424

Run time: 217 s (207 s for the sums over n).
