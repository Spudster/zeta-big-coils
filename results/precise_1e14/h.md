# Precise scan: p1e14h.csv

Coils #100,000,000,700,000 to #100,000,000,799,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,058. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.398, range -1.57 to +1.63. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0038 (standard deviation 0.0013). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0132. Smallest reach: 0.00022. Largest unfolded gap: 3.251.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,000,726,449 | 22514484380384.241375 | 0.0176 | 0.00034 |
| 100,000,000,756,089 | 22514484386826.614117 | 0.0299 | 0.00041 |
| 100,000,000,773,555 | 22514484390623.104948 | 0.0132 | 0.00022 |
| 100,000,000,798,186 | 22514484395976.640933 | 0.0272 | 0.00194 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 3.4e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1835 · 3D 2.1819 · reach 2.2644 · gap 1.8455

Run time: 607 s (587 s for the sums over n).
