# Precise scan: p1e12q.csv

Coils #1,000,001,600,000 to #1,000,001,699,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,051. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.387, range -1.66 to +1.57. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0069 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0241. Smallest reach: 0.00024. Largest unfolded gap: 3.124.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,001,626,405 | 267653813175.681293 | 0.0241 | 0.00024 |
| 1,000,001,687,576 | 267653828879.466436 | 0.0242 | 0.00342 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 5.8e-11. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1617 · 3D 2.1600 · reach 2.2395 · gap 1.8356

Run time: 88 s (79 s for the sums over n).
