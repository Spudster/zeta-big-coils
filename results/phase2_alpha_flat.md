# Zeta deficit fit, size = flat, quantity = B

Inputs: `results\phase2_flat.json`, `results\cue.json`. CUE limit = intercept of the fit B = B∞ + b/N² over N ≥ 12: 2.1935 ± 0.0007.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 2.1290 ± 0.0022 | 0.0646 |
| 500,001 | 500,000 | 11.188 | 2.1356 ± 0.0024 | 0.0579 |
| 10,000,000 | 1,000,000 | 13.630 | 2.1430 ± 0.0020 | 0.0506 |
| 30,000,000 | 500,000 | 14.614 | 2.1426 ± 0.0029 | 0.0510 |
| 100,000,000 | 1,000,000 | 15.735 | 2.1471 ± 0.0020 | 0.0464 |
| 300,000,000 | 300,000 | 16.762 | 2.1517 ± 0.0036 | 0.0418 |
| 1,000,000,000 | 300,000 | 17.896 | 2.1555 ± 0.0036 | 0.0381 |
| 10,000,000,000 | 100,000 | 20.077 | 2.1531 ± 0.0062 | 0.0405 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 2.1642 ± 0.0016 | 0.0293 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 2.1681 ± 0.0013 | 0.0255 |
| 100,000,000,000,000 | 2,000,000 | 28.907 | 2.1724 ± 0.0015 | 0.0211 |

3 windows were scanned as tests: those from zero #10¹² (section 6), zero #10¹³ (section 10), zero #10¹⁴ (section 11). The section named is the one of the note that recorded the predictions, each time from fits to the windows below the tested one and before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, the windows below #10¹⁴, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 0.75** (1σ range 0.66 to 0.83), c = 0.357, χ² = 2.50 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.190 | 10.20 | 7 | 0.178 |
| 1 | 0.676 | 10.55 | 7 | 0.159 |
| 1.5 | 2.310 | 69.47 | 7 | 1.89e-12 |
| 2 | 7.638 | 172.58 | 7 | 7.17e-34 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.858 ± 0.066, b = -2.21 ± 0.77, χ² = 2.44 for 6 dof (p = 0.87)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.51 ± 0.94, b = -132.6 ± 10.3, χ² = 6.87 for 6 dof (p = 0.33)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0341 ± 0.0015 | 0.0273 ± 0.0010 | 0.0068 |
| 10^12 | 24.48 | 0.0314 ± 0.0015 | 0.0235 ± 0.0009 | 0.0079 |
| 10^13 | 26.69 | 0.0291 ± 0.0014 | 0.0204 ± 0.0008 | 0.0086 |
| 10^14 | 28.91 | 0.0271 ± 0.0014 | 0.0179 ± 0.0007 | 0.0092 |
| 10^15 | 31.13 | 0.0253 ± 0.0013 | 0.0157 ± 0.0006 | 0.0096 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1803 ± 0.0047 | 0.510 | 2.64 | 6 | 0.85 | -0.0133 ± 0.0047 (-2.8σ) |
| 2 | 2.1607 ± 0.0024 | 3.188 | 3.69 | 6 | 0.72 | -0.0328 ± 0.0025 (-13.0σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 0.73** (1σ range 0.59 to 0.86), c = 0.339, χ² = 2.46 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.186 | 5.35 | 6 | 0.5 |
| 1 | 0.693 | 6.64 | 6 | 0.356 |
| 1.5 | 2.523 | 35.43 | 6 | 3.55e-06 |
| 2 | 8.986 | 89.07 | 6 | 4.73e-17 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.890 ± 0.096, b = -2.67 ± 1.27, χ² = 2.23 for 5 dof (p = 0.82)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.54 ± 1.37, b = -160.8 ± 17.3, χ² = 2.74 for 5 dof (p = 0.74)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0346 ± 0.0018 | 0.0289 ± 0.0012 | 0.0057 |
| 10^12 | 24.48 | 0.0319 ± 0.0019 | 0.0250 ± 0.0011 | 0.0069 |
| 10^13 | 26.69 | 0.0296 ± 0.0019 | 0.0218 ± 0.0010 | 0.0078 |
| 10^14 | 28.91 | 0.0276 ± 0.0018 | 0.0191 ± 0.0009 | 0.0085 |
| 10^15 | 31.13 | 0.0258 ± 0.0018 | 0.0169 ± 0.0009 | 0.0089 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1801 ± 0.0067 | 0.507 | 2.64 | 5 | 0.76 | -0.0134 ± 0.0067 (-2.0σ) |
| 2 | 2.1617 ± 0.0034 | 3.411 | 3.50 | 5 | 0.62 | -0.0318 ± 0.0034 (-9.3σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 0.76** (1σ range 0.66 to 0.85), c = 0.365, χ² = 2.34 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.190 | 10.11 | 6 | 0.12 |
| 1 | 0.675 | 9.42 | 6 | 0.151 |
| 1.5 | 2.306 | 64.58 | 6 | 5.26e-12 |
| 2 | 7.632 | 162.93 | 6 | 1.42e-32 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.851 ± 0.067, b = -2.13 ± 0.79, χ² = 2.17 for 5 dof (p = 0.83)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.33 ± 0.95, b = -130.6 ± 10.4, χ² = 4.99 for 5 dof (p = 0.42)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0339 ± 0.0015 | 0.0272 ± 0.0010 | 0.0068 |
| 10^12 | 24.48 | 0.0312 ± 0.0015 | 0.0234 ± 0.0009 | 0.0079 |
| 10^13 | 26.69 | 0.0289 ± 0.0015 | 0.0203 ± 0.0008 | 0.0086 |
| 10^14 | 28.91 | 0.0269 ± 0.0014 | 0.0177 ± 0.0007 | 0.0092 |
| 10^15 | 31.13 | 0.0252 ± 0.0014 | 0.0156 ± 0.0006 | 0.0095 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1807 ± 0.0048 | 0.514 | 2.54 | 5 | 0.77 | -0.0128 ± 0.0049 (-2.6σ) |
| 2 | 2.1607 ± 0.0025 | 3.185 | 3.68 | 5 | 0.6 | -0.0328 ± 0.0026 (-12.6σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 0.84** (1σ range 0.78 to 0.90), c = 0.450, χ² = 4.57 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.185 | 38.22 | 8 | 6.86e-06 |
| 1 | 0.677 | 11.26 | 8 | 0.187 |
| 1.5 | 2.318 | 99.56 | 8 | 5.26e-18 |
| 2 | 7.577 | 246.22 | 8 | 1.09e-48 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.818 ± 0.053, b = -1.74 ± 0.62, χ² = 3.47 for 7 dof (p = 0.84)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 20.58 ± 0.88, b = -144.8 ± 9.6, χ² = 17.04 for 7 dof (p = 0.017)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0332 ± 0.0012 | 0.0284 ± 0.0009 | 0.0048 |
| 10^12 | 24.48 | 0.0305 ± 0.0012 | 0.0245 ± 0.0008 | 0.0060 |
| 10^13 | 26.69 | 0.0282 ± 0.0012 | 0.0213 ± 0.0007 | 0.0069 |
| 10^14 | 28.91 | 0.0262 ± 0.0011 | 0.0186 ± 0.0007 | 0.0076 |
| 10^15 | 31.13 | 0.0245 ± 0.0011 | 0.0164 ± 0.0006 | 0.0080 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1868 ± 0.0028 | 0.589 | 5.65 | 7 | 0.58 | -0.0067 ± 0.0028 (-2.4σ) |
| 2 | 2.1675 ± 0.0016 | 4.120 | 17.01 | 7 | 0.017 | -0.0261 ± 0.0017 (-15.1σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 0.87** (1σ range 0.79 to 0.95), c = 0.490, χ² = 4.21 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.179 | 27.69 | 7 | 0.000251 |
| 1 | 0.695 | 6.89 | 7 | 0.441 |
| 1.5 | 2.551 | 57.83 | 7 | 4.08e-10 |
| 2 | 9.016 | 151.17 | 7 | 2.3e-29 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.815 ± 0.067, b = -1.68 ± 0.91, χ² = 3.47 for 6 dof (p = 0.75)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 23.05 ± 1.19, b = -180.1 ± 15.0, χ² = 7.79 for 6 dof (p = 0.25)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0332 ± 0.0013 | 0.0302 ± 0.0011 | 0.0030 |
| 10^12 | 24.48 | 0.0305 ± 0.0013 | 0.0262 ± 0.0010 | 0.0043 |
| 10^13 | 26.69 | 0.0282 ± 0.0013 | 0.0229 ± 0.0009 | 0.0053 |
| 10^14 | 28.91 | 0.0262 ± 0.0013 | 0.0201 ± 0.0008 | 0.0060 |
| 10^15 | 31.13 | 0.0244 ± 0.0013 | 0.0178 ± 0.0007 | 0.0066 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1886 ± 0.0034 | 0.622 | 4.78 | 6 | 0.57 | -0.0050 ± 0.0034 (-1.4σ) |
| 2 | 2.1698 ± 0.0019 | 4.821 | 11.90 | 6 | 0.064 | -0.0237 ± 0.0020 (-11.8σ) |

### Windows below zero #10¹⁴ (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 0.90** (1σ range 0.85 to 0.95), c = 0.526, χ² = 7.50 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.178 | 81.92 | 9 | 6.72e-14 |
| 1 | 0.677 | 11.31 | 9 | 0.255 |
| 1.5 | 2.316 | 120.41 | 9 | 1.1e-21 |
| 2 | 7.481 | 302.28 | 9 | 8.58e-60 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.774 ± 0.045, b = -1.22 ± 0.53, χ² = 6.08 for 8 dof (p = 0.64)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.20 ± 0.84, b = -152.0 ± 9.1, χ² = 23.08 for 8 dof (p = 0.0033)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0323 ± 0.0011 | 0.0290 ± 0.0009 | 0.0033 |
| 10^12 | 24.48 | 0.0296 ± 0.0010 | 0.0250 ± 0.0008 | 0.0046 |
| 10^13 | 26.69 | 0.0273 ± 0.0010 | 0.0218 ± 0.0007 | 0.0055 |
| 10^14 | 28.91 | 0.0253 ± 0.0010 | 0.0191 ± 0.0006 | 0.0062 |
| 10^15 | 31.13 | 0.0236 ± 0.0009 | 0.0168 ± 0.0006 | 0.0068 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1901 ± 0.0020 | 0.630 | 8.67 | 8 | 0.37 | -0.0034 ± 0.0021 (-1.6σ) |
| 2 | 2.1712 ± 0.0012 | 4.648 | 29.19 | 8 | 0.00029 | -0.0223 ± 0.0014 (-16.5σ) |

### Windows below zero #10¹⁴, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 0.94** (1σ range 0.88 to 1.00), c = 0.593, χ² = 6.30 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.172 | 62.46 | 8 | 1.53e-10 |
| 1 | 0.693 | 7.16 | 8 | 0.52 |
| 1.5 | 2.564 | 73.08 | 8 | 1.19e-12 |
| 2 | 8.977 | 200.28 | 8 | 5.57e-39 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.756 ± 0.054, b = -0.90 ± 0.74, χ² = 5.69 for 7 dof (p = 0.58)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 23.75 ± 1.09, b = -189.2 ± 13.7, χ² = 9.96 for 7 dof (p = 0.19)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0321 ± 0.0011 | 0.0308 ± 0.0010 | 0.0014 |
| 10^12 | 24.48 | 0.0294 ± 0.0011 | 0.0267 ± 0.0009 | 0.0026 |
| 10^13 | 26.69 | 0.0271 ± 0.0011 | 0.0234 ± 0.0008 | 0.0037 |
| 10^14 | 28.91 | 0.0251 ± 0.0011 | 0.0206 ± 0.0008 | 0.0045 |
| 10^15 | 31.13 | 0.0233 ± 0.0010 | 0.0182 ± 0.0007 | 0.0051 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1919 ± 0.0024 | 0.667 | 6.70 | 7 | 0.46 | -0.0017 ± 0.0025 (-0.7σ) |
| 2 | 2.1733 ± 0.0013 | 5.449 | 18.70 | 7 | 0.0092 | -0.0202 ± 0.0015 (-13.5σ) |

### All windows (11 windows, N0 = 9.94 to 28.91)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 0.95** (1σ range 0.91 to 1.00), c = 0.599, χ² = 13.08 for 9 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.174 | 130.10 | 10 | 4.46e-23 |
| 1 | 0.676 | 14.13 | 10 | 0.167 |
| 1.5 | 2.313 | 124.86 | 10 | 5.21e-22 |
| 2 | 7.422 | 319.90 | 10 | 9.59e-63 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.735 ± 0.042, b = -0.74 ± 0.50, χ² = 11.89 for 9 dof (p = 0.22)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.32 ± 0.83, b = -153.5 ± 8.9, χ² = 23.74 for 9 dof (p = 0.0047)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0315 ± 0.0010 | 0.0291 ± 0.0009 | 0.0024 |
| 10^12 | 24.48 | 0.0288 ± 0.0010 | 0.0251 ± 0.0008 | 0.0036 |
| 10^13 | 26.69 | 0.0265 ± 0.0009 | 0.0219 ± 0.0007 | 0.0046 |
| 10^14 | 28.91 | 0.0245 ± 0.0009 | 0.0192 ± 0.0006 | 0.0054 |
| 10^15 | 31.13 | 0.0228 ± 0.0009 | 0.0169 ± 0.0006 | 0.0059 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1925 ± 0.0017 | 0.662 | 13.82 | 9 | 0.13 | -0.0010 ± 0.0018 (-0.6σ) |
| 2 | 2.1736 ± 0.0010 | 4.998 | 43.91 | 9 | 1.5e-06 | -0.0200 ± 0.0012 (-16.6σ) |

### All windows, without zeros 1–500k (10 windows, N0 = 11.19 to 28.91)

Free α, CUE limit fixed at 2.1935 ± 0.0007 (correlated): **α = 1.00** (1σ range 0.95 to 1.06), c = 0.696, χ² = 10.70 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.167 | 102.03 | 9 | 6.12e-18 |
| 1 | 0.690 | 10.70 | 9 | 0.297 |
| 1.5 | 2.565 | 75.95 | 9 | 1.03e-12 |
| 2 | 8.931 | 216.34 | 9 | 1.23e-41 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.705 ± 0.049, b = -0.22 ± 0.68, χ² = 10.60 for 8 dof (p = 0.23)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 23.78 ± 1.06, b = -189.6 ± 13.2, χ² = 9.97 for 8 dof (p = 0.27)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0312 ± 0.0010 | 0.0308 ± 0.0010 | 0.0005 |
| 10^12 | 24.48 | 0.0285 ± 0.0010 | 0.0268 ± 0.0009 | 0.0017 |
| 10^13 | 26.69 | 0.0261 ± 0.0010 | 0.0234 ± 0.0008 | 0.0027 |
| 10^14 | 28.91 | 0.0241 ± 0.0010 | 0.0206 ± 0.0007 | 0.0035 |
| 10^15 | 31.13 | 0.0224 ± 0.0010 | 0.0182 ± 0.0007 | 0.0042 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1944 ± 0.0020 | 0.704 | 10.54 | 8 | 0.23 | +0.0008 ± 0.0021 (+0.4σ) |
| 2 | 2.1756 ± 0.0011 | 5.880 | 28.43 | 8 | 0.0004 | -0.0179 ± 0.0013 (-13.7σ) |

