# Zeta deficit fit, size = flat, quantity = B_cop

Inputs: `results\phase2_flat.json`, `results\cue.json`. CUE copula limit = intercept of the fit copula B = B∞ + b/N² over N ≥ 12 (se from the scatter): 2.1867 ± 0.0007.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 2.1153 ± 0.0008 | 0.0713 |
| 500,001 | 500,000 | 11.188 | 2.1217 ± 0.0010 | 0.0650 |
| 10,000,000 | 1,000,000 | 13.630 | 2.1308 ± 0.0009 | 0.0559 |
| 30,000,000 | 500,000 | 14.614 | 2.1347 ± 0.0014 | 0.0519 |
| 100,000,000 | 1,000,000 | 15.735 | 2.1379 ± 0.0011 | 0.0487 |
| 300,000,000 | 300,000 | 16.762 | 2.1421 ± 0.0021 | 0.0446 |
| 1,000,000,000 | 300,000 | 17.896 | 2.1454 ± 0.0021 | 0.0413 |
| 10,000,000,000 | 100,000 | 20.077 | 2.1485 ± 0.0039 | 0.0381 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 2.1582 ± 0.0009 | 0.0285 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 2.1621 ± 0.0008 | 0.0245 |
| 100,000,000,000,000 | 2,000,000 | 28.907 | 2.1648 ± 0.0009 | 0.0219 |

3 windows were scanned as tests: those from zero #10¹² (section 6), zero #10¹³ (section 10), zero #10¹⁴ (section 11). The section named is the one of the note that recorded the predictions, each time from fits to the windows below the tested one and before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, the windows below #10¹⁴, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 0.84** (1σ range 0.81 to 0.88), c = 0.498, χ² = 3.24 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.216 | 91.27 | 7 | 6.79e-17 |
| 1 | 0.720 | 19.18 | 7 | 0.00763 |
| 1.5 | 2.268 | 236.63 | 7 | 1.94e-47 |
| 2 | 6.914 | 591.15 | 7 | 1.96e-123 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.860 ± 0.035, b = -1.48 ± 0.36, χ² = 2.31 for 6 dof (p = 0.89)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.79 ± 0.54, b = -127.8 ± 5.3, χ² = 10.08 for 6 dof (p = 0.12)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0356 ± 0.0009 | 0.0283 ± 0.0006 | 0.0073 |
| 10^12 | 24.48 | 0.0327 ± 0.0009 | 0.0243 ± 0.0006 | 0.0083 |
| 10^13 | 26.69 | 0.0301 ± 0.0009 | 0.0211 ± 0.0005 | 0.0091 |
| 10^14 | 28.91 | 0.0280 ± 0.0008 | 0.0184 ± 0.0004 | 0.0096 |
| 10^15 | 31.13 | 0.0261 ± 0.0008 | 0.0162 ± 0.0004 | 0.0099 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1778 ± 0.0022 | 0.625 | 4.16 | 6 | 0.66 | -0.0089 ± 0.0023 (-3.9σ) |
| 2 | 2.1532 ± 0.0012 | 3.825 | 12.90 | 6 | 0.045 | -0.0334 ± 0.0014 (-24.0σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 0.88** (1σ range 0.82 to 0.94), c = 0.553, χ² = 2.51 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.206 | 44.48 | 6 | 5.94e-08 |
| 1 | 0.744 | 6.25 | 6 | 0.396 |
| 1.5 | 2.591 | 98.65 | 6 | 4.79e-19 |
| 2 | 8.752 | 286.26 | 6 | 7.17e-59 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.843 ± 0.050, b = -1.25 ± 0.61, χ² = 2.09 for 5 dof (p = 0.84)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.34 ± 0.76, b = -148.2 ± 8.8, χ² = 1.61 for 5 dof (p = 0.9)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0353 ± 0.0011 | 0.0296 ± 0.0008 | 0.0057 |
| 10^12 | 24.48 | 0.0324 ± 0.0011 | 0.0255 ± 0.0007 | 0.0068 |
| 10^13 | 26.69 | 0.0298 ± 0.0011 | 0.0222 ± 0.0006 | 0.0077 |
| 10^14 | 28.91 | 0.0277 ± 0.0010 | 0.0194 ± 0.0006 | 0.0083 |
| 10^15 | 31.13 | 0.0258 ± 0.0010 | 0.0171 ± 0.0005 | 0.0087 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1805 ± 0.0033 | 0.665 | 2.88 | 5 | 0.72 | -0.0061 ± 0.0033 (-1.8σ) |
| 2 | 2.1561 ± 0.0017 | 4.413 | 7.33 | 5 | 0.2 | -0.0306 ± 0.0018 (-16.7σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 0.84** (1σ range 0.80 to 0.88), c = 0.494, χ² = 3.09 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.216 | 86.26 | 6 | 1.81e-16 |
| 1 | 0.720 | 19.07 | 6 | 0.00405 |
| 1.5 | 2.271 | 232.50 | 6 | 2.24e-47 |
| 2 | 6.934 | 582.53 | 6 | 1.37e-122 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.861 ± 0.036, b = -1.49 ± 0.36, χ² = 2.25 for 5 dof (p = 0.81)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.76 ± 0.54, b = -127.3 ± 5.3, χ² = 8.74 for 5 dof (p = 0.12)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0356 ± 0.0009 | 0.0283 ± 0.0006 | 0.0073 |
| 10^12 | 24.48 | 0.0327 ± 0.0009 | 0.0243 ± 0.0006 | 0.0084 |
| 10^13 | 26.69 | 0.0302 ± 0.0009 | 0.0210 ± 0.0005 | 0.0091 |
| 10^14 | 28.91 | 0.0280 ± 0.0008 | 0.0184 ± 0.0004 | 0.0096 |
| 10^15 | 31.13 | 0.0261 ± 0.0008 | 0.0162 ± 0.0004 | 0.0099 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1775 ± 0.0022 | 0.622 | 3.92 | 5 | 0.56 | -0.0091 ± 0.0023 (-3.9σ) |
| 2 | 2.1529 ± 0.0012 | 3.789 | 11.34 | 5 | 0.045 | -0.0337 ± 0.0014 (-23.9σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 0.94** (1σ range 0.91 to 0.97), c = 0.635, χ² = 19.51 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.217 | 312.25 | 8 | 1.01e-62 |
| 1 | 0.724 | 23.07 | 8 | 0.00327 |
| 1.5 | 2.222 | 260.21 | 8 | 1.18e-51 |
| 2 | 6.658 | 646.67 | 8 | 2.15e-134 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.802 ± 0.032, b = -0.80 ± 0.31, χ² = 16.49 for 7 dof (p = 0.021)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.97 ± 0.54, b = -130.8 ± 5.2, χ² = 24.54 for 7 dof (p = 0.00091)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0344 ± 0.0009 | 0.0284 ± 0.0006 | 0.0060 |
| 10^12 | 24.48 | 0.0314 ± 0.0008 | 0.0244 ± 0.0006 | 0.0070 |
| 10^13 | 26.69 | 0.0289 ± 0.0008 | 0.0212 ± 0.0005 | 0.0078 |
| 10^14 | 28.91 | 0.0268 ± 0.0008 | 0.0185 ± 0.0004 | 0.0083 |
| 10^15 | 31.13 | 0.0249 ± 0.0007 | 0.0163 ± 0.0004 | 0.0087 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1849 ± 0.0013 | 0.707 | 21.75 | 7 | 0.0028 | -0.0018 ± 0.0015 (-1.1σ) |
| 2 | 2.1609 ± 0.0008 | 4.780 | 93.57 | 7 | 2.3e-17 | -0.0257 ± 0.0011 (-23.5σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 1.02** (1σ range 0.98 to 1.06), c = 0.779, χ² = 11.52 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.203 | 216.44 | 7 | 3.76e-43 |
| 1 | 0.747 | 11.69 | 7 | 0.111 |
| 1.5 | 2.545 | 122.24 | 7 | 2.61e-23 |
| 2 | 8.373 | 364.57 | 7 | 9.33e-75 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.750 ± 0.040, b = -0.03 ± 0.47, χ² = 11.69 for 6 dof (p = 0.069)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.91 ± 0.73, b = -156.1 ± 8.3, χ² = 8.91 for 6 dof (p = 0.18)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0336 ± 0.0009 | 0.0300 ± 0.0008 | 0.0036 |
| 10^12 | 24.48 | 0.0306 ± 0.0009 | 0.0259 ± 0.0007 | 0.0047 |
| 10^13 | 26.69 | 0.0280 ± 0.0009 | 0.0225 ± 0.0006 | 0.0055 |
| 10^14 | 28.91 | 0.0259 ± 0.0009 | 0.0198 ± 0.0005 | 0.0061 |
| 10^15 | 31.13 | 0.0240 ± 0.0008 | 0.0174 ± 0.0005 | 0.0066 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1884 ± 0.0017 | 0.768 | 10.86 | 6 | 0.093 | +0.0017 ± 0.0019 (+0.9σ) |
| 2 | 2.1648 ± 0.0010 | 5.831 | 48.45 | 6 | 9.6e-09 | -0.0219 ± 0.0012 (-17.8σ) |

### Windows below zero #10¹⁴ (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 1.00** (1σ range 0.97 to 1.02), c = 0.724, χ² = 33.84 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.220 | 553.13 | 9 | 2.37e-113 |
| 1 | 0.731 | 33.87 | 9 | 9.43e-05 |
| 1.5 | 2.203 | 264.79 | 9 | 7.5e-52 |
| 2 | 6.551 | 659.73 | 9 | 3.12e-136 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.764 ± 0.031, b = -0.33 ± 0.29, χ² = 32.55 for 8 dof (p = 7.4e-05)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.96 ± 0.54, b = -131.4 ± 5.2, χ² = 29.72 for 8 dof (p = 0.00024)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0336 ± 0.0008 | 0.0284 ± 0.0006 | 0.0053 |
| 10^12 | 24.48 | 0.0307 ± 0.0008 | 0.0244 ± 0.0006 | 0.0063 |
| 10^13 | 26.69 | 0.0282 ± 0.0008 | 0.0211 ± 0.0005 | 0.0070 |
| 10^14 | 28.91 | 0.0260 ± 0.0007 | 0.0184 ± 0.0004 | 0.0076 |
| 10^15 | 31.13 | 0.0242 ± 0.0007 | 0.0162 ± 0.0004 | 0.0080 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1878 ± 0.0010 | 0.741 | 33.04 | 8 | 6.1e-05 | +0.0012 ± 0.0013 (+0.9σ) |
| 2 | 2.1647 ± 0.0006 | 5.251 | 149.80 | 8 | 2.2e-28 | -0.0220 ± 0.0010 (-22.6σ) |

### Windows below zero #10¹⁴, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 1.08** (1σ range 1.04 to 1.11), c = 0.908, χ² = 18.94 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.202 | 402.64 | 8 | 5.11e-82 |
| 1 | 0.753 | 23.87 | 8 | 0.00241 |
| 1.5 | 2.521 | 128.43 | 8 | 5.98e-24 |
| 2 | 8.171 | 391.22 | 8 | 1.41e-79 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.698 ± 0.036, b = 0.66 ± 0.41, χ² = 21.34 for 7 dof (p = 0.0033)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.05 ± 0.72, b = -158.4 ± 8.1, χ² = 10.87 for 7 dof (p = 0.14)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0327 ± 0.0009 | 0.0301 ± 0.0007 | 0.0026 |
| 10^12 | 24.48 | 0.0296 ± 0.0009 | 0.0260 ± 0.0007 | 0.0036 |
| 10^13 | 26.69 | 0.0271 ± 0.0008 | 0.0226 ± 0.0006 | 0.0045 |
| 10^14 | 28.91 | 0.0249 ± 0.0008 | 0.0198 ± 0.0005 | 0.0051 |
| 10^15 | 31.13 | 0.0231 ± 0.0008 | 0.0175 ± 0.0005 | 0.0056 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1909 ± 0.0013 | 0.801 | 15.61 | 7 | 0.029 | +0.0042 ± 0.0015 (+2.9σ) |
| 2 | 2.1680 ± 0.0007 | 6.376 | 73.59 | 7 | 2.8e-13 | -0.0186 ± 0.0010 (-17.8σ) |

### All windows (11 windows, N0 = 9.94 to 28.91)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 1.02** (1σ range 1.00 to 1.05), c = 0.775, χ² = 43.31 for 9 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.223 | 746.46 | 10 | 6.61e-154 |
| 1 | 0.737 | 44.18 | 10 | 3.06e-06 |
| 1.5 | 2.198 | 265.32 | 10 | 3.24e-51 |
| 2 | 6.518 | 661.58 | 10 | 1.1e-135 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.744 ± 0.030, b = -0.07 ± 0.28, χ² = 44.11 for 9 dof (p = 1.3e-06)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.91 ± 0.54, b = -131.3 ± 5.2, χ² = 32.66 for 9 dof (p = 0.00015)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0333 ± 0.0008 | 0.0283 ± 0.0006 | 0.0050 |
| 10^12 | 24.48 | 0.0303 ± 0.0008 | 0.0243 ± 0.0006 | 0.0060 |
| 10^13 | 26.69 | 0.0278 ± 0.0008 | 0.0210 ± 0.0005 | 0.0067 |
| 10^14 | 28.91 | 0.0257 ± 0.0007 | 0.0184 ± 0.0004 | 0.0073 |
| 10^15 | 31.13 | 0.0238 ± 0.0007 | 0.0162 ± 0.0004 | 0.0076 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1892 ± 0.0009 | 0.757 | 39.27 | 9 | 1e-05 | +0.0025 ± 0.0011 (+2.2σ) |
| 2 | 2.1667 ± 0.0005 | 5.517 | 189.69 | 9 | 4.8e-36 | -0.0199 ± 0.0009 (-21.7σ) |

### All windows, without zeros 1–500k (10 windows, N0 = 11.19 to 28.91)

Free α, CUE limit fixed at 2.1867 ± 0.0007 (correlated): **α = 1.10** (1σ range 1.07 to 1.14), c = 0.980, χ² = 23.62 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.203 | 552.54 | 9 | 3.18e-113 |
| 1 | 0.758 | 34.75 | 9 | 6.61e-05 |
| 1.5 | 2.510 | 130.04 | 9 | 1.16e-23 |
| 2 | 8.077 | 399.37 | 9 | 1.87e-80 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.672 ± 0.035, b = 1.01 ± 0.39, χ² = 27.92 for 8 dof (p = 0.00049)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 22.08 ± 0.72, b = -159.2 ± 8.1, χ² = 12.22 for 8 dof (p = 0.14)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0322 ± 0.0009 | 0.0301 ± 0.0007 | 0.0021 |
| 10^12 | 24.48 | 0.0292 ± 0.0008 | 0.0260 ± 0.0007 | 0.0032 |
| 10^13 | 26.69 | 0.0266 ± 0.0008 | 0.0226 ± 0.0006 | 0.0040 |
| 10^14 | 28.91 | 0.0245 ± 0.0008 | 0.0198 ± 0.0005 | 0.0046 |
| 10^15 | 31.13 | 0.0226 ± 0.0008 | 0.0175 ± 0.0005 | 0.0051 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1919 ± 0.0011 | 0.816 | 17.98 | 8 | 0.021 | +0.0053 ± 0.0013 (+4.1σ) |
| 2 | 2.1697 ± 0.0006 | 6.671 | 91.60 | 8 | 2.2e-16 | -0.0169 ± 0.0010 (-17.5σ) |

