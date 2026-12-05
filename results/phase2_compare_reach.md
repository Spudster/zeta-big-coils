# Zeta vs CUE: B for size = reach

CUE limit, from the fit B = B_inf + b/N² over N ≥ 12: **B_inf = 2.2770 ± 0.0007**, b = -1.165 ± 0.308 (chi2/dof = 9.2/10)

## Zeta windows

"CUE at N_eff" is the measured CUE curve read off at N = N_eff (linear interpolation between the simulated sizes): what identifying zeta with CUE of size N_eff would give for this statistic. N_eff is far too small here for a leading-order 1/N² formula to apply, so the measured curve is used instead.

| first zero | N0 = ln(t/2π) | Neff (BBLM) | B ± se | CUE at N_eff | deficit B_inf − B | deficit × N0 | deficit × N0² | CUE N with same B |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.938 | 2.287 | 2.2059 ± 0.0024 | 1.2873 | 0.0711 | 0.707 | 7.02 | 5.45 |
| 500,001 | 11.188 | 2.575 | 2.2114 ± 0.0026 | 1.5749 | 0.0656 | 0.734 | 8.21 | 5.64 |
| 10,000,000 | 13.630 | 3.137 | 2.2195 ± 0.0021 | 2.0200 | 0.0575 | 0.784 | 10.69 | 5.91 |
| 30,000,000 | 14.614 | 3.364 | 2.2201 ± 0.0031 | 2.0530 | 0.0569 | 0.832 | 12.15 | 5.93 |
| 100,000,000 | 15.735 | 3.622 | 2.2247 ± 0.0021 | 2.0906 | 0.0523 | 0.823 | 12.94 | 6.16 |
| 300,000,000 | 16.762 | 3.858 | 2.2316 ± 0.0040 | 2.1250 | 0.0454 | 0.760 | 12.74 | 6.56 |
| 1,000,000,000 | 17.896 | 4.119 | 2.2299 ± 0.0039 | 2.1513 | 0.0471 | 0.842 | 15.07 | 6.46 |
| 10,000,000,000 | 20.077 | 4.621 | 2.2269 ± 0.0069 | 2.1748 | 0.0500 | 1.004 | 20.17 | 6.29 |
| 1,000,000,000,000 | 24.475 | 5.633 | 2.2430 ± 0.0016 | 2.2112 | 0.0340 | 0.832 | 20.37 | 7.58 |
| 10,000,000,000,000 | 26.688 | 6.142 | 2.2474 ± 0.0015 | 2.2245 | 0.0296 | 0.790 | 21.08 | 8.22 |
| 100,000,000,000,000 | 28.907 | 6.653 | 2.2525 ± 0.0016 | 2.2331 | 0.0244 | 0.706 | 20.41 | 8.96 |

Zeta deficit fit d = c / N0^α: **α = 0.90 ± 0.05**, c = 0.585 (chi2/dof = 15.30/9).
α ≈ 1 means zeta approaches the random-matrix value like 1/ln(t/2π); CUE itself approaches like 1/N².
- fixed α = 1: c = 0.768, chi2 = 19.9 for 10 dof
- fixed α = 2: c = 9.537, chi2 = 480.3 for 10 dof
