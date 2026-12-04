# Precise scan: p1e13b.csv

Coils #10,000,000,100,000 to #10,000,000,199,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,054. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.393, range -1.47 to +1.55. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0045 (standard deviation 0.0022). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0250. Smallest reach: 0.00056. Largest unfolded gap: 3.152.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,000,159,675 | 2445999593623.366826 | 0.0286 | 0.00219 |
| 10,000,000,184,666 | 2445999599507.220708 | 0.0284 | 0.00125 |
| 10,000,000,191,012 | 2445999601001.155113 | 0.0250 | 0.00288 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 7.6e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1740 · 3D 2.1723 · reach 2.2504 · gap 1.8489

Run time: 226 s (214 s for the sums over n).
