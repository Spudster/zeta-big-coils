# Zeta deficit fit, size = flat, quantity = B

Inputs: `results\phase2_flat.json`, `results\cue.json`. CUE limit = intercept of the fit B = B∞ + b/N² over N ≥ 6: 2.1942 ± 0.0006.

| first zero | n | N0 | B ± se | deficit |
|---|---|---|---|---|
| 1 | 500,000 | 9.938 | 2.1290 ± 0.0022 | 0.0653 |
| 500,001 | 500,000 | 11.188 | 2.1356 ± 0.0024 | 0.0586 |
| 10,000,000 | 1,000,000 | 13.630 | 2.1430 ± 0.0020 | 0.0513 |
| 30,000,000 | 500,000 | 14.614 | 2.1426 ± 0.0029 | 0.0516 |
| 100,000,000 | 1,000,000 | 15.735 | 2.1471 ± 0.0020 | 0.0471 |
| 300,000,000 | 300,000 | 16.762 | 2.1517 ± 0.0036 | 0.0425 |
| 1,000,000,000 | 300,000 | 17.896 | 2.1555 ± 0.0036 | 0.0387 |
| 10,000,000,000 | 100,000 | 20.077 | 2.1531 ± 0.0062 | 0.0412 |
| 1,000,000,000,000 | 2,000,000 | 24.475 | 2.1642 ± 0.0016 | 0.0300 |
| 10,000,000,000,000 | 2,000,000 | 26.688 | 2.1681 ± 0.0013 | 0.0261 |
| 100,000,000,000,000 | 2,000,000 | 28.907 | 2.1724 ± 0.0015 | 0.0218 |

3 windows were scanned as tests: those from zero #10¹² (section 6), zero #10¹³ (section 10), zero #10¹⁴ (section 11). The section named is the one of the note that recorded the predictions, each time from fits to the windows below the tested one and before the window there was scanned. So the fits come in that order: the windows below #10¹², the windows below #10¹³, the windows below #10¹⁴, all windows.

### Windows below zero #10¹² (8 windows, N0 = 9.94 to 20.08)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.74** (1σ range 0.65 to 0.82), c = 0.352, χ² = 2.50 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.193 | 9.80 | 7 | 0.2 |
| 1 | 0.685 | 11.43 | 7 | 0.121 |
| 1.5 | 2.349 | 73.63 | 7 | 2.72e-13 |
| 2 | 7.801 | 182.41 | 7 | 6.04e-36 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.876 ± 0.065, b = -2.32 ± 0.77, χ² = 2.45 for 6 dof (p = 0.87)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.86 ± 0.93, b = -135.4 ± 10.2, χ² = 7.14 for 6 dof (p = 0.31)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0347 ± 0.0015 | 0.0278 ± 0.0010 | 0.0069 |
| 10^12 | 24.48 | 0.0319 ± 0.0014 | 0.0239 ± 0.0009 | 0.0080 |
| 10^13 | 26.69 | 0.0296 ± 0.0014 | 0.0208 ± 0.0008 | 0.0088 |
| 10^14 | 28.91 | 0.0275 ± 0.0014 | 0.0182 ± 0.0007 | 0.0094 |
| 10^15 | 31.13 | 0.0258 ± 0.0013 | 0.0160 ± 0.0006 | 0.0098 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1803 ± 0.0047 | 0.510 | 2.64 | 6 | 0.85 | -0.0139 ± 0.0047 (-3.0σ) |
| 2 | 2.1607 ± 0.0024 | 3.188 | 3.69 | 6 | 0.72 | -0.0335 ± 0.0025 (-13.4σ) |

### Windows below zero #10¹², without zeros 1–500k (7 windows, N0 = 11.19 to 20.08)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.72** (1σ range 0.59 to 0.85), c = 0.335, χ² = 2.46 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.189 | 5.18 | 6 | 0.522 |
| 1 | 0.703 | 7.07 | 6 | 0.315 |
| 1.5 | 2.563 | 37.35 | 6 | 1.5e-06 |
| 2 | 9.153 | 93.53 | 6 | 5.59e-18 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.909 ± 0.095, b = -2.80 ± 1.27, χ² = 2.22 for 5 dof (p = 0.82)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.92 ± 1.36, b = -164.2 ± 17.2, χ² = 2.82 for 5 dof (p = 0.73)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0352 ± 0.0018 | 0.0293 ± 0.0012 | 0.0058 |
| 10^12 | 24.48 | 0.0325 ± 0.0018 | 0.0254 ± 0.0011 | 0.0071 |
| 10^13 | 26.69 | 0.0301 ± 0.0018 | 0.0221 ± 0.0010 | 0.0080 |
| 10^14 | 28.91 | 0.0281 ± 0.0018 | 0.0194 ± 0.0009 | 0.0087 |
| 10^15 | 31.13 | 0.0263 ± 0.0018 | 0.0172 ± 0.0008 | 0.0091 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1801 ± 0.0067 | 0.507 | 2.64 | 5 | 0.76 | -0.0141 ± 0.0067 (-2.1σ) |
| 2 | 2.1617 ± 0.0034 | 3.411 | 3.50 | 5 | 0.62 | -0.0325 ± 0.0034 (-9.5σ) |

### Windows below zero #10¹², without the highest of them (7 windows, N0 = 9.94 to 17.90)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.75** (1σ range 0.66 to 0.83), c = 0.360, χ² = 2.33 for 5 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.193 | 9.72 | 6 | 0.137 |
| 1 | 0.684 | 10.21 | 6 | 0.116 |
| 1.5 | 2.344 | 68.40 | 6 | 8.69e-13 |
| 2 | 7.790 | 172.04 | 6 | 1.66e-34 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.869 ± 0.067, b = -2.24 ± 0.79, χ² = 2.15 for 5 dof (p = 0.83)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 19.67 ± 0.94, b = -133.4 ± 10.3, χ² = 5.18 for 5 dof (p = 0.39)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0345 ± 0.0015 | 0.0276 ± 0.0010 | 0.0069 |
| 10^12 | 24.48 | 0.0318 ± 0.0015 | 0.0237 ± 0.0009 | 0.0080 |
| 10^13 | 26.69 | 0.0294 ± 0.0014 | 0.0206 ± 0.0008 | 0.0088 |
| 10^14 | 28.91 | 0.0274 ± 0.0014 | 0.0180 ± 0.0007 | 0.0094 |
| 10^15 | 31.13 | 0.0256 ± 0.0014 | 0.0159 ± 0.0006 | 0.0097 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1807 ± 0.0048 | 0.514 | 2.54 | 5 | 0.77 | -0.0135 ± 0.0049 (-2.8σ) |
| 2 | 2.1607 ± 0.0025 | 3.185 | 3.68 | 5 | 0.6 | -0.0335 ± 0.0026 (-13.0σ) |

### Windows below zero #10¹³ (9 windows, N0 = 9.94 to 24.48)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.83** (1σ range 0.77 to 0.89), c = 0.442, χ² = 4.49 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.187 | 36.81 | 8 | 1.25e-05 |
| 1 | 0.688 | 12.55 | 8 | 0.128 |
| 1.5 | 2.367 | 108.08 | 8 | 9.44e-20 |
| 2 | 7.787 | 266.50 | 8 | 5.44e-53 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.838 ± 0.052, b = -1.88 ± 0.62, χ² = 3.34 for 7 dof (p = 0.85)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.03 ± 0.86, b = -148.6 ± 9.4, χ² = 18.55 for 7 dof (p = 0.0097)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0339 ± 0.0012 | 0.0290 ± 0.0009 | 0.0049 |
| 10^12 | 24.48 | 0.0311 ± 0.0012 | 0.0250 ± 0.0008 | 0.0061 |
| 10^13 | 26.69 | 0.0288 ± 0.0011 | 0.0217 ± 0.0007 | 0.0071 |
| 10^14 | 28.91 | 0.0268 ± 0.0011 | 0.0190 ± 0.0006 | 0.0077 |
| 10^15 | 31.13 | 0.0250 ± 0.0011 | 0.0168 ± 0.0006 | 0.0082 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1868 ± 0.0028 | 0.589 | 5.65 | 7 | 0.58 | -0.0074 ± 0.0028 (-2.6σ) |
| 2 | 2.1675 ± 0.0016 | 4.120 | 17.01 | 7 | 0.017 | -0.0268 ± 0.0017 (-15.8σ) |

### Windows below zero #10¹³, without zeros 1–500k (8 windows, N0 = 11.19 to 24.48)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.85** (1σ range 0.78 to 0.93), c = 0.479, χ² = 4.15 for 6 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.182 | 26.70 | 7 | 0.000378 |
| 1 | 0.705 | 7.53 | 7 | 0.376 |
| 1.5 | 2.602 | 62.72 | 7 | 4.31e-11 |
| 2 | 9.243 | 162.93 | 7 | 7.77e-32 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.837 ± 0.066, b = -1.85 ± 0.91, χ² = 3.34 for 6 dof (p = 0.77)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 23.56 ± 1.17, b = -185.0 ± 14.9, χ² = 8.56 for 6 dof (p = 0.2)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0338 ± 0.0013 | 0.0308 ± 0.0011 | 0.0031 |
| 10^12 | 24.48 | 0.0311 ± 0.0013 | 0.0267 ± 0.0010 | 0.0044 |
| 10^13 | 26.69 | 0.0288 ± 0.0013 | 0.0233 ± 0.0009 | 0.0054 |
| 10^14 | 28.91 | 0.0267 ± 0.0013 | 0.0205 ± 0.0008 | 0.0062 |
| 10^15 | 31.13 | 0.0250 ± 0.0012 | 0.0182 ± 0.0007 | 0.0068 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1886 ± 0.0034 | 0.622 | 4.78 | 6 | 0.57 | -0.0057 ± 0.0034 (-1.7σ) |
| 2 | 2.1698 ± 0.0019 | 4.821 | 11.90 | 6 | 0.064 | -0.0244 ± 0.0020 (-12.3σ) |

### Windows below zero #10¹⁴ (10 windows, N0 = 9.94 to 26.69)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.89** (1σ range 0.84 to 0.94), c = 0.515, χ² = 7.33 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.180 | 79.33 | 9 | 2.2e-13 |
| 1 | 0.688 | 12.55 | 9 | 0.184 |
| 1.5 | 2.374 | 133.84 | 9 | 1.92e-24 |
| 2 | 7.729 | 335.33 | 9 | 8.17e-67 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.796 ± 0.044, b = -1.38 ± 0.53, χ² = 5.74 for 8 dof (p = 0.68)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.76 ± 0.81, b = -156.9 ± 8.9, χ² = 25.76 for 8 dof (p = 0.0012)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0330 ± 0.0010 | 0.0297 ± 0.0009 | 0.0033 |
| 10^12 | 24.48 | 0.0302 ± 0.0010 | 0.0256 ± 0.0008 | 0.0046 |
| 10^13 | 26.69 | 0.0279 ± 0.0010 | 0.0223 ± 0.0007 | 0.0056 |
| 10^14 | 28.91 | 0.0259 ± 0.0009 | 0.0195 ± 0.0006 | 0.0063 |
| 10^15 | 31.13 | 0.0241 ± 0.0009 | 0.0172 ± 0.0006 | 0.0069 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1901 ± 0.0020 | 0.630 | 8.67 | 8 | 0.37 | -0.0041 ± 0.0021 (-2.0σ) |
| 2 | 2.1712 ± 0.0012 | 4.648 | 29.19 | 8 | 0.00029 | -0.0230 ± 0.0013 (-17.5σ) |

### Windows below zero #10¹⁴, without zeros 1–500k (9 windows, N0 = 11.19 to 26.69)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.93** (1σ range 0.87 to 0.99), c = 0.578, χ² = 6.17 for 7 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.174 | 60.48 | 8 | 3.76e-10 |
| 1 | 0.704 | 7.63 | 8 | 0.47 |
| 1.5 | 2.624 | 81.27 | 8 | 2.71e-14 |
| 2 | 9.258 | 221.42 | 8 | 1.93e-43 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.780 ± 0.053, b = -1.10 ± 0.74, χ² = 5.43 for 7 dof (p = 0.61)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 24.37 ± 1.07, b = -195.4 ± 13.5, χ² = 11.26 for 7 dof (p = 0.13)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0328 ± 0.0011 | 0.0314 ± 0.0010 | 0.0013 |
| 10^12 | 24.48 | 0.0300 ± 0.0011 | 0.0274 ± 0.0009 | 0.0027 |
| 10^13 | 26.69 | 0.0277 ± 0.0010 | 0.0239 ± 0.0008 | 0.0037 |
| 10^14 | 28.91 | 0.0257 ± 0.0010 | 0.0211 ± 0.0007 | 0.0046 |
| 10^15 | 31.13 | 0.0239 ± 0.0010 | 0.0187 ± 0.0007 | 0.0052 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1919 ± 0.0024 | 0.667 | 6.70 | 7 | 0.46 | -0.0024 ± 0.0024 (-1.0σ) |
| 2 | 2.1733 ± 0.0013 | 5.449 | 18.70 | 7 | 0.0092 | -0.0209 ± 0.0015 (-14.2σ) |

### All windows (11 windows, N0 = 9.94 to 28.91)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.94** (1σ range 0.90 to 0.98), c = 0.584, χ² = 12.77 for 9 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.175 | 126.63 | 10 | 2.27e-22 |
| 1 | 0.686 | 14.72 | 10 | 0.143 |
| 1.5 | 2.373 | 140.58 | 10 | 3.2e-25 |
| 2 | 7.683 | 360.14 | 10 | 2.8e-71 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.757 ± 0.041, b = -0.91 ± 0.49, χ² = 11.27 for 9 dof (p = 0.26)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 21.92 ± 0.80, b = -158.9 ± 8.7, χ² = 26.82 for 9 dof (p = 0.0015)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0321 ± 0.0010 | 0.0298 ± 0.0009 | 0.0023 |
| 10^12 | 24.48 | 0.0294 ± 0.0009 | 0.0258 ± 0.0008 | 0.0036 |
| 10^13 | 26.69 | 0.0271 ± 0.0009 | 0.0224 ± 0.0007 | 0.0047 |
| 10^14 | 28.91 | 0.0251 ± 0.0009 | 0.0197 ± 0.0006 | 0.0054 |
| 10^15 | 31.13 | 0.0234 ± 0.0008 | 0.0174 ± 0.0005 | 0.0060 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1925 ± 0.0017 | 0.662 | 13.82 | 9 | 0.13 | -0.0017 ± 0.0018 (-0.9σ) |
| 2 | 2.1736 ± 0.0010 | 4.998 | 43.91 | 9 | 1.5e-06 | -0.0207 ± 0.0012 (-17.8σ) |

### All windows, without zeros 1–500k (10 windows, N0 = 11.19 to 28.91)

Free α, CUE limit fixed at 2.1942 ± 0.0006 (correlated): **α = 0.99** (1σ range 0.93 to 1.04), c = 0.675, χ² = 10.48 for 8 dof

| fixed α | c | χ² | dof | p-value (approx.) |
|---|---|---|---|---|
| 0.5 | 0.168 | 99.24 | 9 | 2.24e-17 |
| 1 | 0.701 | 10.55 | 9 | 0.308 |
| 1.5 | 2.629 | 85.59 | 9 | 1.24e-14 |
| 2 | 9.235 | 242.99 | 9 | 3.01e-47 |

1/N0 plus a 1/N0² correction, d = a/N0 + b/N0² (CUE limit fixed): a = 0.730 ± 0.048, b = -0.42 ± 0.67, χ² = 10.15 for 8 dof (p = 0.25)

1/N0² plus a 1/N0³ correction, d = a/N0² + b/N0³ (CUE limit fixed): a = 24.45 ± 1.02, b = -196.4 ± 12.9, χ² = 11.33 for 8 dof (p = 0.18)

Extrapolated deficit under each two-term form:

| at zero number | N0 | 1/N0 + 1/N0² form | 1/N0² + 1/N0³ form | difference |
|---|---|---|---|---|
| 10^11 | 22.27 | 0.0319 ± 0.0010 | 0.0315 ± 0.0010 | 0.0004 |
| 10^12 | 24.48 | 0.0291 ± 0.0010 | 0.0274 ± 0.0009 | 0.0017 |
| 10^13 | 26.69 | 0.0267 ± 0.0010 | 0.0240 ± 0.0008 | 0.0028 |
| 10^14 | 28.91 | 0.0247 ± 0.0009 | 0.0211 ± 0.0007 | 0.0036 |
| 10^15 | 31.13 | 0.0230 ± 0.0009 | 0.0187 ± 0.0006 | 0.0043 |

Zeta limit fitted freely (no CUE input), B = B_lim − c / N0^α:

| fixed α | B_lim | c | χ² | dof | p-value (approx.) | B_lim − CUE limit |
|---|---|---|---|---|---|---|
| 1 | 2.1944 ± 0.0020 | 0.704 | 10.54 | 8 | 0.23 | +0.0002 ± 0.0021 (+0.1σ) |
| 2 | 2.1756 ± 0.0011 | 5.880 | 28.43 | 8 | 0.0004 | -0.0186 ± 0.0013 (-14.6σ) |

