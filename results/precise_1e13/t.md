# Precise scan: p1e13t.csv

Coils #10,000,001,900,000 to #10,000,001,999,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,059. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.393, range -1.53 to +1.62. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0051 (standard deviation 0.0022). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0265. Smallest reach: 0.00070. Largest unfolded gap: 3.234.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,001,976,397 | 2446000021342.735826 | 0.0265 | 0.00401 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.5e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1737 · 3D 2.1721 · reach 2.2565 · gap 1.8364

Run time: 215 s (205 s for the sums over n).
