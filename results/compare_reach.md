# Zeta vs CUE: B for size = reach

CUE limit (mean of N >= 12): **B_inf = 2.2734 ± 0.0010**

CUE approach, fit B = a + b/N^2 on N = 4..10: a = 2.2815, b = -2.179 ± 0.077 (chi2/dof = 0.8/4)

## Zeta windows

| first zero | N0 = ln(t/2π) | Neff (BBLM) | B ± se | deficit B_inf − B | deficit × N0 | deficit × N0² | CUE N with same B |
|---|---|---|---|---|---|---|---|
| 1 | 9.938 | 2.287 | 2.2059 ± 0.0024 | 0.0676 | 0.672 | 6.68 | 5.45 |
| 500,001 | 11.188 | 2.575 | 2.2114 ± 0.0024 | 0.0621 | 0.695 | 7.77 | 5.64 |
| 10,000,000 | 13.595 | 3.129 | 2.2182 ± 0.0047 | 0.0552 | 0.751 | 10.20 | 5.87 |
| 100,000,000 | 15.731 | 3.621 | 2.2290 ± 0.0074 | 0.0445 | 0.699 | 11.00 | 6.41 |

Zeta deficit fit d = c / N0^α: **α = 0.75 ± 0.24**, c = 0.376 (chi2/dof = 0.33/2).
α ≈ 1 means zeta approaches the random-matrix value like 1/ln(t/2π); CUE itself approaches like 1/N².
- fixed α = 1: c = 0.688, chi2 = 1.4 for 3 dof
- fixed α = 2: c = 7.288, chi2 = 22.6 for 3 dof
