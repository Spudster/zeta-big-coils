# Zeta deficit fit, size = gap, quantity = B

Inputs: `results\phase2_gap.json`, `results\cue.json`. CUE limit = intercept of the fit B = B∞ + b/N² over N ≥ 12: 1.8473 ± 0.0005.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 1.8190 ± 0.0016 | 0.0283 |
| 500,001 | 500,000 | 11.188 | 1.8212 ± 0.0018 | 0.0261 |
| 10,000,000 | 1,000,000 | 13.630 | 1.8245 ± 0.0015 | 0.0228 |
| 30,000,000 | 500,000 | 14.614 | 1.8250 ± 0.0020 | 0.0223 |
| 100,000,000 | 1,000,000 | 15.735 | 1.8277 ± 0.0016 | 0.0196 |
| 300,000,000 | 300,000 | 16.762 | 1.8307 ± 0.0026 | 0.0166 |
| 1,000,000,000 | 300,000 | 17.896 | 1.8351 ± 0.0025 | 0.0122 |
| 10,000,000,000 | 100,000 | 20.077 | 1.8376 ± 0.0047 | 0.0097 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 1.8380 ± 0.0010 | 0.0093 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 1.8403 ± 0.0011 | 0.0070 |
| 100,000,000,000,000 | 2,000,000 | 28.907 | 1.8425 ± 0.0011 | 0.0048 |

3 windows were scanned as tests: those from zero #10¹² (section 6), zero #10¹³ (section 10), zero #10¹⁴ (section 11). The section named is the one of the note that recorded the predictions, each time from fits to the windows below the tested one and before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, the windows below #10¹⁴, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 0.97** (1σ range 0.82 to 1.12), c = 0.273, χ² = 6.97 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.082 | 17.15 | 7 | 0.0165 |
| 1 | 0.293 | 7.00 | 7 | 0.428 |
| 1.5 | 1.005 | 18.61 | 7 | 0.00949 |
| 2 | 3.335 | 47.28 | 7 | 4.93e-08 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.310 ± 0.049, b = -0.21 ± 0.57, χ² = 6.87 for 6 dof (p = 0.33)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.85 ± 0.70, b = -50.3 ± 7.6, χ² = 3.80 for 6 dof (p = 0.7)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0135 ± 0.0011 | 0.0113 ± 0.0007 | 0.0022 |
| 10^12 | 24.48 | 0.0123 ± 0.0011 | 0.0097 ± 0.0007 | 0.0027 |
| 10^13 | 26.69 | 0.0113 ± 0.0011 | 0.0084 ± 0.0006 | 0.0030 |
| 10^14 | 28.91 | 0.0105 ± 0.0010 | 0.0073 ± 0.0005 | 0.0032 |
| 10^15 | 31.13 | 0.0098 ± 0.0010 | 0.0064 ± 0.0005 | 0.0033 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8473 ± 0.0034 | 0.293 | 7.00 | 6 | 0.32 | +0.0000 ± 0.0035 (+0.0σ) |
| 2 | 1.8358 ± 0.0018 | 1.791 | 9.68 | 6 | 0.14 | -0.0115 ± 0.0019 (-6.1σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.16** (1σ range 0.94 to 1.38), c = 0.449, χ² = 5.70 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.080 | 14.50 | 6 | 0.0246 |
| 1 | 0.299 | 6.20 | 6 | 0.402 |
| 1.5 | 1.093 | 8.07 | 6 | 0.233 |
| 2 | 3.910 | 19.42 | 6 | 0.00351 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.260 ± 0.071, b = 0.52 ± 0.94, χ² = 5.88 for 5 dof (p = 0.32)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.87 ± 1.02, b = -50.6 ± 12.8, χ² = 3.80 for 5 dof (p = 0.58)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0127 ± 0.0014 | 0.0113 ± 0.0009 | 0.0014 |
| 10^12 | 24.48 | 0.0115 ± 0.0014 | 0.0097 ± 0.0008 | 0.0018 |
| 10^13 | 26.69 | 0.0105 ± 0.0014 | 0.0084 ± 0.0008 | 0.0021 |
| 10^14 | 28.91 | 0.0096 ± 0.0014 | 0.0073 ± 0.0007 | 0.0023 |
| 10^15 | 31.13 | 0.0089 ± 0.0013 | 0.0064 ± 0.0006 | 0.0024 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8518 ± 0.0049 | 0.361 | 5.37 | 5 | 0.37 | +0.0045 ± 0.0049 (+0.9σ) |
| 2 | 1.8385 ± 0.0025 | 2.375 | 7.29 | 5 | 0.2 | -0.0088 ± 0.0025 (-3.5σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 0.93** (1σ range 0.78 to 1.09), c = 0.249, χ² = 5.74 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.083 | 13.87 | 6 | 0.0312 |
| 1 | 0.294 | 5.92 | 6 | 0.432 |
| 1.5 | 1.005 | 18.46 | 6 | 0.00518 |
| 2 | 3.334 | 47.26 | 6 | 1.66e-08 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.321 ± 0.050, b = -0.33 ± 0.58, χ² = 5.59 for 5 dof (p = 0.35)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.93 ± 0.70, b = -51.1 ± 7.7, χ² = 3.23 for 5 dof (p = 0.66)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0138 ± 0.0011 | 0.0114 ± 0.0007 | 0.0024 |
| 10^12 | 24.48 | 0.0126 ± 0.0011 | 0.0097 ± 0.0007 | 0.0028 |
| 10^13 | 26.69 | 0.0116 ± 0.0011 | 0.0084 ± 0.0006 | 0.0031 |
| 10^14 | 28.91 | 0.0107 ± 0.0011 | 0.0074 ± 0.0005 | 0.0033 |
| 10^15 | 31.13 | 0.0100 ± 0.0010 | 0.0065 ± 0.0005 | 0.0035 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8463 ± 0.0036 | 0.281 | 5.84 | 5 | 0.32 | -0.0010 ± 0.0036 (-0.3σ) |
| 2 | 1.8352 ± 0.0019 | 1.710 | 7.82 | 5 | 0.17 | -0.0121 ± 0.0019 (-6.3σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.17** (1σ range 1.06 to 1.27), c = 0.440, χ² = 10.30 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.077 | 56.98 | 8 | 1.82e-09 |
| 1 | 0.289 | 12.83 | 8 | 0.118 |
| 1.5 | 1.006 | 19.00 | 8 | 0.0149 |
| 2 | 3.316 | 54.40 | 8 | 5.78e-09 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.244 ± 0.037, b = 0.56 ± 0.44, χ² = 11.23 for 7 dof (p = 0.13)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.78 ± 0.64, b = -49.5 ± 7.0, χ² = 3.88 for 7 dof (p = 0.79)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0121 ± 0.0009 | 0.0112 ± 0.0007 | 0.0009 |
| 10^12 | 24.48 | 0.0109 ± 0.0008 | 0.0096 ± 0.0006 | 0.0013 |
| 10^13 | 26.69 | 0.0099 ± 0.0008 | 0.0083 ± 0.0005 | 0.0016 |
| 10^14 | 28.91 | 0.0091 ± 0.0008 | 0.0073 ± 0.0005 | 0.0019 |
| 10^15 | 31.13 | 0.0084 ± 0.0008 | 0.0064 ± 0.0004 | 0.0020 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8512 ± 0.0019 | 0.341 | 8.80 | 7 | 0.27 | +0.0039 ± 0.0019 (+2.0σ) |
| 2 | 1.8402 ± 0.0011 | 2.390 | 18.81 | 7 | 0.0088 | -0.0071 ± 0.0012 (-6.0σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.33** (1σ range 1.19 to 1.48), c = 0.704, χ² = 6.78 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.073 | 47.75 | 7 | 3.99e-08 |
| 1 | 0.292 | 12.65 | 7 | 0.0811 |
| 1.5 | 1.094 | 8.10 | 7 | 0.324 |
| 2 | 3.914 | 24.40 | 7 | 0.000968 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.191 ± 0.047, b = 1.42 ± 0.63, χ² = 7.57 for 6 dof (p = 0.27)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.73 ± 0.86, b = -48.8 ± 10.8, χ² = 3.87 for 6 dof (p = 0.69)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0114 ± 0.0009 | 0.0112 ± 0.0008 | 0.0003 |
| 10^12 | 24.48 | 0.0102 ± 0.0009 | 0.0096 ± 0.0007 | 0.0006 |
| 10^13 | 26.69 | 0.0091 ± 0.0009 | 0.0083 ± 0.0007 | 0.0009 |
| 10^14 | 28.91 | 0.0083 ± 0.0009 | 0.0072 ± 0.0006 | 0.0011 |
| 10^15 | 31.13 | 0.0076 ± 0.0009 | 0.0064 ± 0.0005 | 0.0012 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8535 ± 0.0023 | 0.384 | 5.52 | 6 | 0.48 | +0.0062 ± 0.0023 (+2.7σ) |
| 2 | 1.8421 ± 0.0013 | 3.013 | 10.27 | 6 | 0.11 | -0.0052 ± 0.0014 (-3.8σ) |

### Windows below zero #10¹⁴ (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.27** (1σ range 1.18 to 1.37), c = 0.569, χ² = 14.24 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.073 | 98.10 | 9 | 3.81e-17 |
| 1 | 0.287 | 23.15 | 9 | 0.00587 |
| 1.5 | 1.006 | 19.47 | 9 | 0.0214 |
| 2 | 3.308 | 55.19 | 9 | 1.12e-08 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.205 ± 0.033, b = 1.02 ± 0.39, χ² = 16.34 for 8 dof (p = 0.038)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.60 ± 0.62, b = -47.3 ± 6.7, χ² = 5.12 for 8 dof (p = 0.75)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0113 ± 0.0008 | 0.0110 ± 0.0007 | 0.0002 |
| 10^12 | 24.48 | 0.0101 ± 0.0008 | 0.0095 ± 0.0006 | 0.0006 |
| 10^13 | 26.69 | 0.0091 ± 0.0007 | 0.0082 ± 0.0005 | 0.0009 |
| 10^14 | 28.91 | 0.0083 ± 0.0007 | 0.0071 ± 0.0005 | 0.0012 |
| 10^15 | 31.13 | 0.0076 ± 0.0007 | 0.0063 ± 0.0004 | 0.0014 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8528 ± 0.0015 | 0.360 | 10.61 | 8 | 0.22 | +0.0055 ± 0.0015 (+3.5σ) |
| 2 | 1.8419 ± 0.0008 | 2.636 | 25.56 | 8 | 0.0012 | -0.0054 ± 0.0010 (-5.4σ) |

### Windows below zero #10¹⁴, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.44** (1σ range 1.32 to 1.57), c = 0.931, χ² = 8.83 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.068 | 81.51 | 8 | 2.43e-14 |
| 1 | 0.286 | 23.15 | 8 | 0.00318 |
| 1.5 | 1.092 | 9.06 | 8 | 0.337 |
| 2 | 3.911 | 24.84 | 8 | 0.00165 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.151 ± 0.039, b = 1.95 ± 0.54, χ² = 10.15 for 7 dof (p = 0.18)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.41 ± 0.80, b = -44.6 ± 10.0, χ² = 4.98 for 7 dof (p = 0.66)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0107 ± 0.0008 | 0.0109 ± 0.0008 | -0.0002 |
| 10^12 | 24.48 | 0.0094 ± 0.0008 | 0.0093 ± 0.0007 | 0.0001 |
| 10^13 | 26.69 | 0.0084 ± 0.0008 | 0.0081 ± 0.0006 | 0.0003 |
| 10^14 | 28.91 | 0.0076 ± 0.0008 | 0.0070 ± 0.0006 | 0.0005 |
| 10^15 | 31.13 | 0.0069 ± 0.0008 | 0.0062 ± 0.0005 | 0.0007 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8547 ± 0.0017 | 0.401 | 6.23 | 7 | 0.51 | +0.0074 ± 0.0018 (+4.1σ) |
| 2 | 1.8436 ± 0.0010 | 3.268 | 13.25 | 7 | 0.066 | -0.0037 ± 0.0011 (-3.4σ) |

### All windows (11 windows, N0 = 9.94 to 28.91)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.35** (1σ range 1.27 to 1.45), c = 0.706, χ² = 20.15 for 9 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.070 | 142.39 | 10 | 1.37e-25 |
| 1 | 0.285 | 38.21 | 10 | 3.48e-05 |
| 1.5 | 1.008 | 22.52 | 10 | 0.0127 |
| 2 | 3.314 | 55.46 | 10 | 2.6e-08 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.174 ± 0.031, b = 1.39 ± 0.36, χ² = 23.54 for 9 dof (p = 0.0051)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.41 ± 0.61, b = -45.0 ± 6.6, χ² = 8.48 for 9 dof (p = 0.49)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0106 ± 0.0007 | 0.0109 ± 0.0007 | -0.0002 |
| 10^12 | 24.48 | 0.0094 ± 0.0007 | 0.0093 ± 0.0006 | 0.0001 |
| 10^13 | 26.69 | 0.0085 ± 0.0007 | 0.0080 ± 0.0005 | 0.0004 |
| 10^14 | 28.91 | 0.0077 ± 0.0007 | 0.0070 ± 0.0005 | 0.0007 |
| 10^15 | 31.13 | 0.0070 ± 0.0007 | 0.0062 ± 0.0004 | 0.0009 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8540 ± 0.0012 | 0.376 | 13.30 | 9 | 0.15 | +0.0067 ± 0.0013 (+5.0σ) |
| 2 | 1.8432 ± 0.0007 | 2.822 | 33.84 | 9 | 9.5e-05 | -0.0041 ± 0.0009 (-4.6σ) |

### All windows, without zeros 1–500k (10 windows, N0 = 11.19 to 28.91)

Free α, CUE limit fixed at 1.8473 ± 0.0005 (correlated): **α = 1.54** (1σ range 1.42 to 1.66), c = 1.196, χ² = 12.68 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.065 | 118.31 | 9 | 2.96e-21 |
| 1 | 0.282 | 38.05 | 9 | 1.71e-05 |
| 1.5 | 1.092 | 12.76 | 9 | 0.174 |
| 2 | 3.917 | 25.20 | 9 | 0.00276 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.118 ± 0.036, b = 2.40 ± 0.49, χ² = 14.56 for 8 dof (p = 0.068)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 7.07 ± 0.78, b = -40.1 ± 9.7, χ² = 8.00 for 8 dof (p = 0.43)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0101 ± 0.0008 | 0.0106 ± 0.0007 | -0.0005 |
| 10^12 | 24.48 | 0.0088 ± 0.0008 | 0.0091 ± 0.0007 | -0.0003 |
| 10^13 | 26.69 | 0.0078 ± 0.0007 | 0.0078 ± 0.0006 | -0.0000 |
| 10^14 | 28.91 | 0.0069 ± 0.0007 | 0.0068 ± 0.0005 | 0.0001 |
| 10^15 | 31.13 | 0.0063 ± 0.0007 | 0.0060 ± 0.0005 | 0.0003 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 1.8558 ± 0.0015 | 0.417 | 7.72 | 8 | 0.46 | +0.0085 ± 0.0015 (+5.5σ) |
| 2 | 1.8447 ± 0.0008 | 3.479 | 17.87 | 8 | 0.022 | -0.0026 ± 0.0010 (-2.7σ) |

