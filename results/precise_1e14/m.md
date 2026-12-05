# Precise scan: p1e14m.csv

Coils #100,000,001,200,000 to #100,000,001,299,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,060. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.398, range -1.51 to +1.56. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0033 (standard deviation 0.0014). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0191. Smallest reach: 0.00019. Largest unfolded gap: 3.152.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,001,224,861 | 22514484488717.140056 | 0.0266 | 0.00387 |
| 100,000,001,273,601 | 22514484499311.219301 | 0.0191 | 0.00019 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.3e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1675 · 3D 2.1667 · reach 2.2457 · gap 1.8410

Run time: 607 s (587 s for the sums over n).
