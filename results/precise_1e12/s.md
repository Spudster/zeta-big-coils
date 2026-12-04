# Precise scan: p1e12s.csv

Coils #1,000,001,800,000 to #1,000,001,899,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,052. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.387, range -1.52 to +1.50. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0066 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0178. Smallest reach: 0.00023. Largest unfolded gap: 3.460.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,001,808,678 | 267653859968.400154 | 0.0178 | 0.00028 |
| 1,000,001,836,966 | 267653867230.252822 | 0.0300 | 0.00075 |
| 1,000,001,870,843 | 267653875927.320813 | 0.0261 | 0.00045 |
| 1,000,001,873,212 | 267653876535.453802 | 0.0180 | 0.00045 |
| 1,000,001,891,428 | 267653881211.760205 | 0.0224 | 0.00069 |
| 1,000,001,893,147 | 267653881652.975239 | 0.0276 | 0.00116 |
| 1,000,001,895,582 | 267653882278.115164 | 0.0197 | 0.00114 |
| 1,000,001,897,511 | 267653882773.384175 | 0.0180 | 0.00023 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 3.1e-11. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1575 · 3D 2.1560 · reach 2.2338 · gap 1.8332

Run time: 91 s (81 s for the sums over n).
