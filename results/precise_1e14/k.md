# Precise scan: p1e14k.csv

Coils #100,000,001,000,000 to #100,000,001,099,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,065. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.398, range -1.53 to +1.67. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0036 (standard deviation 0.0014). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0151. Smallest reach: 0.00004. Largest unfolded gap: 3.402.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,001,019,277 | 22514484444032.172957 | 0.0257 | 0.00066 |
| 100,000,001,035,323 | 22514484447520.025973 | 0.0241 | 0.00202 |
| 100,000,001,049,166 | 22514484450528.692818 | 0.0288 | 0.00669 |
| 100,000,001,066,892 | 22514484454381.752079 | 0.0236 | 0.00262 |
| 100,000,001,074,627 | 22514484456062.992472 | 0.0151 | 0.00004 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.3e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1733 · 3D 2.1723 · reach 2.2553 · gap 1.8387

Run time: 608 s (588 s for the sums over n).
