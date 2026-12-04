# Precise scan: p1e12a.csv

Coils #1,000,000,000,000 to #1,000,000,099,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (206,393 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,053. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.387, range -1.56 to +1.58. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0065 (standard deviation 0.0027). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0110. Smallest reach: 0.00007. Largest unfolded gap: 3.189.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 1,000,000,008,625 | 267653397863.134465 | 0.0216 | 0.00224 |
| 1,000,000,063,819 | 267653412032.413673 | 0.0110 | 0.00007 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 12 random points: largest difference 1.1e-10. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.
- Against the 30-digit reference of the accuracy test (`accuracy_1e12.json`): 49 zeros agree within 9.8e-11; flat length of 48 coils within 6.9e-10 (relative 6.7e-09); reach within 1.2e-10 (relative 6.4e-09).
- Against the ZetaCoils file `z1e12a.needs_repair.csv`, row by row (100,000 rows): **97,832 rows** lie between the same two zeros within 0.001 (the scanner's usual accuracy); 166 more lie between the same two zeros with one of them placed less accurately (by up to 5.2e-03); **2,002 rows are mislabeled** (the scanner's zero with that number is a different zero).
  Mislabeled stretches, by coil number: 1,000,000,061,998 to 1,000,000,063,999 (2,002 rows).

On the rows that lie between the same two zeros, scanner minus precise value:

| quantity | rms difference | largest difference | "big" compared | "big" differs |
|---|---|---|---|---|
| zero position | 1.0e-04 | 5.2e-03 | | |
| flat length | 4.2e-03 | 2.3e-01 | 97,994 | 19 (scanner 30,991 big, here 30,996) |
| 3D length | 4.0e-03 | 2.3e-01 | 97,994 | 12 (scanner 31,013 big, here 31,015) |
| reach | 9.9e-04 | 2.6e-02 | 97,994 | 14 (scanner 30,251 big, here 30,253) |

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1617 · 3D 2.1598 · reach 2.2392 · gap 1.8300

Run time: 219 s (196 s for the sums over n).
