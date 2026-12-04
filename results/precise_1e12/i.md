# Precise scan: p1e12i.csv

Coils #1,000,000,800,000 to #1,000,000,899,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,051. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.387, range -1.54 to +1.55. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0066 (standard deviation 0.0028). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0104. Smallest reach: 0.00025. Largest unfolded gap: 3.271.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,000,833,094 | 267653609518.760905 | 0.0275 | 0.00276 |
| 1,000,000,849,098 | 267653613627.417408 | 0.0296 | 0.00071 |
| 1,000,000,885,099 | 267653622869.411836 | 0.0213 | 0.00025 |
| 1,000,000,888,087 | 267653623636.686508 | 0.0287 | 0.00126 |
| 1,000,000,895,329 | 267653625495.628204 | 0.0104 | 0.00032 |
| 1,000,000,895,435 | 267653625523.024948 | 0.0284 | 0.00042 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 1.1e-10. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1664 · 3D 2.1646 · reach 2.2465 · gap 1.8377

Run time: 121 s (108 s for the sums over n).
