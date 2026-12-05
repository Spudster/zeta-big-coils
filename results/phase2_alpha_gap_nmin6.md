# Zeta deficit fit, size = gap, quantity = B

Inputs: `results\phase2_gap.json`, `results\cue.json`. CUE limit = intercept of the fit B = B∞ + b/N² over N ≥ 6: 1.8473 ± 0.0005.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 1.8190 ± 0.0016 | 0.0282 |
| 500,001 | 500,000 | 11.188 | 1.8212 ± 0.0018 | 0.0261 |
| 10,000,000 | 1,000,000 | 13.630 | 1.8245 ± 0.0015 | 0.0228 |
| 30,000,000 | 500,000 | 14.614 | 1.8250 ± 0.0020 | 0.0222 |
| 100,000,000 | 1,000,000 | 15.735 | 1.8277 ± 0.0016 | 0.0195 |
| 300,000,000 | 300,000 | 16.762 | 1.8307 ± 0.0026 | 0.0165 |
| 1,000,000,000 | 300,000 | 17.896 | 1.8351 ± 0.0025 | 0.0121 |
| 10,000,000,000 | 100,000 | 20.077 | 1.8376 ± 0.0047 | 0.0096 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 1.8380 ± 0.0010 | 0.0093 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 1.8403 ± 0.0011 | 0.0069 |
| 100,000,000,000,000 | 2,000,000 | 28.907 | 1.8425 ± 0.0011 | 0.0047 |

3 windows were scanned as tests: those from zero #10¹² (section 6), zero #10¹³ (section 10), zero #10¹⁴ (section 11). The section named is the one of the note that recorded the predictions, each time from fits to the windows below the tested one and before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, the windows below #10¹⁴, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 0.97** (1σ range 0.82 to 1.12), c = 0.274, χ² = 6.97 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.082 | 17.20 | 7 | 0.0161 |
| 1 | 0.292 | 7.00 | 7 | 0.428 |
| 1.5 | 1.006 | 18.58 | 7 | 0.00959 |
| 2 | 3.350 | 47.51 | 7 | 4.44e-08 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.309 ± 0.049, b = -0.20 ± 0.57, χ² = 6.88 for 6 dof (p = 0.33)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.83 ± 0.69, b = -50.1 ± 7.6, χ² = 3.82 for 6 dof (p = 0.7)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0135 ± 0.0011 | 0.0113 ± 0.0007 | 0.0022 |
| 10^12 | 24.48 | 0.0123 ± 0.0011 | 0.0097 ± 0.0006 | 0.0026 |
| 10^13 | 26.69 | 0.0113 ± 0.0011 | 0.0084 ± 0.0006 | 0.0029 |
| 10^14 | 28.91 | 0.0105 ± 0.0010 | 0.0073 ± 0.0005 | 0.0032 |
| 10^15 | 31.13 | 0.0097 ± 0.0010 | 0.0064 ± 0.0005 | 0.0033 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8473 ± 0.0034 | 0.293 | 7.00 | 6 | 0.32 | +0.0001 ± 0.0035 (+0.0σ) |
| 2 | 1.8358 ± 0.0018 | 1.791 | 9.68 | 6 | 0.14 | -0.0114 ± 0.0019 (-6.2σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.16** (1σ range 0.94 to 1.38), c = 0.450, χ² = 5.71 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.080 | 14.53 | 6 | 0.0243 |
| 1 | 0.298 | 6.21 | 6 | 0.4 |
| 1.5 | 1.092 | 8.05 | 6 | 0.235 |
| 2 | 3.914 | 19.40 | 6 | 0.00355 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.259 ± 0.070, b = 0.53 ± 0.93, χ² = 5.89 for 5 dof (p = 0.32)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.85 ± 1.01, b = -50.3 ± 12.8, χ² = 3.82 for 5 dof (p = 0.58)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0127 ± 0.0013 | 0.0113 ± 0.0009 | 0.0014 |
| 10^12 | 24.48 | 0.0115 ± 0.0014 | 0.0097 ± 0.0008 | 0.0018 |
| 10^13 | 26.69 | 0.0104 ± 0.0014 | 0.0084 ± 0.0008 | 0.0021 |
| 10^14 | 28.91 | 0.0096 ± 0.0013 | 0.0073 ± 0.0007 | 0.0023 |
| 10^15 | 31.13 | 0.0089 ± 0.0013 | 0.0064 ± 0.0006 | 0.0024 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8518 ± 0.0049 | 0.361 | 5.37 | 5 | 0.37 | +0.0045 ± 0.0049 (+0.9σ) |
| 2 | 1.8385 ± 0.0025 | 2.375 | 7.29 | 5 | 0.2 | -0.0088 ± 0.0025 (-3.5σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 0.94** (1σ range 0.78 to 1.09), c = 0.250, χ² = 5.74 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.082 | 13.91 | 6 | 0.0307 |
| 1 | 0.293 | 5.91 | 6 | 0.433 |
| 1.5 | 1.006 | 18.43 | 6 | 0.00523 |
| 2 | 3.350 | 47.49 | 6 | 1.49e-08 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.320 ± 0.049, b = -0.33 ± 0.58, χ² = 5.60 for 5 dof (p = 0.35)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.90 ± 0.70, b = -50.9 ± 7.7, χ² = 3.24 for 5 dof (p = 0.66)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0137 ± 0.0011 | 0.0113 ± 0.0007 | 0.0024 |
| 10^12 | 24.48 | 0.0125 ± 0.0011 | 0.0097 ± 0.0007 | 0.0028 |
| 10^13 | 26.69 | 0.0115 ± 0.0011 | 0.0084 ± 0.0006 | 0.0031 |
| 10^14 | 28.91 | 0.0107 ± 0.0010 | 0.0073 ± 0.0005 | 0.0033 |
| 10^15 | 31.13 | 0.0099 ± 0.0010 | 0.0065 ± 0.0005 | 0.0035 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8463 ± 0.0036 | 0.281 | 5.84 | 5 | 0.32 | -0.0010 ± 0.0036 (-0.3σ) |
| 2 | 1.8352 ± 0.0019 | 1.710 | 7.82 | 5 | 0.17 | -0.0121 ± 0.0019 (-6.3σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.17** (1σ range 1.06 to 1.28), c = 0.442, χ² = 10.33 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.076 | 57.33 | 8 | 1.55e-09 |
| 1 | 0.288 | 12.97 | 8 | 0.113 |
| 1.5 | 1.007 | 18.99 | 8 | 0.0149 |
| 2 | 3.342 | 55.18 | 8 | 4.08e-09 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.242 ± 0.037, b = 0.57 ± 0.44, χ² = 11.28 for 7 dof (p = 0.13)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.75 ± 0.63, b = -49.2 ± 6.9, χ² = 3.90 for 7 dof (p = 0.79)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0120 ± 0.0008 | 0.0112 ± 0.0007 | 0.0009 |
| 10^12 | 24.48 | 0.0109 ± 0.0008 | 0.0096 ± 0.0006 | 0.0013 |
| 10^13 | 26.69 | 0.0099 ± 0.0008 | 0.0083 ± 0.0005 | 0.0016 |
| 10^14 | 28.91 | 0.0091 ± 0.0008 | 0.0072 ± 0.0005 | 0.0018 |
| 10^15 | 31.13 | 0.0084 ± 0.0008 | 0.0064 ± 0.0004 | 0.0020 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8512 ± 0.0019 | 0.341 | 8.80 | 7 | 0.27 | +0.0039 ± 0.0019 (+2.0σ) |
| 2 | 1.8402 ± 0.0011 | 2.390 | 18.81 | 7 | 0.0088 | -0.0071 ± 0.0012 (-6.0σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.33** (1σ range 1.19 to 1.48), c = 0.710, χ² = 6.79 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.072 | 47.98 | 7 | 3.59e-08 |
| 1 | 0.290 | 12.81 | 7 | 0.0768 |
| 1.5 | 1.093 | 8.07 | 7 | 0.326 |
| 2 | 3.930 | 24.53 | 7 | 0.00092 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.189 ± 0.046, b = 1.44 ± 0.63, χ² = 7.59 for 6 dof (p = 0.27)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.69 ± 0.84, b = -48.4 ± 10.7, χ² = 3.89 for 6 dof (p = 0.69)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0114 ± 0.0009 | 0.0111 ± 0.0008 | 0.0003 |
| 10^12 | 24.48 | 0.0101 ± 0.0009 | 0.0095 ± 0.0007 | 0.0006 |
| 10^13 | 26.69 | 0.0091 ± 0.0009 | 0.0083 ± 0.0006 | 0.0008 |
| 10^14 | 28.91 | 0.0083 ± 0.0009 | 0.0072 ± 0.0006 | 0.0011 |
| 10^15 | 31.13 | 0.0076 ± 0.0009 | 0.0063 ± 0.0005 | 0.0012 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8535 ± 0.0023 | 0.384 | 5.52 | 6 | 0.48 | +0.0062 ± 0.0023 (+2.7σ) |
| 2 | 1.8421 ± 0.0013 | 3.013 | 10.27 | 6 | 0.11 | -0.0051 ± 0.0014 (-3.8σ) |

### Windows below zero #10¹⁴ (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.27** (1σ range 1.18 to 1.37), c = 0.575, χ² = 14.29 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.072 | 98.91 | 9 | 2.61e-17 |
| 1 | 0.284 | 23.60 | 9 | 0.00499 |
| 1.5 | 1.007 | 19.45 | 9 | 0.0217 |
| 2 | 3.336 | 56.20 | 9 | 7.19e-09 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.203 ± 0.032, b = 1.03 ± 0.39, χ² = 16.42 for 8 dof (p = 0.037)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.55 ± 0.60, b = -46.9 ± 6.6, χ² = 5.19 for 8 dof (p = 0.74)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0112 ± 0.0008 | 0.0110 ± 0.0006 | 0.0002 |
| 10^12 | 24.48 | 0.0100 ± 0.0007 | 0.0094 ± 0.0006 | 0.0006 |
| 10^13 | 26.69 | 0.0091 ± 0.0007 | 0.0081 ± 0.0005 | 0.0009 |
| 10^14 | 28.91 | 0.0083 ± 0.0007 | 0.0071 ± 0.0005 | 0.0012 |
| 10^15 | 31.13 | 0.0076 ± 0.0007 | 0.0062 ± 0.0004 | 0.0013 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8528 ± 0.0015 | 0.360 | 10.61 | 8 | 0.22 | +0.0055 ± 0.0015 (+3.6σ) |
| 2 | 1.8419 ± 0.0008 | 2.636 | 25.56 | 8 | 0.0012 | -0.0053 ± 0.0010 (-5.5σ) |

### Windows below zero #10¹⁴, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.44** (1σ range 1.32 to 1.57), c = 0.941, χ² = 8.86 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.068 | 82.03 | 8 | 1.9e-14 |
| 1 | 0.284 | 23.59 | 8 | 0.00268 |
| 1.5 | 1.090 | 9.06 | 8 | 0.337 |
| 2 | 3.930 | 25.04 | 8 | 0.00153 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.149 ± 0.039, b = 1.96 ± 0.54, χ² = 10.19 for 7 dof (p = 0.18)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.36 ± 0.78, b = -44.0 ± 9.8, χ² = 5.04 for 7 dof (p = 0.66)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0107 ± 0.0008 | 0.0108 ± 0.0007 | -0.0002 |
| 10^12 | 24.48 | 0.0094 ± 0.0008 | 0.0093 ± 0.0007 | 0.0001 |
| 10^13 | 26.69 | 0.0083 ± 0.0008 | 0.0080 ± 0.0006 | 0.0003 |
| 10^14 | 28.91 | 0.0075 ± 0.0008 | 0.0070 ± 0.0005 | 0.0005 |
| 10^15 | 31.13 | 0.0068 ± 0.0007 | 0.0061 ± 0.0005 | 0.0007 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8547 ± 0.0017 | 0.401 | 6.23 | 7 | 0.51 | +0.0075 ± 0.0018 (+4.2σ) |
| 2 | 1.8436 ± 0.0010 | 3.268 | 13.25 | 7 | 0.066 | -0.0037 ± 0.0011 (-3.4σ) |

### All windows (11 windows, N0 = 9.94 to 28.91)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.36** (1σ range 1.27 to 1.45), c = 0.714, χ² = 20.26 for 9 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.069 | 143.81 | 10 | 6.96e-26 |
| 1 | 0.282 | 39.20 | 10 | 2.34e-05 |
| 1.5 | 1.008 | 22.48 | 10 | 0.0128 |
| 2 | 3.339 | 56.36 | 10 | 1.76e-08 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.171 ± 0.030, b = 1.41 ± 0.36, χ² = 23.67 for 9 dof (p = 0.0049)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.34 ± 0.59, b = -44.4 ± 6.4, χ² = 8.66 for 9 dof (p = 0.47)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0105 ± 0.0007 | 0.0108 ± 0.0006 | -0.0002 |
| 10^12 | 24.48 | 0.0094 ± 0.0007 | 0.0092 ± 0.0006 | 0.0001 |
| 10^13 | 26.69 | 0.0084 ± 0.0007 | 0.0080 ± 0.0005 | 0.0004 |
| 10^14 | 28.91 | 0.0076 ± 0.0006 | 0.0069 ± 0.0005 | 0.0007 |
| 10^15 | 31.13 | 0.0070 ± 0.0006 | 0.0061 ± 0.0004 | 0.0009 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8540 ± 0.0012 | 0.376 | 13.30 | 9 | 0.15 | +0.0068 ± 0.0013 (+5.1σ) |
| 2 | 1.8432 ± 0.0007 | 2.822 | 33.84 | 9 | 9.5e-05 | -0.0041 ± 0.0009 (-4.7σ) |

### All windows, without zeros 1–500k (10 windows, N0 = 11.19 to 28.91)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.54** (1σ range 1.43 to 1.66), c = 1.214, χ² = 12.74 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.064 | 119.24 | 9 | 1.91e-21 |
| 1 | 0.279 | 38.97 | 9 | 1.17e-05 |
| 1.5 | 1.087 | 12.87 | 9 | 0.169 |
| 2 | 3.932 | 25.34 | 9 | 0.00261 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.115 ± 0.035, b = 2.42 ± 0.49, χ² = 14.61 for 8 dof (p = 0.067)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 6.99 ± 0.76, b = -39.3 ± 9.5, χ² = 8.13 for 8 dof (p = 0.42)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0101 ± 0.0007 | 0.0105 ± 0.0007 | -0.0005 |
| 10^12 | 24.48 | 0.0087 ± 0.0007 | 0.0090 ± 0.0006 | -0.0002 |
| 10^13 | 26.69 | 0.0077 ± 0.0007 | 0.0078 ± 0.0006 | -0.0000 |
| 10^14 | 28.91 | 0.0069 ± 0.0007 | 0.0067 ± 0.0005 | 0.0001 |
| 10^15 | 31.13 | 0.0062 ± 0.0007 | 0.0059 ± 0.0005 | 0.0003 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8558 ± 0.0015 | 0.417 | 7.72 | 8 | 0.46 | +0.0086 ± 0.0015 (+5.6σ) |
| 2 | 1.8447 ± 0.0008 | 3.479 | 17.87 | 8 | 0.022 | -0.0026 ± 0.0009 (-2.7σ) |

