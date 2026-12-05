# Precise scan: p1e14f.csv

Coils #100,000,000,500,000 to #100,000,000,599,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,061. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.398, range -1.66 to +1.65. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0044 (standard deviation 0.0013). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0110. Smallest reach: 0.00022. Largest unfolded gap: 3.472.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,000,507,890 | 22514484332879.031519 | 0.0258 | 0.00264 |
| 100,000,000,520,366 | 22514484335590.849406 | 0.0110 | 0.00023 |
| 100,000,000,521,489 | 22514484335834.862360 | 0.0113 | 0.00022 |
| 100,000,000,537,379 | 22514484339288.649860 | 0.0273 | 0.00031 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.5e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1668 · 3D 2.1658 · reach 2.2415 · gap 1.8414

Run time: 608 s (588 s for the sums over n).
