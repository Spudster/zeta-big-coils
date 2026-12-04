# Precise scan: check_1e10.csv

Coils #10,000,000,000 to #10,000,099,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (22,895 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,044. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.374, range -1.39 to +1.54. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0069 (standard deviation 0.0028). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0114. Smallest reach: 0.00036. Largest unfolded gap: 3.314.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,001,710 | 3293532167.701177 | 0.0114 | 0.00036 |
| 10,000,004,429 | 3293533018.490713 | 0.0295 | 0.00229 |
| 10,000,006,942 | 3293533804.982394 | 0.0181 | 0.00093 |
| 10,000,030,117 | 3293541057.566486 | 0.0281 | 0.00090 |
| 10,000,039,039 | 3293543849.368449 | 0.0200 | 0.00067 |
| 10,000,041,288 | 3293544553.469961 | 0.0284 | 0.00098 |
| 10,000,054,120 | 3293548569.043058 | 0.0171 | 0.00039 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 4.0e-09. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.
- Against the ZetaCoils file `z1e10.csv`, row by row (100,000 rows): **100,000 rows** lie between the same two zeros within 0.001 (the scanner's usual accuracy); 0 more lie between the same two zeros with one of them placed less accurately; **0 rows are mislabeled** (the scanner's zero with that number is a different zero).

On the rows that lie between the same two zeros, scanner minus precise value:

| quantity | rms difference | largest difference | "big" compared | "big" differs |
|---|---|---|---|---|
| zero position | 1.2e-06 | 5.2e-05 | | |
| flat length | 2.0e-05 | 5.6e-04 | 99,998 | 0 (scanner 31,713 big, here 31,713) |
| 3D length | 2.0e-05 | 2.7e-04 | 99,998 | 0 (scanner 31,737 big, here 31,737) |
| reach | 9.7e-06 | 1.2e-04 | 99,998 | 0 (scanner 30,987 big, here 30,987) |

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1531 · 3D 2.1507 · reach 2.2269 · gap 1.8376

Run time: 99 s (84 s for the sums over n).
