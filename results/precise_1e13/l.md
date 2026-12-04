# Precise scan: p1e13l.csv

Coils #10,000,001,100,000 to #10,000,001,199,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,056. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 1. Each one is a close pair of zeros (listed below).
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.392, range -1.54 to +1.57. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0058 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

| close pair near t | distance between the two zeros | largest \|Z\| between them |
|---|---|---|
| 2445999833643.490553 | 1.50e-03 | 2.78e-05 |

## Smallest coils

Smallest unfolded gap in the window: 0.0064. Smallest reach: 0.00004. Largest unfolded gap: 3.181.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,001,145,113 | 2445999825629.503657 | 0.0150 | 0.00017 |
| 10,000,001,179,152 | 2445999833643.490553 | 0.0064 | 0.00004 |
| 10,000,001,180,606 | 2445999833985.858048 | 0.0299 | 0.00107 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 4.7e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1696 · 3D 2.1681 · reach 2.2460 · gap 1.8439

Run time: 225 s (214 s for the sums over n).
