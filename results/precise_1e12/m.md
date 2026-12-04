# Precise scan: p1e12m.csv

Coils #1,000,001,200,000 to #1,000,001,299,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,051. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.387, range -1.65 to +1.53. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0066 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0065. Smallest reach: 0.00006. Largest unfolded gap: 3.396.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,001,222,692 | 267653709535.619745 | 0.0065 | 0.00006 |
| 1,000,001,251,290 | 267653716877.078387 | 0.0299 | 0.00211 |
| 1,000,001,263,984 | 267653720135.958786 | 0.0187 | 0.00022 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 9.4e-11. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1633 · 3D 2.1611 · reach 2.2422 · gap 1.8453

Run time: 99 s (86 s for the sums over n).
