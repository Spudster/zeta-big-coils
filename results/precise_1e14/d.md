# Precise scan: p1e14d.csv

Coils #100,000,000,300,000 to #100,000,000,399,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,061. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.397, range -1.60 to +1.69. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0035 (standard deviation 0.0013). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0145. Smallest reach: 0.00018. Largest unfolded gap: 3.326.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,000,324,047 | 22514484292919.579804 | 0.0216 | 0.00152 |
| 100,000,000,345,043 | 22514484297483.264151 | 0.0145 | 0.00018 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 4.0e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1709 · 3D 2.1692 · reach 2.2566 · gap 1.8424

Run time: 609 s (589 s for the sums over n).
