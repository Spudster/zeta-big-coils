# Precise scan: p1e14r.csv

Coils #100,000,001,700,000 to #100,000,001,799,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,059. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.397, range -1.70 to +1.71. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0036 (standard deviation 0.0013). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0238. Smallest reach: 0.00050. Largest unfolded gap: 3.119.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,001,774,067 | 22514484608090.573373 | 0.0238 | 0.00094 |
| 100,000,001,776,047 | 22514484608520.968410 | 0.0295 | 0.00051 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.3e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1736 · 3D 2.1722 · reach 2.2538 · gap 1.8413

Run time: 608 s (588 s for the sums over n).
