# Precise scan: p1e13i.csv

Coils #10,000,000,800,000 to #10,000,000,899,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,057. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.393, range -1.61 to +1.66. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0060 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0121. Smallest reach: 0.00029. Largest unfolded gap: 3.365.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,000,815,687 | 2445999748071.312752 | 0.0240 | 0.00029 |
| 10,000,000,869,108 | 2445999760648.400730 | 0.0278 | 0.00340 |
| 10,000,000,876,054 | 2445999762283.815229 | 0.0121 | 0.00030 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 7.1e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1613 · 3D 2.1600 · reach 2.2402 · gap 1.8371

Run time: 226 s (215 s for the sums over n).
