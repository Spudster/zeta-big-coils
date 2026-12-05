# Zeta deficit fit, size = gap, quantity = B_cop

Inputs: `results\phase2_gap.json`, `results\cue.json`. CUE copula limit = intercept of the fit copula B = B∞ + b/N² over N ≥ 12 (se from the scatter): 1.8553 ± 0.0004.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 1.8271 ± 0.0006 | 0.0282 |
| 500,001 | 500,000 | 11.188 | 1.8301 ± 0.0008 | 0.0252 |
| 10,000,000 | 1,000,000 | 13.630 | 1.8346 ± 0.0007 | 0.0207 |
| 30,000,000 | 500,000 | 14.614 | 1.8369 ± 0.0011 | 0.0184 |
| 100,000,000 | 1,000,000 | 15.735 | 1.8385 ± 0.0008 | 0.0168 |
| 300,000,000 | 300,000 | 16.762 | 1.8407 ± 0.0016 | 0.0146 |
| 1,000,000,000 | 300,000 | 17.896 | 1.8428 ± 0.0016 | 0.0125 |
| 10,000,000,000 | 100,000 | 20.077 | 1.8444 ± 0.0030 | 0.0109 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 1.8482 ± 0.0007 | 0.0071 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 1.8497 ± 0.0006 | 0.0056 |
| 100,000,000,000,000 | 2,000,000 | 28.907 | 1.8508 ± 0.0006 | 0.0045 |

3 windows were scanned as tests: those from zero #10¹² (section 6), zero #10¹³ (section 10), zero #10¹⁴ (section 11). The section named is the one of the note that recorded the predictions, each time from fits to the windows below the tested one and before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, the windows below #10¹⁴, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.15** (1σ range 1.07 to 1.23), c = 0.402, χ² = 4.11 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.081 | 76.57 | 7 | 6.88e-14 |
| 1 | 0.279 | 7.71 | 7 | 0.358 |
| 1.5 | 0.920 | 20.68 | 7 | 0.00428 |
| 2 | 2.939 | 88.46 | 7 | 2.56e-16 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.234 ± 0.026, b = 0.49 ± 0.28, χ² = 4.54 for 6 dof (p = 0.6)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 6.42 ± 0.38, b = -36.1 ± 3.9, χ² = 1.22 for 6 dof (p = 0.98)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0115 ± 0.0006 | 0.0097 ± 0.0004 | 0.0018 |
| 10^12 | 24.48 | 0.0104 ± 0.0006 | 0.0083 ± 0.0004 | 0.0021 |
| 10^13 | 26.69 | 0.0095 ± 0.0006 | 0.0071 ± 0.0003 | 0.0024 |
| 10^14 | 28.91 | 0.0087 ± 0.0006 | 0.0062 ± 0.0003 | 0.0025 |
| 10^15 | 31.13 | 0.0080 ± 0.0006 | 0.0054 ± 0.0003 | 0.0026 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8589 ± 0.0017 | 0.320 | 3.46 | 6 | 0.75 | +0.0036 ± 0.0017 (+2.1σ) |
| 2 | 1.8463 ± 0.0009 | 1.955 | 8.30 | 6 | 0.22 | -0.0090 ± 0.0010 (-9.0σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.27** (1σ range 1.14 to 1.40), c = 0.551, χ² = 2.77 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.074 | 38.67 | 6 | 8.29e-07 |
| 1 | 0.275 | 7.10 | 6 | 0.311 |
| 1.5 | 0.990 | 5.77 | 6 | 0.45 |
| 2 | 3.471 | 31.17 | 6 | 2.35e-05 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.201 ± 0.038, b = 0.97 ± 0.48, χ² = 3.10 for 5 dof (p = 0.68)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 6.46 ± 0.56, b = -36.7 ± 6.7, χ² = 1.21 for 5 dof (p = 0.94)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0110 ± 0.0008 | 0.0097 ± 0.0005 | 0.0013 |
| 10^12 | 24.48 | 0.0098 ± 0.0008 | 0.0083 ± 0.0005 | 0.0015 |
| 10^13 | 26.69 | 0.0089 ± 0.0008 | 0.0071 ± 0.0004 | 0.0017 |
| 10^14 | 28.91 | 0.0081 ± 0.0008 | 0.0062 ± 0.0004 | 0.0019 |
| 10^15 | 31.13 | 0.0074 ± 0.0007 | 0.0055 ± 0.0004 | 0.0020 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8611 ± 0.0026 | 0.353 | 2.16 | 5 | 0.83 | +0.0058 ± 0.0026 (+2.2σ) |
| 2 | 1.8482 ± 0.0013 | 2.342 | 4.64 | 5 | 0.46 | -0.0071 ± 0.0014 (-5.2σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.14** (1σ range 1.06 to 1.23), c = 0.394, χ² = 3.73 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.081 | 71.50 | 6 | 2.01e-13 |
| 1 | 0.279 | 6.82 | 6 | 0.338 |
| 1.5 | 0.920 | 20.68 | 6 | 0.0021 |
| 2 | 2.940 | 87.94 | 6 | 8.13e-17 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.237 ± 0.026, b = 0.46 ± 0.28, χ² = 4.08 for 5 dof (p = 0.54)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 6.42 ± 0.38, b = -36.2 ± 3.9, χ² = 1.19 for 5 dof (p = 0.95)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0116 ± 0.0006 | 0.0097 ± 0.0004 | 0.0019 |
| 10^12 | 24.48 | 0.0105 ± 0.0006 | 0.0083 ± 0.0004 | 0.0022 |
| 10^13 | 26.69 | 0.0095 ± 0.0006 | 0.0071 ± 0.0003 | 0.0024 |
| 10^14 | 28.91 | 0.0088 ± 0.0006 | 0.0062 ± 0.0003 | 0.0026 |
| 10^15 | 31.13 | 0.0081 ± 0.0006 | 0.0054 ± 0.0003 | 0.0027 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8587 ± 0.0017 | 0.317 | 3.21 | 5 | 0.67 | +0.0034 ± 0.0018 (+1.9σ) |
| 2 | 1.8461 ± 0.0009 | 1.931 | 7.28 | 5 | 0.2 | -0.0092 ± 0.0010 (-9.0σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.32** (1σ range 1.25 to 1.38), c = 0.600, χ² = 15.79 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.078 | 231.63 | 8 | 1.34e-45 |
| 1 | 0.281 | 41.85 | 8 | 1.44e-06 |
| 1.5 | 0.924 | 22.71 | 8 | 0.00376 |
| 2 | 2.924 | 89.55 | 8 | 5.73e-16 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.182 ± 0.022, b = 1.08 ± 0.23, χ² = 19.72 for 7 dof (p = 0.0062)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 6.28 ± 0.37, b = -34.5 ± 3.7, χ² = 3.58 for 7 dof (p = 0.83)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0104 ± 0.0006 | 0.0095 ± 0.0004 | 0.0008 |
| 10^12 | 24.48 | 0.0093 ± 0.0005 | 0.0081 ± 0.0004 | 0.0011 |
| 10^13 | 26.69 | 0.0084 ± 0.0005 | 0.0070 ± 0.0003 | 0.0013 |
| 10^14 | 28.91 | 0.0076 ± 0.0005 | 0.0061 ± 0.0003 | 0.0015 |
| 10^15 | 31.13 | 0.0070 ± 0.0005 | 0.0053 ± 0.0003 | 0.0016 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8618 ± 0.0010 | 0.353 | 8.15 | 7 | 0.32 | +0.0065 ± 0.0011 (+5.8σ) |
| 2 | 1.8499 ± 0.0006 | 2.401 | 36.14 | 7 | 6.8e-06 | -0.0054 ± 0.0007 (-7.3σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.49** (1σ range 1.39 to 1.58), c = 0.958, χ² = 8.72 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.070 | 153.15 | 7 | 8.85e-30 |
| 1 | 0.273 | 38.98 | 7 | 1.97e-06 |
| 1.5 | 0.993 | 8.75 | 7 | 0.271 |
| 2 | 3.459 | 32.11 | 7 | 3.87e-05 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.130 ± 0.028, b = 1.88 ± 0.36, χ² = 11.04 for 6 dof (p = 0.087)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 6.13 ± 0.51, b = -32.5 ± 6.1, χ² = 3.40 for 6 dof (p = 0.76)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0096 ± 0.0006 | 0.0094 ± 0.0005 | 0.0002 |
| 10^12 | 24.48 | 0.0084 ± 0.0006 | 0.0080 ± 0.0005 | 0.0004 |
| 10^13 | 26.69 | 0.0075 ± 0.0006 | 0.0069 ± 0.0004 | 0.0006 |
| 10^14 | 28.91 | 0.0067 ± 0.0006 | 0.0060 ± 0.0004 | 0.0007 |
| 10^15 | 31.13 | 0.0061 ± 0.0006 | 0.0053 ± 0.0003 | 0.0009 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8636 ± 0.0013 | 0.385 | 3.39 | 6 | 0.76 | +0.0083 ± 0.0014 (+6.0σ) |
| 2 | 1.8519 ± 0.0008 | 2.959 | 16.40 | 6 | 0.012 | -0.0034 ± 0.0009 (-4.0σ) |

### Windows below zero #10¹⁴ (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.40** (1σ range 1.34 to 1.46), c = 0.742, χ² = 24.96 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.077 | 390.71 | 9 | 1.31e-78 |
| 1 | 0.284 | 80.06 | 9 | 1.57e-13 |
| 1.5 | 0.932 | 27.32 | 9 | 0.00124 |
| 2 | 2.927 | 89.59 | 9 | 1.97e-15 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.152 ± 0.020, b = 1.43 ± 0.21, χ² = 31.95 for 8 dof (p = 9.5e-05)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 6.19 ± 0.36, b = -33.2 ± 3.7, χ² = 6.96 for 8 dof (p = 0.54)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0097 ± 0.0005 | 0.0095 ± 0.0004 | 0.0002 |
| 10^12 | 24.48 | 0.0086 ± 0.0005 | 0.0081 ± 0.0004 | 0.0005 |
| 10^13 | 26.69 | 0.0077 ± 0.0005 | 0.0069 ± 0.0003 | 0.0008 |
| 10^14 | 28.91 | 0.0070 ± 0.0005 | 0.0060 ± 0.0003 | 0.0009 |
| 10^15 | 31.13 | 0.0064 ± 0.0004 | 0.0053 ± 0.0003 | 0.0011 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8627 ± 0.0008 | 0.364 | 10.10 | 8 | 0.26 | +0.0074 ± 0.0009 (+8.4σ) |
| 2 | 1.8515 ± 0.0005 | 2.599 | 52.14 | 8 | 1.6e-08 | -0.0038 ± 0.0006 (-6.1σ) |

### Windows below zero #10¹⁴, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.58** (1σ range 1.50 to 1.67), c = 1.231, χ² = 13.10 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.067 | 266.70 | 8 | 4.94e-53 |
| 1 | 0.273 | 74.17 | 8 | 7.22e-13 |
| 1.5 | 0.999 | 14.08 | 8 | 0.0798 |
| 2 | 3.459 | 32.11 | 8 | 8.89e-05 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.097 ± 0.024, b = 2.31 ± 0.30, χ² = 16.47 for 7 dof (p = 0.021)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 5.90 ± 0.49, b = -29.4 ± 5.8, χ² = 6.20 for 7 dof (p = 0.52)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0090 ± 0.0005 | 0.0092 ± 0.0005 | -0.0002 |
| 10^12 | 24.48 | 0.0078 ± 0.0005 | 0.0079 ± 0.0004 | -0.0000 |
| 10^13 | 26.69 | 0.0069 ± 0.0005 | 0.0067 ± 0.0004 | 0.0001 |
| 10^14 | 28.91 | 0.0061 ± 0.0005 | 0.0058 ± 0.0004 | 0.0003 |
| 10^15 | 31.13 | 0.0055 ± 0.0005 | 0.0051 ± 0.0003 | 0.0004 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8642 ± 0.0010 | 0.393 | 3.81 | 7 | 0.8 | +0.0089 ± 0.0011 (+8.4σ) |
| 2 | 1.8531 ± 0.0006 | 3.165 | 22.05 | 7 | 0.0025 | -0.0022 ± 0.0007 (-3.2σ) |

### All windows (11 windows, N0 = 9.94 to 28.91)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.45** (1σ range 1.39 to 1.51), c = 0.835, χ² = 31.54 for 9 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.076 | 520.55 | 10 | 1.79e-105 |
| 1 | 0.287 | 111.15 | 10 | 3.13e-19 |
| 1.5 | 0.939 | 32.24 | 10 | 0.000365 |
| 2 | 2.937 | 90.25 | 10 | 4.78e-15 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.135 ± 0.019, b = 1.64 ± 0.20, χ² = 40.72 for 9 dof (p = 5.6e-06)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 6.15 ± 0.36, b = -32.6 ± 3.6, χ² = 9.83 for 9 dof (p = 0.36)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0094 ± 0.0005 | 0.0094 ± 0.0004 | -0.0001 |
| 10^12 | 24.48 | 0.0082 ± 0.0005 | 0.0080 ± 0.0004 | 0.0002 |
| 10^13 | 26.69 | 0.0074 ± 0.0005 | 0.0069 ± 0.0003 | 0.0004 |
| 10^14 | 28.91 | 0.0066 ± 0.0004 | 0.0060 ± 0.0003 | 0.0006 |
| 10^15 | 31.13 | 0.0060 ± 0.0004 | 0.0053 ± 0.0003 | 0.0008 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8631 ± 0.0007 | 0.369 | 10.83 | 9 | 0.29 | +0.0078 ± 0.0008 (+10.0σ) |
| 2 | 1.8523 ± 0.0004 | 2.706 | 62.55 | 9 | 4.3e-10 | -0.0030 ± 0.0006 (-5.3σ) |

### All windows, without zeros 1–500k (10 windows, N0 = 11.19 to 28.91)

Free α, CUE limit fixed at 1.8553 ± 0.0004 (correlated): **α = 1.64** (1σ range 1.56 to 1.72), c = 1.411, χ² = 16.29 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.065 | 358.17 | 9 | 1.13e-71 |
| 1 | 0.274 | 102.87 | 9 | 4.13e-18 |
| 1.5 | 1.006 | 19.22 | 9 | 0.0234 |
| 2 | 3.467 | 32.40 | 9 | 0.000169 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.079 ± 0.023, b = 2.55 ± 0.28, χ² = 20.26 for 8 dof (p = 0.0094)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 5.78 ± 0.48, b = -27.7 ± 5.7, χ² = 8.51 for 8 dof (p = 0.39)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0087 ± 0.0005 | 0.0092 ± 0.0005 | -0.0005 |
| 10^12 | 24.48 | 0.0075 ± 0.0005 | 0.0078 ± 0.0004 | -0.0003 |
| 10^13 | 26.69 | 0.0065 ± 0.0005 | 0.0067 ± 0.0004 | -0.0001 |
| 10^14 | 28.91 | 0.0058 ± 0.0005 | 0.0058 ± 0.0004 | 0.0000 |
| 10^15 | 31.13 | 0.0052 ± 0.0005 | 0.0051 ± 0.0003 | 0.0001 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8643 ± 0.0008 | 0.395 | 3.89 | 8 | 0.87 | +0.0090 ± 0.0009 (+9.9σ) |
| 2 | 1.8537 ± 0.0005 | 3.272 | 25.73 | 8 | 0.0012 | -0.0016 ± 0.0006 (-2.6σ) |

