# Precise scan: p1e12t.csv

Coils #1,000,001,900,000 to #1,000,001,999,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,054. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.387, range -1.42 to +1.60. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0070 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0221. Smallest reach: 0.00046. Largest unfolded gap: 3.125.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,001,934,176 | 267653892185.988229 | 0.0255 | 0.00134 |
| 1,000,001,957,575 | 267653898192.824121 | 0.0223 | 0.00046 |
| 1,000,001,990,141 | 267653906553.088360 | 0.0221 | 0.00067 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 1.4e-11. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1672 · 3D 2.1653 · reach 2.2439 · gap 1.8405

Run time: 85 s (76 s for the sums over n).
