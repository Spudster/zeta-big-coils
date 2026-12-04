# Precise scan: p1e13g.csv

Coils #10,000,000,600,000 to #10,000,000,699,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,057. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.393, range -1.53 to +1.47. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0054 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0200. Smallest reach: 0.00024. Largest unfolded gap: 3.448.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,000,616,346 | 2445999701139.459638 | 0.0277 | 0.00103 |
| 10,000,000,626,918 | 2445999703628.568085 | 0.0200 | 0.00052 |
| 10,000,000,634,021 | 2445999705300.938214 | 0.0288 | 0.00049 |
| 10,000,000,656,006 | 2445999710476.913811 | 0.0289 | 0.00085 |
| 10,000,000,666,909 | 2445999713043.972538 | 0.0265 | 0.00105 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 6.0e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1660 · 3D 2.1646 · reach 2.2434 · gap 1.8399

Run time: 225 s (214 s for the sums over n).
