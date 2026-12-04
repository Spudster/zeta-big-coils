# Precise scan: p1e12h.csv

Coils #1,000,000,700,000 to #1,000,000,799,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,053. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.387, range -1.56 to +1.50. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0062 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0174. Smallest reach: 0.00018. Largest unfolded gap: 3.443.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,000,759,308 | 267653590576.470705 | 0.0267 | 0.00277 |
| 1,000,000,776,670 | 267653595033.742505 | 0.0174 | 0.00018 |
| 1,000,000,786,998 | 267653597685.190942 | 0.0218 | 0.00214 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 1.1e-10. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1695 · 3D 2.1678 · reach 2.2503 · gap 1.8402

Run time: 107 s (94 s for the sums over n).
