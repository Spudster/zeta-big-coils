# Precise scan: p1e12c.csv

Coils #1,000,000,200,000 to #1,000,000,299,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,050. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.387, range -1.46 to +1.62. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0061 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0180. Smallest reach: 0.00027. Largest unfolded gap: 3.221.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,000,211,519 | 267653449949.572487 | 0.0180 | 0.00037 |
| 1,000,000,211,984 | 267653450068.900581 | 0.0267 | 0.00027 |
| 1,000,000,261,421 | 267653462760.296158 | 0.0279 | 0.00071 |
| 1,000,000,262,942 | 267653463150.598180 | 0.0281 | 0.00034 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 1.1e-10. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.
- Against the ZetaCoils file `z1e12c.needs_repair.csv`, row by row (100,000 rows): **98,861 rows** lie between the same two zeros within 0.001 (the scanner's usual accuracy); 168 more lie between the same two zeros with one of them placed less accurately (by up to 8.7e-03); **971 rows are mislabeled** (the scanner's zero with that number is a different zero).
  Mislabeled stretches, by coil number: 1,000,000,211,520 to 1,000,000,211,998 (479 rows); 1,000,000,235,584 to 1,000,000,235,998 (415 rows); 1,000,000,261,422 to 1,000,000,261,498 (77 rows).

On the rows that lie between the same two zeros, scanner minus precise value:

| quantity | rms difference | largest difference | "big" compared | "big" differs |
|---|---|---|---|---|
| zero position | 1.1e-04 | 4.6e-03 | | |
| flat length | 4.3e-03 | 2.4e-01 | 99,021 | 21 (scanner 31,269 big, here 31,268) |
| 3D length | 4.1e-03 | 2.4e-01 | 99,021 | 13 (scanner 31,288 big, here 31,287) |
| reach | 1.0e-03 | 2.4e-02 | 99,021 | 17 (scanner 30,501 big, here 30,502) |

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1682 · 3D 2.1663 · reach 2.2474 · gap 1.8418

Run time: 105 s (92 s for the sums over n).
