# Zeta vs CUE: B for size = flat

CUE limit (mean of N >= 12): **B_inf = 2.1917 ± 0.0010**

CUE approach, fit B = a + b/N^2 on N = 4..10: a = 2.1959, b = -1.489 ± 0.082 (chi2/dof = 0.6/4)

## Zeta windows

| first zero | N0 = ln(t/2π) | Neff (BBLM) | B ± se | deficit B_inf − B | deficit × N0 | deficit × N0² | CUE N with same B |
|---|---|---|---|---|---|---|---|
| 1 | 9.938 | 2.287 | 2.1290 ± 0.0022 | 0.0627 | 0.623 | 6.19 | 4.81 |
| 500,001 | 11.188 | 2.575 | 2.1356 ± 0.0023 | 0.0560 | 0.627 | 7.01 | 5.04 |
| 10,000,000 | 13.595 | 3.129 | 2.1384 ± 0.0041 | 0.0533 | 0.724 | 9.84 | 5.18 |
| 100,000,000 | 15.731 | 3.621 | 2.1515 ± 0.0064 | 0.0401 | 0.631 | 9.93 | 5.84 |

Zeta deficit fit d = c / N0^α: **α = 0.71 ± 0.23**, c = 0.315 (chi2/dof = 1.46/2).
α ≈ 1 means zeta approaches the random-matrix value like 1/ln(t/2π); CUE itself approaches like 1/N².
- fixed α = 1: c = 0.634, chi2 = 2.8 for 3 dof
- fixed α = 2: c = 6.731, chi2 = 25.9 for 3 dof
