# Precise scan: p1e13n.csv

Coils #10,000,001,300,000 to #10,000,001,399,999 (100,000 coils), computed by `analysis/precise_scan.py`. It uses the same Riemann-Siegel formula as the ZetaCoils scanner (623,933 terms plus the C0 term) but keeps the phases exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).

## Zero count

- Zeros found in the scanned stretch: 100,053. The sign of Z alternates between every pair of consecutive zeros.
- Places where |Z| dips without a sign change on the grid: 0. None needed a closer look.
- Dips where Z does not reach zero: 0.
- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean +0.0000, standard deviation 0.393, range -1.63 to +1.64. In blocks of 500 zeros (200 blocks) the mean offset is never larger than 0.0054 (standard deviation 0.0023). A missed or doubled zero would shift every later block by 1.

## Smallest coils

Smallest unfolded gap in the window: 0.0150. Smallest reach: 0.00012. Largest unfolded gap: 3.087.

Coils with an unfolded gap under 0.03:

| from zero # | t | unfolded gap | reach (largest \|Z\| in the coil) |
|---|---|---|---|
| 10,000,001,318,534 | 2445999866458.911556 | 0.0150 | 0.00012 |
| 10,000,001,365,944 | 2445999877620.981558 | 0.0199 | 0.00059 |
| 10,000,001,373,635 | 2445999879431.659604 | 0.0224 | 0.00358 |

## Checks against independent calculations

- Z against mpmath (`siegelz`, 30 digits) at 6 random points: largest difference 4.0e-12. The formula used here stops at the C0 term, which leaves about 1e-9 at this height.

## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)

flat 2.1702 · 3D 2.1689 · reach 2.2444 · gap 1.8473

Run time: 226 s (215 s for the sums over n).
