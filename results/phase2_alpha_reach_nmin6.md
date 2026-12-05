# Zeta deficit fit, size = reach, quantity = B

Inputs: `results\phase2_reach.json`, `results\cue.json`. CUE limit = intercept of the fit B = B∞ + b/N² over N ≥ 6: 2.2778 ± 0.0006.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 2.2059 ± 0.0024 | 0.0719 |
| 500,001 | 500,000 | 11.188 | 2.2114 ± 0.0026 | 0.0664 |
| 10,000,000 | 1,000,000 | 13.630 | 2.2195 ± 0.0021 | 0.0583 |
| 30,000,000 | 500,000 | 14.614 | 2.2201 ± 0.0031 | 0.0577 |
| 100,000,000 | 1,000,000 | 15.735 | 2.2247 ± 0.0021 | 0.0531 |
| 300,000,000 | 300,000 | 16.762 | 2.2316 ± 0.0040 | 0.0462 |
| 1,000,000,000 | 300,000 | 17.896 | 2.2299 ± 0.0039 | 0.0479 |
| 10,000,000,000 | 100,000 | 20.077 | 2.2269 ± 0.0069 | 0.0508 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 2.2430 ± 0.0016 | 0.0348 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 2.2474 ± 0.0015 | 0.0304 |
| 100,000,000,000,000 | 2,000,000 | 28.907 | 2.2525 ± 0.0016 | 0.0252 |

3 windows were scanned as tests: those from zero #10¹² (section 6), zero #10¹³ (section 10), zero #10¹⁴ (section 11). The section named is the one of the note that recorded the predictions, each time from fits to the windows below the tested one and before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, the windows below #10¹⁴, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.67** (1σ range 0.59 to 0.75), c = 0.335, χ² = 2.57 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.217 | 6.66 | 7 | 0.465 |
| 1 | 0.770 | 18.02 | 7 | 0.0119 |
| 1.5 | 2.632 | 94.98 | 7 | 1.17e-17 |
| 2 | 8.725 | 221.67 | 7 | 2.91e-44 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 1.038 ± 0.070, b = -3.25 ± 0.83, χ² = 2.68 for 6 dof (p = 0.85)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.95 ± 0.99, b = -159.6 ± 10.9, χ² = 8.97 for 6 dof (p = 0.18)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0401 ± 0.0016 | 0.0318 ± 0.0010 | 0.0083 |
| 10^12 | 24.48 | 0.0370 ± 0.0015 | 0.0274 ± 0.0009 | 0.0096 |
| 10^13 | 26.69 | 0.0344 ± 0.0015 | 0.0238 ± 0.0008 | 0.0105 |
| 10^14 | 28.91 | 0.0320 ± 0.0015 | 0.0209 ± 0.0007 | 0.0112 |
| 10^15 | 31.13 | 0.0300 ± 0.0014 | 0.0184 ± 0.0007 | 0.0116 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2579 ± 0.0050 | 0.521 | 2.62 | 6 | 0.85 | -0.0199 ± 0.0051 (-3.9σ) |
| 2 | 2.2379 ± 0.0026 | 3.258 | 3.39 | 6 | 0.76 | -0.0399 ± 0.0027 (-14.8σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.68** (1σ range 0.55 to 0.80), c = 0.340, χ² = 2.56 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.214 | 4.50 | 6 | 0.61 |
| 1 | 0.797 | 9.29 | 6 | 0.158 |
| 1.5 | 2.899 | 45.25 | 6 | 4.16e-08 |
| 2 | 10.335 | 109.46 | 6 | 2.65e-21 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 1.057 ± 0.102, b = -3.51 ± 1.36, χ² = 2.62 for 5 dof (p = 0.76)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 25.03 ± 1.46, b = -188.5 ± 18.5, χ² = 5.17 for 5 dof (p = 0.39)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0404 ± 0.0019 | 0.0334 ± 0.0013 | 0.0070 |
| 10^12 | 24.48 | 0.0373 ± 0.0020 | 0.0289 ± 0.0012 | 0.0084 |
| 10^13 | 26.69 | 0.0347 ± 0.0020 | 0.0252 ± 0.0011 | 0.0094 |
| 10^14 | 28.91 | 0.0324 ± 0.0020 | 0.0222 ± 0.0010 | 0.0102 |
| 10^15 | 31.13 | 0.0303 ± 0.0019 | 0.0196 ± 0.0009 | 0.0107 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2591 ± 0.0072 | 0.539 | 2.57 | 5 | 0.77 | -0.0187 ± 0.0072 (-2.6σ) |
| 2 | 2.2397 ± 0.0036 | 3.650 | 2.89 | 5 | 0.72 | -0.0381 ± 0.0037 (-10.3σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.69** (1σ range 0.60 to 0.77), c = 0.350, χ² = 1.80 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.217 | 6.54 | 6 | 0.365 |
| 1 | 0.768 | 14.90 | 6 | 0.021 |
| 1.5 | 2.627 | 86.20 | 6 | 1.86e-16 |
| 2 | 8.712 | 206.43 | 6 | 8.13e-42 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 1.024 ± 0.072, b = -3.08 ± 0.84, χ² = 1.56 for 5 dof (p = 0.91)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.68 ± 1.00, b = -156.6 ± 11.0, χ² = 5.06 for 5 dof (p = 0.41)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0398 ± 0.0016 | 0.0316 ± 0.0010 | 0.0082 |
| 10^12 | 24.48 | 0.0367 ± 0.0016 | 0.0272 ± 0.0009 | 0.0095 |
| 10^13 | 26.69 | 0.0340 ± 0.0015 | 0.0236 ± 0.0008 | 0.0104 |
| 10^14 | 28.91 | 0.0317 ± 0.0015 | 0.0207 ± 0.0008 | 0.0111 |
| 10^15 | 31.13 | 0.0297 ± 0.0015 | 0.0182 ± 0.0007 | 0.0115 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2590 ± 0.0052 | 0.533 | 2.05 | 5 | 0.84 | -0.0188 ± 0.0052 (-3.6σ) |
| 2 | 2.2382 ± 0.0027 | 3.295 | 3.20 | 5 | 0.67 | -0.0396 ± 0.0028 (-14.3σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.78** (1σ range 0.72 to 0.83), c = 0.436, χ² = 5.46 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.211 | 31.88 | 8 | 9.8e-05 |
| 1 | 0.774 | 21.03 | 8 | 0.00706 |
| 1.5 | 2.655 | 142.65 | 8 | 6.66e-27 |
| 2 | 8.709 | 330.55 | 8 | 1.27e-66 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.995 ± 0.055, b = -2.74 ± 0.66, χ² = 3.68 for 7 dof (p = 0.82)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 24.43 ± 0.92, b = -176.2 ± 10.1, χ² = 24.08 for 7 dof (p = 0.0011)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0391 ± 0.0012 | 0.0333 ± 0.0010 | 0.0058 |
| 10^12 | 24.48 | 0.0361 ± 0.0012 | 0.0288 ± 0.0009 | 0.0073 |
| 10^13 | 26.69 | 0.0334 ± 0.0012 | 0.0250 ± 0.0008 | 0.0084 |
| 10^14 | 28.91 | 0.0311 ± 0.0012 | 0.0219 ± 0.0007 | 0.0092 |
| 10^15 | 31.13 | 0.0291 ± 0.0011 | 0.0194 ± 0.0006 | 0.0098 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2667 ± 0.0029 | 0.627 | 7.20 | 7 | 0.41 | -0.0111 ± 0.0030 (-3.7σ) |
| 2 | 2.2461 ± 0.0017 | 4.380 | 19.81 | 7 | 0.006 | -0.0317 ± 0.0018 (-17.6σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.82** (1σ range 0.75 to 0.89), c = 0.493, χ² = 4.52 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.207 | 25.64 | 7 | 0.000584 |
| 1 | 0.801 | 10.70 | 7 | 0.152 |
| 1.5 | 2.948 | 80.24 | 7 | 1.23e-14 |
| 2 | 10.445 | 199.24 | 7 | 1.66e-39 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.983 ± 0.070, b = -2.55 ± 0.96, χ² = 3.61 for 6 dof (p = 0.73)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 27.20 ± 1.25, b = -215.9 ± 15.8, χ² = 13.55 for 6 dof (p = 0.035)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0390 ± 0.0014 | 0.0353 ± 0.0011 | 0.0037 |
| 10^12 | 24.48 | 0.0359 ± 0.0014 | 0.0307 ± 0.0010 | 0.0052 |
| 10^13 | 26.69 | 0.0332 ± 0.0014 | 0.0268 ± 0.0010 | 0.0064 |
| 10^14 | 28.91 | 0.0309 ± 0.0013 | 0.0236 ± 0.0009 | 0.0073 |
| 10^15 | 31.13 | 0.0289 ± 0.0013 | 0.0209 ± 0.0008 | 0.0080 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2694 ± 0.0035 | 0.678 | 5.30 | 6 | 0.51 | -0.0084 ± 0.0036 (-2.3σ) |
| 2 | 2.2490 ± 0.0020 | 5.268 | 12.37 | 6 | 0.054 | -0.0287 ± 0.0021 (-13.7σ) |

### Windows below zero #10¹⁴ (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.84** (1σ range 0.79 to 0.88), c = 0.510, χ² = 9.04 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.205 | 71.22 | 9 | 8.79e-12 |
| 1 | 0.775 | 21.36 | 9 | 0.0111 |
| 1.5 | 2.663 | 176.22 | 9 | 3.11e-33 |
| 2 | 8.645 | 413.56 | 9 | 1.75e-83 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.948 ± 0.047, b = -2.19 ± 0.57, χ² = 6.35 for 8 dof (p = 0.61)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 25.27 ± 0.87, b = -185.9 ± 9.5, χ² = 33.00 for 8 dof (p = 6.2e-05)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0381 ± 0.0011 | 0.0341 ± 0.0009 | 0.0040 |
| 10^12 | 24.48 | 0.0351 ± 0.0011 | 0.0295 ± 0.0008 | 0.0056 |
| 10^13 | 26.69 | 0.0324 ± 0.0010 | 0.0257 ± 0.0007 | 0.0067 |
| 10^14 | 28.91 | 0.0302 ± 0.0010 | 0.0225 ± 0.0007 | 0.0076 |
| 10^15 | 31.13 | 0.0282 ± 0.0010 | 0.0199 ± 0.0006 | 0.0083 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2706 ± 0.0022 | 0.677 | 11.29 | 8 | 0.19 | -0.0071 ± 0.0022 (-3.2σ) |
| 2 | 2.2503 ± 0.0013 | 4.972 | 33.94 | 8 | 4.2e-05 | -0.0275 ± 0.0014 (-19.5σ) |

### Windows below zero #10¹⁴, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.89** (1σ range 0.83 to 0.94), c = 0.592, χ² = 6.83 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.199 | 58.23 | 8 | 1.03e-09 |
| 1 | 0.802 | 10.71 | 8 | 0.219 |
| 1.5 | 2.974 | 104.38 | 8 | 5.41e-19 |
| 2 | 10.464 | 269.71 | 8 | 1.13e-53 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.923 ± 0.057, b = -1.76 ± 0.79, χ² = 5.73 for 7 dof (p = 0.57)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 28.19 ± 1.14, b = -228.7 ± 14.4, χ² = 17.27 for 7 dof (p = 0.016)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0379 ± 0.0011 | 0.0361 ± 0.0011 | 0.0017 |
| 10^12 | 24.48 | 0.0348 ± 0.0011 | 0.0315 ± 0.0010 | 0.0033 |
| 10^13 | 26.69 | 0.0321 ± 0.0011 | 0.0276 ± 0.0009 | 0.0046 |
| 10^14 | 28.91 | 0.0298 ± 0.0011 | 0.0243 ± 0.0008 | 0.0055 |
| 10^15 | 31.13 | 0.0278 ± 0.0011 | 0.0215 ± 0.0007 | 0.0063 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2732 ± 0.0025 | 0.730 | 7.67 | 7 | 0.36 | -0.0046 ± 0.0026 (-1.7σ) |
| 2 | 2.2529 ± 0.0014 | 5.954 | 19.95 | 7 | 0.0057 | -0.0249 ± 0.0016 (-15.8σ) |

### All windows (11 windows, N0 = 9.94 to 28.91)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.90** (1σ range 0.86 to 0.94), c = 0.589, χ² = 16.63 for 9 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.199 | 122.76 | 10 | 1.39e-21 |
| 1 | 0.774 | 23.06 | 10 | 0.0105 |
| 1.5 | 2.663 | 185.66 | 10 | 1.56e-34 |
| 2 | 8.589 | 445.17 | 10 | 2.24e-89 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.898 ± 0.043, b = -1.60 ± 0.52, χ² = 13.65 for 9 dof (p = 0.14)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 25.48 ± 0.85, b = -188.3 ± 9.3, χ² = 34.28 for 9 dof (p = 8e-05)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0371 ± 0.0010 | 0.0343 ± 0.0009 | 0.0028 |
| 10^12 | 24.48 | 0.0340 ± 0.0010 | 0.0297 ± 0.0008 | 0.0043 |
| 10^13 | 26.69 | 0.0314 ± 0.0010 | 0.0259 ± 0.0007 | 0.0056 |
| 10^14 | 28.91 | 0.0292 ± 0.0009 | 0.0227 ± 0.0006 | 0.0065 |
| 10^15 | 31.13 | 0.0272 ± 0.0009 | 0.0200 ± 0.0006 | 0.0072 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2739 ± 0.0018 | 0.718 | 18.90 | 9 | 0.026 | -0.0039 ± 0.0019 (-2.0σ) |
| 2 | 2.2532 ± 0.0011 | 5.406 | 53.21 | 9 | 2.7e-08 | -0.0246 ± 0.0012 (-19.8σ) |

### All windows, without zeros 1–500k (10 windows, N0 = 11.19 to 28.91)

Free α, CUE limit fixed at 2.2778 ± 0.0006 (correlated): **α = 0.95** (1σ range 0.90 to 1.00), c = 0.702, χ² = 12.61 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.193 | 101.95 | 9 | 6.33e-18 |
| 1 | 0.798 | 13.48 | 9 | 0.142 |
| 1.5 | 2.980 | 110.40 | 9 | 1.22e-19 |
| 2 | 10.438 | 297.08 | 9 | 1.09e-58 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.861 ± 0.051, b = -0.93 ± 0.71, χ² = 11.76 for 8 dof (p = 0.16)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 28.29 ± 1.09, b = -230.0 ± 13.8, χ² = 17.36 for 8 dof (p = 0.027)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0368 ± 0.0010 | 0.0362 ± 0.0010 | 0.0006 |
| 10^12 | 24.48 | 0.0336 ± 0.0010 | 0.0315 ± 0.0009 | 0.0021 |
| 10^13 | 26.69 | 0.0310 ± 0.0010 | 0.0276 ± 0.0008 | 0.0033 |
| 10^14 | 28.91 | 0.0287 ± 0.0010 | 0.0243 ± 0.0008 | 0.0043 |
| 10^15 | 31.13 | 0.0267 ± 0.0010 | 0.0216 ± 0.0007 | 0.0051 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2765 ± 0.0021 | 0.777 | 13.14 | 8 | 0.11 | -0.0013 ± 0.0022 (-0.6σ) |
| 2 | 2.2557 ± 0.0012 | 6.485 | 32.54 | 8 | 7.4e-05 | -0.0221 ± 0.0014 (-16.3σ) |

