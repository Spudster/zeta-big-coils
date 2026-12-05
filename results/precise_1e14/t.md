# Precise scan: p1e14t.csv

Coils #100,000,001,900,000 to #100,000,001,999,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,061. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 1. Each one is a close pair of zeros (listed below).
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.398, range -1.70 to +1.74. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0041 (standard deviation 0.0014). A missed or doubled zero would shift every later block by 1.

| close pair near t | distance between the two zeros | largest \|Z\| between them |
|---|---|---|
| 22514484638396.544957 | 9.52e-04 | 5.29e-06 |

## Smallest coils

Smallest unfolded gap in the window: 0.0044. Smallest reach: 0.00001. Largest unfolded gap: 3.110.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,001,913,496 | 22514484638396.544957 | 0.0044 | 0.00001 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.2e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1627 · 3D 2.1614 · reach 2.2420 · gap 1.8432

Run time: 607 s (588 s for the sums over n).
