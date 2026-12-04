# Precise scan: p1e13r.csv

Coils #10,000,001,700,000 to #10,000,001,799,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,058. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.393, range -1.53 to +1.50. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0050 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0241. Smallest reach: 0.00021. Largest unfolded gap: 3.196.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,001,705,894 | 2445999957656.895360 | 0.0241 | 0.00021 |
| 10,000,001,756,871 | 2445999969658.642453 | 0.0272 | 0.00111 |
| 10,000,001,771,307 | 2445999973057.478136 | 0.0256 | 0.00075 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.7e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1676 · 3D 2.1663 · reach 2.2469 · gap 1.8422

Run time: 217 s (207 s for the sums over n).
