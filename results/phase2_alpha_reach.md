# Zeta deficit fit, size = reach, quantity = B

Inputs: `results\phase2_reach.json`, `results\cue.json`. CUE limit = intercept of the fit B = B∞ + b/N² over N ≥ 12: 2.2770 ± 0.0007.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 2.2059 ± 0.0024 | 0.0711 |
| 500,001 | 500,000 | 11.188 | 2.2114 ± 0.0026 | 0.0656 |
| 10,000,000 | 1,000,000 | 13.630 | 2.2195 ± 0.0021 | 0.0575 |
| 30,000,000 | 500,000 | 14.614 | 2.2201 ± 0.0031 | 0.0569 |
| 100,000,000 | 1,000,000 | 15.735 | 2.2247 ± 0.0021 | 0.0523 |
| 300,000,000 | 300,000 | 16.762 | 2.2316 ± 0.0040 | 0.0454 |
| 1,000,000,000 | 300,000 | 17.896 | 2.2299 ± 0.0039 | 0.0471 |
| 10,000,000,000 | 100,000 | 20.077 | 2.2269 ± 0.0069 | 0.0500 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 2.2430 ± 0.0016 | 0.0340 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 2.2474 ± 0.0015 | 0.0296 |
| 100,000,000,000,000 | 2,000,000 | 28.907 | 2.2525 ± 0.0016 | 0.0244 |

3 windows were scanned as tests: those from zero #10¹² (section 6), zero #10¹³ (section 10), zero #10¹⁴ (section 11). The section named is the one of the note that recorded the predictions, each time from fits to the windows below the tested one and before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, the windows below #10¹⁴, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.68** (1σ range 0.59 to 0.76), c = 0.338, χ² = 2.57 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.215 | 6.99 | 7 | 0.43 |
| 1 | 0.759 | 16.73 | 7 | 0.0192 |
| 1.5 | 2.587 | 89.80 | 7 | 1.36e-16 |
| 2 | 8.540 | 209.98 | 7 | 8.8e-42 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 1.017 ± 0.071, b = -3.11 ± 0.83, χ² = 2.66 for 6 dof (p = 0.85)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.54 ± 1.00, b = -156.3 ± 11.0, χ² = 8.61 for 6 dof (p = 0.2)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0394 ± 0.0016 | 0.0313 ± 0.0011 | 0.0081 |
| 10^12 | 24.48 | 0.0364 ± 0.0016 | 0.0270 ± 0.0009 | 0.0094 |
| 10^13 | 26.69 | 0.0337 ± 0.0015 | 0.0234 ± 0.0008 | 0.0103 |
| 10^14 | 28.91 | 0.0315 ± 0.0015 | 0.0205 ± 0.0008 | 0.0110 |
| 10^15 | 31.13 | 0.0295 ± 0.0014 | 0.0181 ± 0.0007 | 0.0114 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2579 ± 0.0050 | 0.521 | 2.62 | 6 | 0.85 | -0.0190 ± 0.0051 (-3.8σ) |
| 2 | 2.2379 ± 0.0026 | 3.258 | 3.39 | 6 | 0.76 | -0.0390 ± 0.0027 (-14.4σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.68** (1σ range 0.56 to 0.81), c = 0.343, χ² = 2.56 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.211 | 4.65 | 6 | 0.589 |
| 1 | 0.785 | 8.71 | 6 | 0.191 |
| 1.5 | 2.852 | 42.92 | 6 | 1.21e-07 |
| 2 | 10.144 | 104.20 | 6 | 3.32e-20 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 1.034 ± 0.103, b = -3.36 ± 1.36, χ² = 2.61 for 5 dof (p = 0.76)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 24.57 ± 1.47, b = -184.5 ± 18.5, χ² = 5.02 for 5 dof (p = 0.41)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0397 ± 0.0020 | 0.0328 ± 0.0013 | 0.0068 |
| 10^12 | 24.48 | 0.0367 ± 0.0020 | 0.0284 ± 0.0012 | 0.0082 |
| 10^13 | 26.69 | 0.0340 ± 0.0020 | 0.0248 ± 0.0011 | 0.0092 |
| 10^14 | 28.91 | 0.0318 ± 0.0020 | 0.0218 ± 0.0010 | 0.0100 |
| 10^15 | 31.13 | 0.0298 ± 0.0019 | 0.0192 ± 0.0009 | 0.0105 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2591 ± 0.0072 | 0.539 | 2.57 | 5 | 0.77 | -0.0179 ± 0.0072 (-2.5σ) |
| 2 | 2.2397 ± 0.0036 | 3.650 | 2.89 | 5 | 0.72 | -0.0373 ± 0.0037 (-10.1σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.70** (1σ range 0.61 to 0.78), c = 0.353, χ² = 1.81 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.214 | 6.88 | 6 | 0.332 |
| 1 | 0.757 | 13.77 | 6 | 0.0323 |
| 1.5 | 2.582 | 81.47 | 6 | 1.78e-15 |
| 2 | 8.532 | 195.63 | 6 | 1.61e-39 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 1.003 ± 0.072, b = -2.95 ± 0.84, χ² = 1.57 for 5 dof (p = 0.91)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.28 ± 1.01, b = -153.4 ± 11.1, χ² = 4.83 for 5 dof (p = 0.44)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0391 ± 0.0016 | 0.0310 ± 0.0011 | 0.0080 |
| 10^12 | 24.48 | 0.0360 ± 0.0016 | 0.0267 ± 0.0010 | 0.0093 |
| 10^13 | 26.69 | 0.0334 ± 0.0016 | 0.0232 ± 0.0009 | 0.0102 |
| 10^14 | 28.91 | 0.0312 ± 0.0015 | 0.0203 ± 0.0008 | 0.0108 |
| 10^15 | 31.13 | 0.0292 ± 0.0015 | 0.0179 ± 0.0007 | 0.0113 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2590 ± 0.0052 | 0.533 | 2.05 | 5 | 0.84 | -0.0180 ± 0.0053 (-3.4σ) |
| 2 | 2.2382 ± 0.0027 | 3.295 | 3.20 | 5 | 0.67 | -0.0388 ± 0.0028 (-13.9σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.79** (1σ range 0.73 to 0.84), c = 0.443, χ² = 5.54 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.209 | 33.33 | 8 | 5.36e-05 |
| 1 | 0.762 | 18.96 | 8 | 0.0151 |
| 1.5 | 2.598 | 131.72 | 8 | 1.24e-24 |
| 2 | 8.469 | 305.84 | 8 | 2.35e-61 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.971 ± 0.056, b = -2.57 ± 0.66, χ² = 3.82 for 7 dof (p = 0.8)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 23.89 ± 0.93, b = -171.6 ± 10.2, χ² = 22.13 for 7 dof (p = 0.0024)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0384 ± 0.0013 | 0.0326 ± 0.0010 | 0.0058 |
| 10^12 | 24.48 | 0.0354 ± 0.0013 | 0.0282 ± 0.0009 | 0.0072 |
| 10^13 | 26.69 | 0.0328 ± 0.0012 | 0.0245 ± 0.0008 | 0.0082 |
| 10^14 | 28.91 | 0.0305 ± 0.0012 | 0.0215 ± 0.0007 | 0.0090 |
| 10^15 | 31.13 | 0.0285 ± 0.0012 | 0.0190 ± 0.0006 | 0.0096 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2667 ± 0.0029 | 0.627 | 7.20 | 7 | 0.41 | -0.0103 ± 0.0030 (-3.4σ) |
| 2 | 2.2461 ± 0.0017 | 4.380 | 19.81 | 7 | 0.006 | -0.0309 ± 0.0018 (-16.9σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.83** (1σ range 0.76 to 0.91), c = 0.504, χ² = 4.58 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.204 | 26.73 | 7 | 0.000373 |
| 1 | 0.789 | 9.67 | 7 | 0.208 |
| 1.5 | 2.888 | 74.00 | 7 | 2.29e-13 |
| 2 | 10.186 | 184.86 | 7 | 1.83e-36 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.956 ± 0.071, b = -2.35 ± 0.96, χ² = 3.72 for 6 dof (p = 0.72)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 26.58 ± 1.27, b = -210.0 ± 16.0, χ² = 12.44 for 6 dof (p = 0.053)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0382 ± 0.0014 | 0.0346 ± 0.0012 | 0.0036 |
| 10^12 | 24.48 | 0.0352 ± 0.0014 | 0.0300 ± 0.0011 | 0.0051 |
| 10^13 | 26.69 | 0.0325 ± 0.0014 | 0.0263 ± 0.0010 | 0.0063 |
| 10^14 | 28.91 | 0.0303 ± 0.0014 | 0.0231 ± 0.0009 | 0.0072 |
| 10^15 | 31.13 | 0.0283 ± 0.0013 | 0.0205 ± 0.0008 | 0.0078 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2694 ± 0.0035 | 0.678 | 5.30 | 6 | 0.51 | -0.0076 ± 0.0036 (-2.1σ) |
| 2 | 2.2490 ± 0.0020 | 5.268 | 12.37 | 6 | 0.054 | -0.0279 ± 0.0021 (-13.1σ) |

### Windows below zero #10¹⁴ (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.85** (1σ range 0.81 to 0.90), c = 0.521, χ² = 9.23 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.202 | 73.99 | 9 | 2.5e-12 |
| 1 | 0.762 | 19.05 | 9 | 0.0248 |
| 1.5 | 2.597 | 159.26 | 9 | 1.06e-29 |
| 2 | 8.363 | 374.12 | 9 | 4.53e-75 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.922 ± 0.048, b = -2.00 ± 0.57, χ² = 6.73 for 8 dof (p = 0.57)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 24.62 ± 0.90, b = -180.1 ± 9.7, χ² = 29.64 for 8 dof (p = 0.00024)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0374 ± 0.0011 | 0.0333 ± 0.0010 | 0.0040 |
| 10^12 | 24.48 | 0.0343 ± 0.0011 | 0.0288 ± 0.0009 | 0.0055 |
| 10^13 | 26.69 | 0.0317 ± 0.0011 | 0.0251 ± 0.0008 | 0.0066 |
| 10^14 | 28.91 | 0.0295 ± 0.0010 | 0.0220 ± 0.0007 | 0.0075 |
| 10^15 | 31.13 | 0.0276 ± 0.0010 | 0.0194 ± 0.0006 | 0.0081 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2706 ± 0.0022 | 0.677 | 11.29 | 8 | 0.19 | -0.0063 ± 0.0023 (-2.8σ) |
| 2 | 2.2503 ± 0.0013 | 4.972 | 33.94 | 8 | 4.2e-05 | -0.0267 ± 0.0014 (-18.4σ) |

### Windows below zero #10¹⁴, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.90** (1σ range 0.85 to 0.96), c = 0.607, χ² = 6.95 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.196 | 60.41 | 8 | 3.87e-10 |
| 1 | 0.788 | 9.70 | 8 | 0.287 |
| 1.5 | 2.904 | 94.09 | 8 | 6.85e-17 |
| 2 | 10.145 | 244.48 | 8 | 2.54e-48 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.894 ± 0.058, b = -1.53 ± 0.79, χ² = 5.98 for 7 dof (p = 0.54)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 27.45 ± 1.17, b = -221.3 ± 14.6, χ² = 15.49 for 7 dof (p = 0.03)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0371 ± 0.0012 | 0.0353 ± 0.0011 | 0.0018 |
| 10^12 | 24.48 | 0.0340 ± 0.0012 | 0.0307 ± 0.0010 | 0.0033 |
| 10^13 | 26.69 | 0.0314 ± 0.0012 | 0.0269 ± 0.0009 | 0.0045 |
| 10^14 | 28.91 | 0.0291 ± 0.0011 | 0.0237 ± 0.0008 | 0.0054 |
| 10^15 | 31.13 | 0.0272 ± 0.0011 | 0.0210 ± 0.0007 | 0.0062 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2732 ± 0.0025 | 0.730 | 7.67 | 7 | 0.36 | -0.0038 ± 0.0026 (-1.4σ) |
| 2 | 2.2529 ± 0.0014 | 5.954 | 19.95 | 7 | 0.0057 | -0.0241 ± 0.0016 (-15.0σ) |

### All windows (11 windows, N0 = 9.94 to 28.91)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.91** (1σ range 0.87 to 0.95), c = 0.604, χ² = 16.99 for 9 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.197 | 126.69 | 10 | 2.21e-22 |
| 1 | 0.761 | 21.45 | 10 | 0.0182 |
| 1.5 | 2.593 | 165.66 | 10 | 2.2e-30 |
| 2 | 8.293 | 396.90 | 10 | 4.29e-79 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.872 ± 0.045, b = -1.40 ± 0.53, χ² = 14.39 for 9 dof (p = 0.11)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 24.77 ± 0.88, b = -181.9 ± 9.5, χ² = 30.43 for 9 dof (p = 0.00037)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0363 ± 0.0011 | 0.0335 ± 0.0009 | 0.0029 |
| 10^12 | 24.48 | 0.0333 ± 0.0010 | 0.0289 ± 0.0008 | 0.0044 |
| 10^13 | 26.69 | 0.0307 ± 0.0010 | 0.0252 ± 0.0008 | 0.0055 |
| 10^14 | 28.91 | 0.0285 ± 0.0010 | 0.0221 ± 0.0007 | 0.0064 |
| 10^15 | 31.13 | 0.0266 ± 0.0009 | 0.0195 ± 0.0006 | 0.0070 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2739 ± 0.0018 | 0.718 | 18.90 | 9 | 0.026 | -0.0031 ± 0.0020 (-1.6σ) |
| 2 | 2.2532 ± 0.0011 | 5.406 | 53.21 | 9 | 2.7e-08 | -0.0237 ± 0.0013 (-18.5σ) |

### All windows, without zeros 1–500k (10 windows, N0 = 11.19 to 28.91)

Free α, CUE limit fixed at 2.2770 ± 0.0007 (correlated): **α = 0.97** (1σ range 0.92 to 1.02), c = 0.723, χ² = 12.85 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.190 | 105.16 | 9 | 1.42e-18 |
| 1 | 0.785 | 13.18 | 9 | 0.154 |
| 1.5 | 2.906 | 98.18 | 9 | 3.66e-17 |
| 2 | 10.092 | 265.09 | 9 | 6.48e-52 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.832 ± 0.052, b = -0.69 ± 0.72, χ² = 12.26 for 8 dof (p = 0.14)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 27.49 ± 1.13, b = -221.8 ± 14.0, χ² = 15.51 for 8 dof (p = 0.05)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0360 ± 0.0011 | 0.0353 ± 0.0011 | 0.0006 |
| 10^12 | 24.48 | 0.0329 ± 0.0011 | 0.0308 ± 0.0010 | 0.0021 |
| 10^13 | 26.69 | 0.0302 ± 0.0011 | 0.0269 ± 0.0009 | 0.0033 |
| 10^14 | 28.91 | 0.0280 ± 0.0010 | 0.0237 ± 0.0008 | 0.0042 |
| 10^15 | 31.13 | 0.0260 ± 0.0010 | 0.0210 ± 0.0007 | 0.0050 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.2765 ± 0.0021 | 0.777 | 13.14 | 8 | 0.11 | -0.0005 ± 0.0022 (-0.2σ) |
| 2 | 2.2557 ± 0.0012 | 6.485 | 32.54 | 8 | 7.4e-05 | -0.0213 ± 0.0014 (-15.2σ) |

