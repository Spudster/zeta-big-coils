# Precise scan: p1e12l.csv

Coils #1,000,001,100,000 to #1,000,001,199,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,053. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.387, range -1.44 to +1.53. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0062 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0232. Smallest reach: 0.00103. Largest unfolded gap: 3.289.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,001,140,972 | 267653688556.425309 | 0.0238 | 0.00124 |
| 1,000,001,167,112 | 267653695267.228058 | 0.0232 | 0.00103 |
| 1,000,001,190,830 | 267653701355.781919 | 0.0280 | 0.00397 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 1.0e-10. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1519 · 3D 2.1503 · reach 2.2336 · gap 1.8347

Run time: 114 s (101 s for the sums over n).
