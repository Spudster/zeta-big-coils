# Zeta deficit fit, size = reach, quantity = B_cop

Inputs: `results\phase2_reach.json`, `results\cue.json`. CUE copula limit = intercept of the fit copula B = B∞ + b/N² over N ≥ 12 (se from the scatter): 2.2532 ± 0.0008.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 2.1717 ± 0.0009 | 0.0815 |
| 500,001 | 500,000 | 11.188 | 2.1790 ± 0.0011 | 0.0742 |
| 10,000,000 | 1,000,000 | 13.630 | 2.1893 ± 0.0010 | 0.0639 |
| 30,000,000 | 500,000 | 14.614 | 2.1937 ± 0.0015 | 0.0595 |
| 100,000,000 | 1,000,000 | 15.735 | 2.1972 ± 0.0011 | 0.0560 |
| 300,000,000 | 300,000 | 16.762 | 2.2019 ± 0.0022 | 0.0512 |
| 1,000,000,000 | 300,000 | 17.896 | 2.2054 ± 0.0022 | 0.0477 |
| 10,000,000,000 | 100,000 | 20.077 | 2.2089 ± 0.0041 | 0.0442 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 2.2199 ± 0.0009 | 0.0333 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 2.2243 ± 0.0009 | 0.0288 |

Two windows were scanned as tests. The note's predictions for zero #10¹² were made from fits to the windows below it (section 6), and its predictions for zero #10¹³ from fits to the windows below that (section 10), each before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 2.2532 ± 0.0008 (correlated): **α = 0.83** (1σ range 0.80 to 0.87), c = 0.554, χ² = 3.04 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.246 | 94.13 | 7 | 1.75e-17 |
| 1 | 0.823 | 23.20 | 7 | 0.00157 |
| 1.5 | 2.591 | 270.01 | 7 | 1.51e-54 |
| 2 | 7.885 | 665.43 | 7 | 1.95e-139 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.993 ± 0.039, b = -1.80 ± 0.39, χ² = 2.09 for 6 dof (p = 0.91)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.77 ± 0.59, b = -147.7 ± 5.8, χ² = 13.08 for 6 dof (p = 0.042)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0409 ± 0.0010 | 0.0325 ± 0.0007 | 0.0084 |
| 10^12 | 24.48 | 0.0375 ± 0.0010 | 0.0279 ± 0.0006 | 0.0096 |
| 10^13 | 26.69 | 0.0347 ± 0.0009 | 0.0242 ± 0.0005 | 0.0105 |
| 10^14 | 28.91 | 0.0322 ± 0.0009 | 0.0211 ± 0.0005 | 0.0110 |
| 10^15 | 31.13 | 0.0300 ± 0.0009 | 0.0186 ± 0.0004 | 0.0114 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2423 ± 0.0023 | 0.706 | 4.01 | 6 | 0.67 | -0.0109 ± 0.0025 (-4.4σ) |
| 2 | 2.2146 ± 0.0013 | 4.331 | 13.05 | 6 | 0.042 | -0.0386 ± 0.0015 (-25.5σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 2.2532 ± 0.0008 (correlated): **α = 0.86** (1σ range 0.81 to 0.92), c = 0.602, χ² = 2.50 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.235 | 45.07 | 6 | 4.54e-08 |
| 1 | 0.851 | 8.13 | 6 | 0.229 |
| 1.5 | 2.962 | 116.77 | 6 | 7.76e-23 |
| 2 | 9.988 | 330.57 | 6 | 2.28e-68 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.981 ± 0.054, b = -1.64 ± 0.66, χ² = 2.00 for 5 dof (p = 0.85)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 24.64 ± 0.82, b = -172.4 ± 9.5, χ² = 2.41 for 5 dof (p = 0.79)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0407 ± 0.0012 | 0.0341 ± 0.0008 | 0.0067 |
| 10^12 | 24.48 | 0.0373 ± 0.0012 | 0.0294 ± 0.0007 | 0.0080 |
| 10^13 | 26.69 | 0.0345 ± 0.0011 | 0.0255 ± 0.0007 | 0.0089 |
| 10^14 | 28.91 | 0.0320 ± 0.0011 | 0.0223 ± 0.0006 | 0.0096 |
| 10^15 | 31.13 | 0.0298 ± 0.0011 | 0.0197 ± 0.0005 | 0.0101 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2450 ± 0.0035 | 0.746 | 2.96 | 5 | 0.71 | -0.0082 ± 0.0036 (-2.3σ) |
| 2 | 2.2176 ± 0.0018 | 4.954 | 7.68 | 5 | 0.17 | -0.0356 ± 0.0020 (-18.0σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 2.2532 ± 0.0008 (correlated): **α = 0.83** (1σ range 0.79 to 0.87), c = 0.550, χ² = 2.93 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.246 | 89.08 | 6 | 4.71e-17 |
| 1 | 0.823 | 22.96 | 6 | 0.000811 |
| 1.5 | 2.596 | 264.83 | 6 | 2.78e-54 |
| 2 | 7.910 | 655.11 | 6 | 2.99e-138 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.993 ± 0.039, b = -1.81 ± 0.40, χ² = 2.06 for 5 dof (p = 0.84)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.72 ± 0.59, b = -147.2 ± 5.8, χ² = 11.21 for 5 dof (p = 0.047)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0410 ± 0.0010 | 0.0325 ± 0.0007 | 0.0085 |
| 10^12 | 24.48 | 0.0376 ± 0.0010 | 0.0279 ± 0.0006 | 0.0097 |
| 10^13 | 26.69 | 0.0347 ± 0.0009 | 0.0242 ± 0.0005 | 0.0105 |
| 10^14 | 28.91 | 0.0322 ± 0.0009 | 0.0211 ± 0.0005 | 0.0111 |
| 10^15 | 31.13 | 0.0300 ± 0.0009 | 0.0186 ± 0.0004 | 0.0115 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2420 ± 0.0024 | 0.703 | 3.80 | 5 | 0.58 | -0.0111 ± 0.0025 (-4.4σ) |
| 2 | 2.2142 ± 0.0013 | 4.290 | 11.45 | 5 | 0.043 | -0.0389 ± 0.0015 (-25.4σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 2.2532 ± 0.0008 (correlated): **α = 0.93** (1σ range 0.90 to 0.95), c = 0.698, χ² = 18.86 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.248 | 322.52 | 8 | 6.59e-65 |
| 1 | 0.826 | 25.42 | 8 | 0.00132 |
| 1.5 | 2.530 | 301.36 | 8 | 2.11e-60 |
| 2 | 7.562 | 732.04 | 8 | 9.04e-153 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.934 ± 0.035, b = -1.10 ± 0.34, χ² = 14.97 for 7 dof (p = 0.036)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.95 ± 0.59, b = -151.4 ± 5.7, χ² = 34.62 for 7 dof (p = 1.3e-05)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0397 ± 0.0009 | 0.0326 ± 0.0007 | 0.0071 |
| 10^12 | 24.48 | 0.0363 ± 0.0009 | 0.0280 ± 0.0006 | 0.0083 |
| 10^13 | 26.69 | 0.0334 ± 0.0009 | 0.0243 ± 0.0005 | 0.0092 |
| 10^14 | 28.91 | 0.0310 ± 0.0008 | 0.0212 ± 0.0005 | 0.0098 |
| 10^15 | 31.13 | 0.0289 ± 0.0008 | 0.0187 ± 0.0004 | 0.0102 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2501 ± 0.0014 | 0.797 | 22.07 | 7 | 0.0025 | -0.0031 ± 0.0017 (-1.8σ) |
| 2 | 2.2232 ± 0.0009 | 5.416 | 99.32 | 7 | 1.5e-18 | -0.0299 ± 0.0012 (-25.2σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 2.2532 ± 0.0008 (correlated): **α = 0.99** (1σ range 0.96 to 1.03), c = 0.837, χ² = 11.53 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.233 | 224.08 | 7 | 8.97e-45 |
| 1 | 0.854 | 11.57 | 7 | 0.115 |
| 1.5 | 2.897 | 149.50 | 7 | 5.18e-29 |
| 2 | 9.497 | 427.06 | 7 | 3.73e-88 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.883 ± 0.043, b = -0.36 ± 0.51, χ² = 11.08 for 6 dof (p = 0.086)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 25.37 ± 0.80, b = -182.9 ± 9.0, χ² = 13.91 for 6 dof (p = 0.031)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0389 ± 0.0010 | 0.0346 ± 0.0008 | 0.0043 |
| 10^12 | 24.48 | 0.0355 ± 0.0010 | 0.0299 ± 0.0007 | 0.0056 |
| 10^13 | 26.69 | 0.0326 ± 0.0010 | 0.0260 ± 0.0007 | 0.0066 |
| 10^14 | 28.91 | 0.0301 ± 0.0009 | 0.0228 ± 0.0006 | 0.0073 |
| 10^15 | 31.13 | 0.0280 ± 0.0009 | 0.0201 ± 0.0005 | 0.0079 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2537 ± 0.0018 | 0.861 | 11.50 | 6 | 0.074 | +0.0006 ± 0.0020 (+0.3σ) |
| 2 | 2.2273 ± 0.0010 | 6.563 | 52.29 | 6 | 1.6e-09 | -0.0258 ± 0.0013 (-19.4σ) |

### All windows (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 2.2532 ± 0.0008 (correlated): **α = 0.98** (1σ range 0.95 to 1.00), c = 0.791, χ² = 33.53 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.252 | 572.04 | 9 | 2.09e-117 |
| 1 | 0.833 | 34.34 | 9 | 7.79e-05 |
| 1.5 | 2.505 | 307.73 | 9 | 5.98e-61 |
| 2 | 7.431 | 747.14 | 9 | 5.05e-155 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.894 ± 0.033, b = -0.60 ± 0.32, χ² = 30.71 for 8 dof (p = 0.00016)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.92 ± 0.59, b = -152.0 ± 5.7, χ² = 42.66 for 8 dof (p = 1e-06)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0389 ± 0.0009 | 0.0325 ± 0.0007 | 0.0065 |
| 10^12 | 24.48 | 0.0355 ± 0.0009 | 0.0279 ± 0.0006 | 0.0076 |
| 10^13 | 26.69 | 0.0327 ± 0.0008 | 0.0242 ± 0.0005 | 0.0085 |
| 10^14 | 28.91 | 0.0302 ± 0.0008 | 0.0211 ± 0.0005 | 0.0091 |
| 10^15 | 31.13 | 0.0281 ± 0.0008 | 0.0186 ± 0.0004 | 0.0095 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2534 ± 0.0011 | 0.835 | 34.31 | 8 | 3.6e-05 | +0.0002 ± 0.0014 (+0.2σ) |
| 2 | 2.2274 ± 0.0007 | 5.952 | 160.59 | 8 | 1.2e-30 | -0.0258 ± 0.0011 (-24.2σ) |

### All windows, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 2.2532 ± 0.0008 (correlated): **α = 1.05** (1σ range 1.02 to 1.08), c = 0.971, χ² = 19.39 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.232 | 419.48 | 8 | 1.27e-85 |
| 1 | 0.860 | 21.71 | 8 | 0.00548 |
| 1.5 | 2.864 | 158.46 | 8 | 3.36e-30 |
| 2 | 9.244 | 458.81 | 8 | 4.78e-94 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.828 ± 0.040, b = 0.39 ± 0.45, χ² = 20.95 for 7 dof (p = 0.0038)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 25.55 ± 0.79, b = -186.0 ± 8.9, χ² = 17.33 for 7 dof (p = 0.015)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0380 ± 0.0010 | 0.0347 ± 0.0008 | 0.0033 |
| 10^12 | 24.48 | 0.0345 ± 0.0009 | 0.0300 ± 0.0007 | 0.0045 |
| 10^13 | 26.69 | 0.0316 ± 0.0009 | 0.0261 ± 0.0007 | 0.0055 |
| 10^14 | 28.91 | 0.0291 ± 0.0009 | 0.0229 ± 0.0006 | 0.0062 |
| 10^15 | 31.13 | 0.0270 ± 0.0008 | 0.0202 ± 0.0005 | 0.0068 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2566 ± 0.0013 | 0.899 | 16.97 | 7 | 0.018 | +0.0034 ± 0.0016 (+2.2σ) |
| 2 | 2.2310 ± 0.0008 | 7.184 | 80.30 | 7 | 1.2e-14 | -0.0221 ± 0.0011 (-19.5σ) |

