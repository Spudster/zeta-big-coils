# Precise scan: p1e14g.csv

Coils #100,000,000,600,000 to #100,000,000,699,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (1,892,958 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,061. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.398, range -1.63 to +1.53. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0032 (standard deviation 0.0013). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0094. Smallest reach: 0.00005. Largest unfolded gap: 3.205.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 100,000,000,616,973 | 22514484356588.933410 | 0.0214 | 0.00041 |
| 100,000,000,618,339 | 22514484356885.948896 | 0.0094 | 0.00005 |
| 100,000,000,623,346 | 22514484357974.163088 | 0.0123 | 0.00015 |
| 100,000,000,637,396 | 22514484361028.046258 | 0.0240 | 0.00039 |
| 100,000,000,654,267 | 22514484364694.892068 | 0.0221 | 0.00339 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 2.6e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1709 · 3D 2.1687 · reach 2.2512 · gap 1.8403

Run time: 608 s (588 s for the sums over n).
