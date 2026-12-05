# Precise scan: p1e14q.csv

Coils #100,000,001,600,000 to #100,000,001,699,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,062. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.398, range -1.65 to +1.52. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0037 (standard deviation 0.0013). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0315. Smallest reach: 0.00112. Largest unfolded gap: 3.191.

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.2e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1747 · 3D 2.1731 · reach 2.2540 · gap 1.8403

Run time: 609 s (589 s for the sums over n).
