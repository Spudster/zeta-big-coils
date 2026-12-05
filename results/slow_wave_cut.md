# Slow waves that random matrices have and zeta cannot have

For each window, every wave slower than 0.98 × log 2 / N₀ cycles per zero (just below the prime-2 wave, zeta's slowest; N₀ taken at the top of the window) is removed from the CUE eigenangles (matrix size 256, 1,024,000 coils). The same filter applied to zeta is the check: it should change nothing. Coil sizes are rebuilt from the 64 nearest points on each side (see `analysis/slow_wave_cut.py`).

**The cut on the CUE side.** A matrix of size 256 has waves only at the frequencies k/256, so only a whole number m of them can be removed. Removing the m slowest stands for a cut at (m + ½)/256. CUE's B is measured for every m needed (table at the end), and its value at a window's cut is interpolated linearly in (cut)² between the two neighbouring m.

## B from rebuilt flat length

Plain CUE: 2.1953 ± 0.0025.

| window | N₀ | cut, cycles per zero | zeta | zeta after the same cut (check) | CUE without the slow waves | shortfall | part due to the slow waves | share | remainder |
|---|---|---|---|---|---|---|---|---|---|
| zeros 1–500k | 9.96 | 0.0627 | 2.1297 ± 0.0024 | 2.1297 | 2.1640 ± 0.0024 | 0.0657 | 0.0313 ± 0.0013 | 48% | 0.0343 ± 0.0034 |
| zeros 500k–1M | 11.19 | 0.0593 | 2.1345 ± 0.0025 | 2.1339 | 2.1675 ± 0.0025 | 0.0608 | 0.0278 ± 0.0012 | 46% | 0.0330 ± 0.0035 |
| from #10⁷ | 13.63 | 0.0497 | 2.1435 ± 0.0019 | 2.1435 | 2.1758 ± 0.0024 | 0.0518 | 0.0196 ± 0.0013 | 38% | 0.0323 ± 0.0031 |
| from #3×10⁷ | 14.61 | 0.0465 | 2.1411 ± 0.0029 | 2.1406 | 2.1779 ± 0.0023 | 0.0543 | 0.0175 ± 0.0012 | 32% | 0.0368 ± 0.0037 |
| from #10⁸ | 15.74 | 0.0432 | 2.1482 ± 0.0020 | 2.1481 | 2.1802 ± 0.0023 | 0.0472 | 0.0151 ± 0.0010 | 32% | 0.0321 ± 0.0031 |
| from #3×10⁸ | 16.76 | 0.0405 | 2.1529 ± 0.0034 | 2.1528 | 2.1822 ± 0.0024 | 0.0424 | 0.0131 ± 0.0010 | 31% | 0.0293 ± 0.0042 |
| from #10⁹ | 17.90 | 0.0380 | 2.1545 ± 0.0037 | 2.1548 | 2.1840 ± 0.0024 | 0.0408 | 0.0113 ± 0.0009 | 28% | 0.0295 ± 0.0044 |
| from #10¹⁰ | 20.08 | 0.0338 | 2.1542 ± 0.0069 | 2.1539 | 2.1872 ± 0.0024 | 0.0412 | 0.0081 ± 0.0010 | 20% | 0.0330 ± 0.0073 |
| from #10¹² | 24.48 | 0.0278 | 2.1637 ± 0.0015 | 2.1637 | 2.1888 ± 0.0024 | 0.0316 | 0.0065 ± 0.0008 | 21% | 0.0250 ± 0.0029 |
| from #10¹³ | 26.69 | 0.0255 | 2.1686 ± 0.0015 | 2.1686 | 2.1891 ± 0.0023 | 0.0267 | 0.0063 ± 0.0008 | 24% | 0.0204 ± 0.0028 |
| from #10¹⁴ | 28.91 | 0.0235 | 2.1752 ± 0.0015 | 2.1752 | 2.1903 ± 0.0023 | 0.0201 | 0.0050 ± 0.0008 | 25% | 0.0151 ± 0.0028 |

- **Check:** the same cut changes zeta's B by at most 0.0006 in any window.
- **Error of the slow-wave part:** that of a paired difference, since plain and cut CUE are the same matrices.
- **How it scales:** over the 12 measured numbers of removed waves (table at the end) the part is close to 7.92 × (cut)², with a largest deviation of 0.0012. With the cut at 0.98 × log 2 / N₀ that is 3.66 / N₀², N₀ being taken at the top of the window.
- **Against the mean N₀ of each window** (the one used in the fits of the shortfall): the 11 parts above are close to 3.42 / N₀², with a largest deviation of 0.0031. The two coefficients differ because the lowest window is wide.

## B from rebuilt reach

Plain CUE: 2.2773 ± 0.0027.

| window | N₀ | cut, cycles per zero | zeta | zeta after the same cut (check) | CUE without the slow waves | shortfall | part due to the slow waves | share | remainder |
|---|---|---|---|---|---|---|---|---|---|
| zeros 1–500k | 9.96 | 0.0627 | 2.2070 ± 0.0024 | 2.2068 | 2.2357 ± 0.0025 | 0.0703 | 0.0416 ± 0.0015 | 59% | 0.0287 ± 0.0034 |
| zeros 500k–1M | 11.19 | 0.0593 | 2.2106 ± 0.0026 | 2.2101 | 2.2402 ± 0.0026 | 0.0667 | 0.0371 ± 0.0015 | 56% | 0.0296 ± 0.0036 |
| from #10⁷ | 13.63 | 0.0497 | 2.2201 ± 0.0020 | 2.2203 | 2.2520 ± 0.0026 | 0.0572 | 0.0253 ± 0.0013 | 44% | 0.0319 ± 0.0033 |
| from #3×10⁷ | 14.61 | 0.0465 | 2.2173 ± 0.0029 | 2.2172 | 2.2553 ± 0.0025 | 0.0600 | 0.0220 ± 0.0013 | 37% | 0.0380 ± 0.0039 |
| from #10⁸ | 15.74 | 0.0432 | 2.2253 ± 0.0021 | 2.2255 | 2.2584 ± 0.0024 | 0.0520 | 0.0189 ± 0.0012 | 36% | 0.0331 ± 0.0032 |
| from #3×10⁸ | 16.76 | 0.0405 | 2.2299 ± 0.0036 | 2.2296 | 2.2610 ± 0.0024 | 0.0474 | 0.0163 ± 0.0011 | 34% | 0.0311 ± 0.0043 |
| from #10⁹ | 17.90 | 0.0380 | 2.2306 ± 0.0040 | 2.2305 | 2.2643 ± 0.0025 | 0.0467 | 0.0130 ± 0.0010 | 28% | 0.0337 ± 0.0047 |
| from #10¹⁰ | 20.08 | 0.0338 | 2.2264 ± 0.0075 | 2.2260 | 2.2671 ± 0.0023 | 0.0509 | 0.0102 ± 0.0012 | 20% | 0.0407 ± 0.0079 |
| from #10¹² | 24.48 | 0.0278 | 2.2416 ± 0.0016 | 2.2417 | 2.2701 ± 0.0024 | 0.0356 | 0.0071 ± 0.0011 | 20% | 0.0285 ± 0.0029 |
| from #10¹³ | 26.69 | 0.0255 | 2.2473 ± 0.0016 | 2.2471 | 2.2718 ± 0.0024 | 0.0300 | 0.0055 ± 0.0012 | 18% | 0.0245 ± 0.0029 |
| from #10¹⁴ | 28.91 | 0.0235 | 2.2561 ± 0.0016 | 2.2561 | 2.2726 ± 0.0025 | 0.0211 | 0.0047 ± 0.0010 | 22% | 0.0164 ± 0.0030 |

- **Check:** the same cut changes zeta's B by at most 0.0005 in any window.
- **Error of the slow-wave part:** that of a paired difference, since plain and cut CUE are the same matrices.
- **How it scales:** over the 12 measured numbers of removed waves (table at the end) the part is close to 10.36 × (cut)², with a largest deviation of 0.0023. With the cut at 0.98 × log 2 / N₀ that is 4.78 / N₀², N₀ being taken at the top of the window.
- **Against the mean N₀ of each window** (the one used in the fits of the shortfall): the 11 parts above are close to 4.41 / N₀², with a largest deviation of 0.0029. The two coefficients differ because the lowest window is wide.

## B from the gaps

Plain CUE: 1.8453 ± 0.0019.

| window | N₀ | cut, cycles per zero | zeta | zeta after the same cut (check) | CUE without the slow waves | shortfall | part due to the slow waves | share | remainder |
|---|---|---|---|---|---|---|---|---|---|
| zeros 1–500k | 9.96 | 0.0627 | 1.8190 ± 0.0017 | 1.8189 | 1.8441 ± 0.0019 | 0.0263 | 0.0012 ± 0.0004 | 5% | 0.0251 ± 0.0026 |
| zeros 500k–1M | 11.19 | 0.0593 | 1.8213 ± 0.0017 | 1.8213 | 1.8443 ± 0.0019 | 0.0240 | 0.0011 ± 0.0004 | 4% | 0.0230 ± 0.0025 |
| from #10⁷ | 13.63 | 0.0497 | 1.8245 ± 0.0014 | 1.8245 | 1.8447 ± 0.0019 | 0.0208 | 0.0006 ± 0.0003 | 3% | 0.0203 ± 0.0023 |
| from #3×10⁷ | 14.61 | 0.0465 | 1.8251 ± 0.0021 | 1.8250 | 1.8451 ± 0.0019 | 0.0202 | 0.0003 ± 0.0003 | 1% | 0.0199 ± 0.0029 |
| from #10⁸ | 15.74 | 0.0432 | 1.8277 ± 0.0015 | 1.8277 | 1.8452 ± 0.0019 | 0.0176 | 0.0001 ± 0.0003 | 0% | 0.0175 ± 0.0024 |
| from #3×10⁸ | 16.76 | 0.0405 | 1.8316 ± 0.0027 | 1.8316 | 1.8453 ± 0.0019 | 0.0137 | -0.0000 ± 0.0002 | -0% | 0.0137 ± 0.0033 |
| from #10⁹ | 17.90 | 0.0380 | 1.8359 ± 0.0025 | 1.8360 | 1.8451 ± 0.0019 | 0.0094 | 0.0002 ± 0.0002 | 2% | 0.0092 ± 0.0031 |
| from #10¹⁰ | 20.08 | 0.0338 | 1.8377 ± 0.0051 | 1.8377 | 1.8451 ± 0.0019 | 0.0076 | 0.0002 ± 0.0002 | 3% | 0.0073 ± 0.0055 |
| from #10¹² | 24.48 | 0.0278 | 1.8380 ± 0.0011 | 1.8380 | 1.8456 ± 0.0019 | 0.0073 | -0.0003 ± 0.0002 | -4% | 0.0076 ± 0.0022 |
| from #10¹³ | 26.69 | 0.0255 | 1.8403 ± 0.0011 | 1.8403 | 1.8456 ± 0.0019 | 0.0050 | -0.0003 ± 0.0002 | -5% | 0.0053 ± 0.0022 |
| from #10¹⁴ | 28.91 | 0.0235 | 1.8425 ± 0.0011 | 1.8425 | 1.8455 ± 0.0019 | 0.0028 | -0.0001 ± 0.0001 | -5% | 0.0029 ± 0.0022 |

- **Check:** the same cut changes zeta's B by at most 0.0001 in any window.
- **Error of the slow-wave part:** that of a paired difference, since plain and cut CUE are the same matrices.
- **How it scales:** over the 12 measured numbers of removed waves (table at the end) the part is close to 0.28 × (cut)², with a largest deviation of 0.0005. With the cut at 0.98 × log 2 / N₀ that is 0.13 / N₀², N₀ being taken at the top of the window.
- **Against the mean N₀ of each window** (the one used in the fits of the shortfall): the 11 parts above are close to 0.10 / N₀², with a largest deviation of 0.0004. The two coefficients differ because the lowest window is wide.

## The remainder: does it change with height?

The windows below zero #10¹² are the ones this analysis was first made on. The windows from #10¹² on were scanned afterwards, as tests of what the note predicted (its sections 6, 10 and 11). So the lower windows come first here, then each later window against them, then all windows together.

The errors of the remainder are partly shared between windows (the same CUE sample is used for every cut), so the trend tests below are, if anything, conservative.

### flat length

- **Remainder, weighted mean over the 8 windows below zero #10¹²:** 0.0327 ± 0.0013. A constant fits with χ² = 2.7 for 7 degrees of freedom (probability 0.91).
- **Trend over the 8 windows below zero #10¹²:** fitting remainder ∝ N₀^(−β) gives β = 0.14 ± 0.20. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **The window from #10¹²** (N₀ = 24.48): remainder 0.0250 ± 0.0029. That is -0.0077 ± 0.0021 against the mean of the lower windows (-3.6 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **The window from #10¹³** (N₀ = 26.69): remainder 0.0204 ± 0.0028. That is -0.0123 ± 0.0021 against the mean of the lower windows (-5.8 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **The window from #10¹⁴** (N₀ = 28.91): remainder 0.0151 ± 0.0028. That is -0.0176 ± 0.0021 against the mean of the lower windows (-8.3 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **Remainder, weighted mean over the 9 windows below zero #10¹³:** 0.0314 ± 0.0012. A constant fits with χ² = 8.6 for 8 degrees of freedom (probability 0.37).
- **Trend over the 9 windows below zero #10¹³:** fitting remainder ∝ N₀^(−β) gives β = 0.30 ± 0.14. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **Remainder, weighted mean over the 10 windows below zero #10¹⁴:** 0.0297 ± 0.0011. A constant fits with χ² = 21.8 for 9 degrees of freedom (probability 0.0097).
- **Trend over the 10 windows below zero #10¹⁴:** fitting remainder ∝ N₀^(−β) gives β = 0.42 ± 0.12. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **Remainder, weighted mean over all 11 windows:** 0.0278 ± 0.0010. A constant fits with χ² = 45.4 for 10 degrees of freedom (probability 1.8e-06).
- **Trend over all 11 windows:** fitting remainder ∝ N₀^(−β) gives β = 0.53 ± 0.11. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **The same picture on the true values of B** (`phase2_flat.json`, the 8 windows below zero #10¹²): B plus the slow-wave part of its window should be one number. It is 2.1624 ± 0.0015 (± 0.0009 from zeta and ± 0.0011 from the CUE sample behind the slow-wave parts, taken as shared by all windows), with χ² = 3.7 for 7 degrees of freedom (probability 0.81). That is 0.0312 ± 0.0016 below the CUE limit 2.1935.
- **What this two-part picture predicts higher up** (true B = that number minus the slow-wave part measured for the cut at that height, assuming the remainder stays where it is):
  - zero #10^11 (N₀ = 22.27, cut 0.0305): slow-wave part 0.0070 ± 0.0008, B = 2.1554 ± 0.0015, shortfall 0.0382 ± 0.0016.
  - zero #10^12 (N₀ = 24.48, cut 0.0278): slow-wave part 0.0065 ± 0.0008, B = 2.1558 ± 0.0015, shortfall 0.0377 ± 0.0016.
  - zero #10^13 (N₀ = 26.69, cut 0.0255): slow-wave part 0.0063 ± 0.0008, B = 2.1561 ± 0.0015, shortfall 0.0374 ± 0.0016.
  - zero #10^14 (N₀ = 28.91, cut 0.0235): slow-wave part 0.0050 ± 0.0008, B = 2.1574 ± 0.0015, shortfall 0.0362 ± 0.0016.
- **The window from #10¹² on the true values:** B = 2.1642 ± 0.0016, slow-wave part 0.0065 ± 0.0008, together 2.1708. That is +0.0084 ± 0.0021 against the level of the lower windows (+3.9 standard errors). The remainder there is 0.0227 ± 0.0019, against 0.0312 ± 0.0016 in the lower windows.
- **The window from #10¹³ on the true values:** B = 2.1681 ± 0.0013, slow-wave part 0.0063 ± 0.0008, together 2.1744. That is +0.0120 ± 0.0020 against the level of the lower windows (+6.0 standard errors). The remainder there is 0.0192 ± 0.0017, against 0.0312 ± 0.0016 in the lower windows.
- **The window from #10¹⁴ on the true values:** B = 2.1724 ± 0.0015, slow-wave part 0.0050 ± 0.0008, together 2.1774. That is +0.0150 ± 0.0021 against the level of the lower windows (+7.2 standard errors). The remainder there is 0.0161 ± 0.0018, against 0.0312 ± 0.0016 in the lower windows.
- **One level for the 9 windows below zero #10¹³:** 2.1646 ± 0.0013, with χ² = 25.4 for 8 degrees of freedom (probability 0.0013).
- **One level for the 10 windows below zero #10¹⁴:** 2.1671 ± 0.0012, with χ² = 65.0 for 9 degrees of freedom (probability 1.4e-10).
- **One level for all 11 windows:** 2.1689 ± 0.0011, with χ² = 104.8 for 10 degrees of freedom (probability 6.1e-18).

**The remainder on the true values, window by window (flat length).** Remainder = CUE limit − B − slow-wave part. The last column is what the form a/N₀ + b/N₀² for the whole shortfall, fitted to the 8 windows below zero #10¹² (a = 0.858, b = -2.21), leaves after the slow-wave part of the same window is taken off.

| window | N₀ | shortfall (true B) | slow-wave part | remainder | remainder implied by a/N₀ + b/N₀² |
|---|---|---|---|---|---|
| zeros 1–500k | 9.94 | 0.0646 ± 0.0023 | 0.0313 ± 0.0013 | 0.0332 ± 0.0027 | 0.0327 |
| zeros 500k–1M | 11.19 | 0.0579 ± 0.0025 | 0.0278 ± 0.0012 | 0.0301 ± 0.0028 | 0.0313 |
| from #10⁷ | 13.63 | 0.0506 ± 0.0021 | 0.0196 ± 0.0013 | 0.0310 ± 0.0025 | 0.0315 |
| from #3×10⁷ | 14.61 | 0.0510 ± 0.0030 | 0.0175 ± 0.0012 | 0.0335 ± 0.0032 | 0.0309 |
| from #10⁸ | 15.74 | 0.0464 ± 0.0021 | 0.0151 ± 0.0010 | 0.0313 ± 0.0023 | 0.0306 |
| from #3×10⁸ | 16.76 | 0.0418 ± 0.0036 | 0.0131 ± 0.0010 | 0.0287 ± 0.0038 | 0.0302 |
| from #10⁹ | 17.90 | 0.0381 ± 0.0036 | 0.0113 ± 0.0009 | 0.0268 ± 0.0037 | 0.0298 |
| from #10¹⁰ | 20.08 | 0.0405 ± 0.0062 | 0.0081 ± 0.0010 | 0.0323 ± 0.0063 | 0.0291 |
| from #10¹² | 24.48 | 0.0293 ± 0.0017 | 0.0065 ± 0.0008 | 0.0227 ± 0.0019 | 0.0248 |
| from #10¹³ | 26.69 | 0.0255 ± 0.0015 | 0.0063 ± 0.0008 | 0.0192 ± 0.0017 | 0.0228 |
| from #10¹⁴ | 28.91 | 0.0211 ± 0.0016 | 0.0050 ± 0.0008 | 0.0161 ± 0.0018 | 0.0220 |

### reach

- **Remainder, weighted mean over the 8 windows below zero #10¹²:** 0.0324 ± 0.0014. A constant fits with χ² = 5.2 for 7 degrees of freedom (probability 0.63).
- **Trend over the 8 windows below zero #10¹²:** fitting remainder ∝ N₀^(−β) gives β = -0.35 ± 0.22. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **The window from #10¹²** (N₀ = 24.48): remainder 0.0285 ± 0.0029. That is -0.0039 ± 0.0023 against the mean of the lower windows (-1.7 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **The window from #10¹³** (N₀ = 26.69): remainder 0.0245 ± 0.0029. That is -0.0079 ± 0.0023 against the mean of the lower windows (-3.4 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **The window from #10¹⁴** (N₀ = 28.91): remainder 0.0164 ± 0.0030. That is -0.0160 ± 0.0023 against the mean of the lower windows (-6.9 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **Remainder, weighted mean over the 9 windows below zero #10¹³:** 0.0317 ± 0.0012. A constant fits with χ² = 6.7 for 8 degrees of freedom (probability 0.56).
- **Trend over the 9 windows below zero #10¹³:** fitting remainder ∝ N₀^(−β) gives β = -0.02 ± 0.15. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **Remainder, weighted mean over the 10 windows below zero #10¹⁴:** 0.0306 ± 0.0011. A constant fits with χ² = 11.9 for 9 degrees of freedom (probability 0.22).
- **Trend over the 10 windows below zero #10¹⁴:** fitting remainder ∝ N₀^(−β) gives β = 0.13 ± 0.12. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **Remainder, weighted mean over all 11 windows:** 0.0288 ± 0.0011. A constant fits with χ² = 31.4 for 10 degrees of freedom (probability 0.0005).
- **Trend over all 11 windows:** fitting remainder ∝ N₀^(−β) gives β = 0.26 ± 0.12. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **The same picture on the true values of B** (`phase2_reach.json`, the 8 windows below zero #10¹²): B plus the slow-wave part of its window should be one number. It is 2.2451 ± 0.0016 (± 0.0010 from zeta and ± 0.0013 from the CUE sample behind the slow-wave parts, taken as shared by all windows), with χ² = 6.3 for 7 degrees of freedom (probability 0.5). That is 0.0318 ± 0.0018 below the CUE limit 2.2770.
- **What this two-part picture predicts higher up** (true B = that number minus the slow-wave part measured for the cut at that height, assuming the remainder stays where it is):
  - zero #10^11 (N₀ = 22.27, cut 0.0305): slow-wave part 0.0088 ± 0.0011, B = 2.2364 ± 0.0016, shortfall 0.0406 ± 0.0018.
  - zero #10^12 (N₀ = 24.48, cut 0.0278): slow-wave part 0.0071 ± 0.0011, B = 2.2380 ± 0.0016, shortfall 0.0390 ± 0.0018.
  - zero #10^13 (N₀ = 26.69, cut 0.0255): slow-wave part 0.0055 ± 0.0012, B = 2.2397 ± 0.0016, shortfall 0.0373 ± 0.0018.
  - zero #10^14 (N₀ = 28.91, cut 0.0235): slow-wave part 0.0047 ± 0.0010, B = 2.2404 ± 0.0016, shortfall 0.0365 ± 0.0018.
- **The window from #10¹² on the true values:** B = 2.2430 ± 0.0016, slow-wave part 0.0071 ± 0.0011, together 2.2501. That is +0.0050 ± 0.0023 against the level of the lower windows (+2.1 standard errors). The remainder there is 0.0269 ± 0.0021, against 0.0318 ± 0.0018 in the lower windows.
- **The window from #10¹³ on the true values:** B = 2.2474 ± 0.0015, slow-wave part 0.0055 ± 0.0012, together 2.2529. That is +0.0077 ± 0.0022 against the level of the lower windows (+3.5 standard errors). The remainder there is 0.0241 ± 0.0020, against 0.0318 ± 0.0018 in the lower windows.
- **The window from #10¹⁴ on the true values:** B = 2.2525 ± 0.0016, slow-wave part 0.0047 ± 0.0010, together 2.2573. That is +0.0121 ± 0.0023 against the level of the lower windows (+5.3 standard errors). The remainder there is 0.0197 ± 0.0020, against 0.0318 ± 0.0018 in the lower windows.
- **One level for the 9 windows below zero #10¹³:** 2.2465 ± 0.0015, with χ² = 13.1 for 8 degrees of freedom (probability 0.11).
- **One level for the 10 windows below zero #10¹⁴:** 2.2480 ± 0.0014, with χ² = 27.4 for 9 degrees of freedom (probability 0.0012).
- **One level for all 11 windows:** 2.2497 ± 0.0014, with χ² = 55.5 for 10 degrees of freedom (probability 2.5e-08).

**The remainder on the true values, window by window (reach).** Remainder = CUE limit − B − slow-wave part. The last column is what the form a/N₀ + b/N₀² for the whole shortfall, fitted to the 8 windows below zero #10¹² (a = 1.017, b = -3.11), leaves after the slow-wave part of the same window is taken off.

| window | N₀ | shortfall (true B) | slow-wave part | remainder | remainder implied by a/N₀ + b/N₀² |
|---|---|---|---|---|---|
| zeros 1–500k | 9.94 | 0.0711 ± 0.0025 | 0.0416 ± 0.0015 | 0.0296 ± 0.0029 | 0.0293 |
| zeros 500k–1M | 11.19 | 0.0656 ± 0.0027 | 0.0371 ± 0.0015 | 0.0285 ± 0.0030 | 0.0290 |
| from #10⁷ | 13.63 | 0.0575 ± 0.0022 | 0.0253 ± 0.0013 | 0.0322 ± 0.0026 | 0.0326 |
| from #3×10⁷ | 14.61 | 0.0569 ± 0.0032 | 0.0220 ± 0.0013 | 0.0350 ± 0.0034 | 0.0331 |
| from #10⁸ | 15.74 | 0.0523 ± 0.0023 | 0.0189 ± 0.0012 | 0.0334 ± 0.0026 | 0.0332 |
| from #3×10⁸ | 16.76 | 0.0454 ± 0.0040 | 0.0163 ± 0.0011 | 0.0291 ± 0.0042 | 0.0333 |
| from #10⁹ | 17.90 | 0.0471 ± 0.0039 | 0.0130 ± 0.0010 | 0.0341 ± 0.0041 | 0.0341 |
| from #10¹⁰ | 20.08 | 0.0500 ± 0.0070 | 0.0102 ± 0.0012 | 0.0398 ± 0.0071 | 0.0327 |
| from #10¹² | 24.48 | 0.0340 ± 0.0018 | 0.0071 ± 0.0011 | 0.0269 ± 0.0021 | 0.0292 |
| from #10¹³ | 26.69 | 0.0296 ± 0.0016 | 0.0055 ± 0.0012 | 0.0241 ± 0.0020 | 0.0283 |
| from #10¹⁴ | 28.91 | 0.0244 ± 0.0017 | 0.0047 ± 0.0010 | 0.0197 ± 0.0020 | 0.0268 |

### gaps

- **Remainder, weighted mean over the 8 windows below zero #10¹²:** 0.0187 ± 0.0010. A constant fits with χ² = 25.6 for 7 degrees of freedom (probability 0.00058).
- **Trend over the 8 windows below zero #10¹²:** fitting remainder ∝ N₀^(−β) gives β = 0.97 ± 0.27. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **The window from #10¹²** (N₀ = 24.48): remainder 0.0076 ± 0.0022. That is -0.0112 ± 0.0014 against the mean of the lower windows (-8.2 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **The window from #10¹³** (N₀ = 26.69): remainder 0.0053 ± 0.0022. That is -0.0135 ± 0.0013 against the mean of the lower windows (-10.0 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **The window from #10¹⁴** (N₀ = 28.91): remainder 0.0029 ± 0.0022. That is -0.0158 ± 0.0014 against the mean of the lower windows (-11.6 standard errors). The error of this difference leaves out what the two share, the error of plain CUE, and keeps the errors of zeta and of the slow-wave part.
- **Remainder, weighted mean over the 9 windows below zero #10¹³:** 0.0168 ± 0.0009. A constant fits with χ² = 47.4 for 8 degrees of freedom (probability 1.3e-07).
- **Trend over the 9 windows below zero #10¹³:** fitting remainder ∝ N₀^(−β) gives β = 1.12 ± 0.23. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **Remainder, weighted mean over the 10 windows below zero #10¹⁴:** 0.0151 ± 0.0008. A constant fits with χ² = 71.0 for 9 degrees of freedom (probability 9.7e-12).
- **Trend over the 10 windows below zero #10¹⁴:** fitting remainder ∝ N₀^(−β) gives β = 1.22 ± 0.22. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.
- **Remainder, weighted mean over all 11 windows:** 0.0136 ± 0.0008. A constant fits with χ² = 97.7 for 10 degrees of freedom (probability 1.6e-16).
- **Trend over all 11 windows:** fitting remainder ∝ N₀^(−β) gives β = 1.28 ± 0.21. β = 0 means no change with height; β = 1 would be a 1/N₀ decay.

## CUE with its m slowest waves removed

The measurements behind the interpolation. "Part" is plain CUE minus this row (paired error).

| m | cut = (m + ½)/N | flat: B | flat: part | reach: B | reach: part | gaps: B | gaps: part |
|---|---|---|---|---|---|---|---|
| 5 | 0.0215 | 2.1915 ± 0.0024 | 0.0038 ± 0.0009 | 2.2733 ± 0.0027 | 0.0040 ± 0.0009 | 1.8453 ± 0.0019 | -0.0000 ± 0.0001 |
| 6 | 0.0254 | 2.1891 ± 0.0023 | 0.0063 ± 0.0008 | 2.2718 ± 0.0024 | 0.0054 ± 0.0012 | 1.8456 ± 0.0019 | -0.0003 ± 0.0002 |
| 7 | 0.0293 | 2.1886 ± 0.0025 | 0.0067 ± 0.0008 | 2.2689 ± 0.0024 | 0.0083 ± 0.0012 | 1.8456 ± 0.0019 | -0.0003 ± 0.0002 |
| 8 | 0.0332 | 2.1876 ± 0.0024 | 0.0077 ± 0.0011 | 2.2674 ± 0.0023 | 0.0099 ± 0.0012 | 1.8451 ± 0.0019 | 0.0002 ± 0.0002 |
| 9 | 0.0371 | 2.1846 ± 0.0025 | 0.0107 ± 0.0009 | 2.2653 ± 0.0025 | 0.0120 ± 0.0011 | 1.8450 ± 0.0019 | 0.0003 ± 0.0002 |
| 10 | 0.0410 | 2.1818 ± 0.0024 | 0.0135 ± 0.0010 | 2.2603 ± 0.0024 | 0.0170 ± 0.0012 | 1.8454 ± 0.0019 | -0.0000 ± 0.0002 |
| 11 | 0.0449 | 2.1789 ± 0.0022 | 0.0165 ± 0.0011 | 2.2567 ± 0.0024 | 0.0205 ± 0.0014 | 1.8451 ± 0.0019 | 0.0002 ± 0.0003 |
| 12 | 0.0488 | 2.1762 ± 0.0024 | 0.0191 ± 0.0014 | 2.2530 ± 0.0027 | 0.0243 ± 0.0013 | 1.8449 ± 0.0019 | 0.0004 ± 0.0003 |
| 13 | 0.0527 | 2.1741 ± 0.0025 | 0.0213 ± 0.0011 | 2.2484 ± 0.0025 | 0.0289 ± 0.0015 | 1.8440 ± 0.0019 | 0.0013 ± 0.0004 |
| 14 | 0.0566 | 2.1699 ± 0.0024 | 0.0254 ± 0.0012 | 2.2433 ± 0.0027 | 0.0340 ± 0.0015 | 1.8441 ± 0.0018 | 0.0012 ± 0.0004 |
| 15 | 0.0605 | 2.1662 ± 0.0026 | 0.0291 ± 0.0012 | 2.2386 ± 0.0026 | 0.0387 ± 0.0016 | 1.8443 ± 0.0019 | 0.0010 ± 0.0004 |
| 16 | 0.0645 | 2.1621 ± 0.0024 | 0.0332 ± 0.0014 | 2.2333 ± 0.0025 | 0.0439 ± 0.0016 | 1.8439 ± 0.0020 | 0.0014 ± 0.0004 |

