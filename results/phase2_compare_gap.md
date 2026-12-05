# Zeta vs CUE: B for size = gap

CUE limit, from the fit B = B_inf + b/N² over N ≥ 12: **B_inf = 1.8473 ± 0.0005**, b = 0.033 ± 0.243 (chi2/dof = 4.1/10)

## Zeta windows

"CUE at N_eff" is the measured CUE curve read off at N = N_eff (linear interpolation between the simulated sizes): what identifying zeta with CUE of size N_eff would give for this statistic. N_eff is far too small here for a leading-order 1/N² formula to apply, so the measured curve is used instead.

| first zero | N0 = ln(t/2π) | Neff (BBLM) | B ± se | CUE at N_eff | deficit B_inf − B | deficit × N0 | deficit × N0² | CUE N with same B |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.938 | 2.287 | 1.8190 ± 0.0016 | 1.2873 | 0.0283 | 0.281 | 2.79 | nan |
| 500,001 | 11.188 | 2.575 | 1.8212 ± 0.0018 | 1.5749 | 0.0261 | 0.292 | 3.27 | nan |
| 10,000,000 | 13.630 | 3.137 | 1.8245 ± 0.0015 | 1.9833 | 0.0228 | 0.311 | 4.24 | nan |
| 30,000,000 | 14.614 | 3.364 | 1.8250 ± 0.0020 | 1.9558 | 0.0223 | 0.325 | 4.75 | nan |
| 100,000,000 | 15.735 | 3.622 | 1.8277 ± 0.0016 | 1.9245 | 0.0196 | 0.308 | 4.84 | nan |
| 300,000,000 | 16.762 | 3.858 | 1.8307 ± 0.0026 | 1.8958 | 0.0166 | 0.277 | 4.65 | nan |
| 1,000,000,000 | 17.896 | 4.119 | 1.8351 ± 0.0025 | 1.8754 | 0.0122 | 0.218 | 3.90 | nan |
| 10,000,000,000 | 20.077 | 4.621 | 1.8376 ± 0.0047 | 1.8623 | 0.0097 | 0.194 | 3.90 | nan |
| 1,000,000,000,000 | 24.475 | 5.633 | 1.8380 ± 0.0010 | 1.8498 | 0.0093 | 0.228 | 5.58 | nan |
| 10,000,000,000,000 | 26.688 | 6.142 | 1.8403 ± 0.0011 | 1.8488 | 0.0070 | 0.186 | 4.95 | nan |
| 100,000,000,000,000 | 28.907 | 6.653 | 1.8425 ± 0.0011 | 1.8502 | 0.0048 | 0.138 | 4.00 | nan |

Zeta deficit fit d = c / N0^α: **α = 1.30 ± 0.11**, c = 0.621 (chi2/dof = 16.60/9).
α ≈ 1 means zeta approaches the random-matrix value like 1/ln(t/2π); CUE itself approaches like 1/N².
- fixed α = 1: c = 0.271, chi2 = 36.1 for 10 dof
- fixed α = 2: c = 3.544, chi2 = 58.7 for 10 dof
