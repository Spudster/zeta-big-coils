# Precise scan: p1e14j.csv

Coils #100,000,000,900,000 to #100,000,000,999,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,058. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.397, range -1.57 to +1.63. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0046 (standard deviation 0.0014). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0157. Smallest reach: 0.00031. Largest unfolded gap: 3.437.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,000,948,582 | 22514484428666.288436 | 0.0157 | 0.00069 |
| 100,000,000,962,240 | 22514484431634.964801 | 0.0281 | 0.00055 |
| 100,000,000,994,207 | 22514484438583.168640 | 0.0241 | 0.00224 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.3e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1767 · 3D 2.1756 · reach 2.2606 · gap 1.8456

Run time: 607 s (587 s for the sums over n).
