# Precise scan: p1e12j.csv

Coils #1,000,000,900,000 to #1,000,000,999,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,052. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.387, range -1.57 to +1.54. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0069 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0125. Smallest reach: 0.00016. Largest unfolded gap: 3.381.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,000,925,562 | 267653633257.075541 | 0.0242 | 0.00016 |
| 1,000,000,927,316 | 267653633707.237700 | 0.0200 | 0.00110 |
| 1,000,000,931,065 | 267653634669.738375 | 0.0125 | 0.00030 |
| 1,000,000,942,594 | 267653637629.447899 | 0.0232 | 0.00081 |
| 1,000,000,963,354 | 267653642958.798258 | 0.0192 | 0.00038 |
| 1,000,000,974,006 | 267653645693.494479 | 0.0299 | 0.00130 |
| 1,000,000,979,036 | 267653646984.644910 | 0.0264 | 0.00068 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 1.1e-10. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1706 · 3D 2.1691 · reach 2.2527 · gap 1.8400

Run time: 113 s (100 s for the sums over n).
