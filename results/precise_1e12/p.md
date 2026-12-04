# Precise scan: p1e12p.csv

Coils #1,000,001,500,000 to #1,000,001,599,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,053. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.387, range -1.55 to +1.57. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0059 (standard deviation 0.0026). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0134. Smallest reach: 0.00012. Largest unfolded gap: 3.378.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,001,504,582 | 267653781901.630676 | 0.0254 | 0.00138 |
| 1,000,001,520,048 | 267653785872.008471 | 0.0134 | 0.00012 |
| 1,000,001,582,348 | 267653801865.437159 | 0.0231 | 0.00131 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 7.0e-11. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1688 · 3D 2.1662 · reach 2.2450 · gap 1.8376

Run time: 98 s (87 s for the sums over n).
