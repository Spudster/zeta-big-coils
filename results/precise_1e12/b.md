# Precise scan: p1e12b.csv

Coils #1,000,000,100,000 to #1,000,000,199,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,052. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean -0.0000, standard deviation 0.387, range -1.52 to +1.47. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0070 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0126. Smallest reach: 0.00047. Largest unfolded gap: 3.247.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,000,145,591 | 267653433024.710615 | 0.0287 | 0.00223 |
| 1,000,000,149,511 | 267653434031.013898 | 0.0126 | 0.00061 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 1.1e-10. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.
- Against the ZetaCoils file `z1e12b.needs_repair.csv`, row by row (100,000 rows): **99,019 rows** lie between the same two zeros within 0.001 (the scanner's usual accuracy); 157 more lie between the same two zeros with one of them placed less accurately (by up to 8.3e-03); **824 rows are mislabeled** (the scanner's zero with that number is a different zero).
  Mislabeled stretches, by coil number: 1,000,000,119,999 to 1,000,000,120,498 (500 rows); 1,000,000,131,767 to 1,000,000,131,998 (232 rows); 1,000,000,196,907 to 1,000,000,196,998 (92 rows).

On the rows that lie between the same two zeros, scanner minus precise value:

| quantity | rms difference | largest difference | "big" compared | "big" differs |
|---|---|---|---|---|
| zero position | 1.0e-04 | 4.2e-03 | | |
| flat length | 4.2e-03 | 1.8e-01 | 99,168 | 12 (scanner 31,432 big, here 31,432) |
| 3D length | 4.0e-03 | 1.8e-01 | 99,168 | 14 (scanner 31,441 big, here 31,443) |
| reach | 9.9e-04 | 2.0e-02 | 99,168 | 10 (scanner 30,691 big, here 30,689) |

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1548 · 3D 2.1538 · reach 2.2316 · gap 1.8327

Run time: 117 s (100 s for the sums over n).
