# Zeta vs CUE: B for size = flat

CUE limit, from the fit B = B_inf + b/N² over N ≥ 12: **B_inf = 2.1935 ± 0.0007**, b = -0.694 ± 0.306 (chi2/dof = 7.7/10)

## Zeta windows

"CUE at N_eff" is the measured CUE curve read off at N = N_eff (linear interpolation between the simulated sizes): what identifying zeta with CUE of size N_eff would give for this statistic. N_eff is far too small here for a leading-order 1/N² formula to apply, so the measured curve is used instead.

| first zero | N0 = ln(t/2π) | Neff (BBLM) | B ± se | CUE at N_eff | deficit B_inf − B | deficit × N0 | deficit × N0² | CUE N with same B |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.938 | 2.287 | 2.1290 ± 0.0022 | 1.2873 | 0.0646 | 0.642 | 6.38 | 4.81 |
| 500,001 | 11.188 | 2.575 | 2.1356 ± 0.0024 | 1.5749 | 0.0579 | 0.648 | 7.25 | 5.04 |
| 10,000,000 | 13.630 | 3.137 | 2.1430 ± 0.0020 | 2.0142 | 0.0506 | 0.689 | 9.40 | 5.41 |
| 30,000,000 | 14.614 | 3.364 | 2.1426 ± 0.0029 | 2.0376 | 0.0510 | 0.745 | 10.88 | 5.39 |
| 100,000,000 | 15.735 | 3.622 | 2.1471 ± 0.0020 | 2.0643 | 0.0464 | 0.730 | 11.49 | 5.62 |
| 300,000,000 | 16.762 | 3.858 | 2.1517 ± 0.0036 | 2.0887 | 0.0418 | 0.701 | 11.76 | 5.85 |
| 1,000,000,000 | 17.896 | 4.119 | 2.1555 ± 0.0036 | 2.1072 | 0.0381 | 0.681 | 12.19 | 6.06 |
| 10,000,000,000 | 20.077 | 4.621 | 2.1531 ± 0.0062 | 2.1229 | 0.0405 | 0.813 | 16.31 | 5.92 |
| 1,000,000,000,000 | 24.475 | 5.633 | 2.1642 ± 0.0016 | 2.1474 | 0.0293 | 0.717 | 17.55 | 6.74 |
| 10,000,000,000,000 | 26.688 | 6.142 | 2.1681 ± 0.0013 | 2.1565 | 0.0255 | 0.679 | 18.13 | 7.09 |
| 100,000,000,000,000 | 28.907 | 6.653 | 2.1724 ± 0.0015 | 2.1632 | 0.0211 | 0.611 | 17.67 | 8.09 |

Zeta deficit fit d = c / N0^α: **α = 0.94 ± 0.05**, c = 0.584 (chi2/dof = 11.62/9).
α ≈ 1 means zeta approaches the random-matrix value like 1/ln(t/2π); CUE itself approaches like 1/N².
- fixed α = 1: c = 0.678, chi2 = 12.8 for 10 dof
- fixed α = 2: c = 8.495, chi2 = 388.3 for 10 dof
