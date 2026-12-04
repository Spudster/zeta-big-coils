# Precise scan: p1e12d.csv

Coils #1,000,000,300,000 to #1,000,000,399,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,054. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.387, range -1.51 to +1.48. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0068 (standard deviation 0.0028). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0093. Smallest reach: 0.00012. Largest unfolded gap: 3.113.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,000,340,604 | 267653483087.851851 | 0.0093 | 0.00012 |
| 1,000,000,369,947 | 267653490620.852458 | 0.0186 | 0.00154 |
| 1,000,000,386,851 | 267653494960.344450 | 0.0291 | 0.00089 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 1.1e-10. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1692 · 3D 2.1677 · reach 2.2437 · gap 1.8351

Run time: 120 s (107 s for the sums over n).
