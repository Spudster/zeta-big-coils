# Big coils of the Riemann zeta function

**How often is a coil of ζ(½+it) larger than both of its neighbours?**

**Carlos Rafael Gomez Viramontes**

Draft 5 · 5 December 2026 · prepared with Claude (Anthropic); see *Contributions* at the end. A shorter version for submission is in `docs/paper.md`.

## Abstract

Between consecutive zeros, ζ(½+it) traces a loop in the complex plane, which we call a coil. Call a coil *big* if it is longer than both of its neighbours, and let B be the average number of other coils between two consecutive big ones. Independent sizes would give exactly 2.

- **Measurement.** From 10.2 million coils in eleven windows between the first zero and zero number 10¹⁴, B rises from 2.129 to 2.172.
- **Benchmark.** For characteristic polynomials of random unitary matrices we measure 2.1935 ± 0.0007. Zeta is below that at every height.
- **Where it sits.** Between 89% and 97% of B − 2 follows from two numbers: how strongly a coil's size is correlated with its neighbour's, and with its next neighbour's. The whole shortfall against random matrices sits in those two correlations.
- **Rate, and a first test of it.** The shortfall shrinks with height N₀ = ln(t/2π). Fits to the eight windows up to zero number 10¹⁰ could not tell apart three descriptions: a 1/N₀ law with a correction, a 1/N₀² law with a large correction, and a 1/N₀² approach to a level below the random-matrix value. We wrote down what each predicts at zero number 10¹² and then scanned 2 million coils there. The measured shortfall is 0.0293 ± 0.0017. The 1/N₀ form predicted 0.0314 ± 0.0015 and is 1.0 standard errors from the measurement. The other two are 3.2 and 3.9 standard errors from it, on opposite sides.
- **A second test.** We repeated the exercise one step higher, this time with the size of the sample fixed in advance. Fitted to nine windows, the 1/N₀ form predicted a shortfall of 0.0282 ± 0.0012 at zero number 10¹³ and the 1/N₀² form 0.0213 ± 0.0007. Two million coils there give 0.0255 ± 0.0015. The 1/N₀ form is 1.6 standard errors from the measurement and the 1/N₀² form 2.8. In both tests the measurement fell between the two forms, nearer the 1/N₀ one.
- **A third test, which went the other way.** One step higher again, at zero number 10¹⁴, the 1/N₀ form fitted to ten windows predicted a shortfall of 0.0253 ± 0.0010 and the 1/N₀² form 0.0191 ± 0.0006. Two million coils there give 0.0211 ± 0.0016. The 1/N₀ form is 2.5 standard errors from the measurement and the 1/N₀² form 1.3. The measurement fell between the two forms a third time, now nearer the 1/N₀² one. So the shortfall closes faster than the fitted 1/N₀ form says and more slowly than the fitted 1/N₀² form says. Fitted to all eleven windows, the 1/N₀ form with a correction still describes the data and the 1/N₀² form does not. The three tests do not settle the rate.
- **A partial explanation.** The zeros of zeta are displaced from even spacing by waves, one for each prime, and none of them is slower than the wave of the prime 2. Random matrices have waves of every length. Removing from random matrices the waves that zeta cannot have accounts for 48% of the shortfall in the lowest window and 20% to 25% in the four highest, with nothing fitted to zeta, and this part falls like 1/N₀². We cannot explain the remainder. It shows no trend between N₀ = 10 and 20, where it is 0.0327 ± 0.0013. It is 0.0250 ± 0.0029 at N₀ = 24.5, 0.0204 ± 0.0028 at N₀ = 26.7 and 0.0151 ± 0.0028 at N₀ = 28.9: it closes too.
- **Controls.** The gaps between zeros, with no size information, show a shortfall of the same kind, and the slow waves do not explain that one. For the gaps the 1/N₀² form predicted the first two test windows. At the third the gap shortfall was smaller than either form had said. For the gaps the random-matrix value can also be calculated, and the calculation (1.8470) confirms the simulation (1.8473 ± 0.0005). Two models that combine random matrices with primes, the hybrid Euler–Hadamard model and one of our own, give no definite prediction for B.
- **A point of method.** A double-precision scan miscounts zeros near zero number 10¹², at the rare pairs of zeros that lie very close together. The three highest windows come from a scan that keeps the phases of the Riemann–Siegel sum exact.

We found no earlier study of this statistic.

## 1. The statistic

Write ζ(½+it) = Z(t)·e^(−iθ(t)), where Z is Hardy's real-valued function and θ is the Riemann–Siegel theta function. Let γ₁ < γ₂ < … be the heights of the zeros on the critical line. As t runs from γₖ to γₖ₊₁, the point ζ(½+it) leaves the origin, draws a loop in the complex plane and comes back to the origin. We call that loop **coil k**.

Each coil gets a size. We use three, plus one control:

- **Flat length:** the length of the loop in the complex plane. This is the main measure.
- **3D length:** the length of the curve (Re ζ, Im ζ, t), which adds the height t as a third coordinate.
- **Reach:** the largest value of |ζ(½+it)| on the coil. This is the quantity Mₙ studied by Hall [H03, H06].
- **Gap** (control, section 7): the distance γₖ₊₁ − γₖ, multiplied by the local density of zeros so that its average is 1.

A coil is **big** if its size is strictly greater than the sizes of both neighbouring coils. There is no threshold: "big" means a local maximum of the sequence of sizes. Let p be the fraction of coils that are big. Our statistic is

**B = the average number of coils that are not big between two consecutive big coils = 1/p − 1.**

Two facts frame everything that follows:

- **Independent sizes give exactly B = 2.** Among three consecutive coils with independent, identically distributed sizes, each is equally likely to be the largest. So p = 1/3 and B = 2. Any departure from 2 measures how the sizes of nearby coils depend on each other.
- **Height is measured by N₀ = ln(t/2π).** Near height t the zeros have density N₀/2π. In the comparison with random matrices, N₀ plays the role of the matrix size [KS].

Nothing here bears on the Riemann hypothesis. The statistic describes zeros on the critical line, which is all the scanner looks for.

## 2. Data and checks

**Windows.** The data are 10.2 million coils in eleven windows, from the first zero to zero number 10¹⁴ (Table 1). The N₀ of a window is the average of ln(t/2π) over its coils. The lowest window is wide in these units: it runs from N₀ ≈ 0.8 to 10.8. The others are narrow.

**The three highest windows are tests.** The first eight windows were analysed first. The predictions of sections 6 and 9 were made from them, and the window from zero #10¹² was scanned afterwards to test those predictions (section 10). The window from zero #10¹³ was scanned after that, to test what the fits to the first nine windows predicted (section 11). The window from zero #10¹⁴ came last, as a test of what the fits to the first ten predicted (section 12). The tables and figures show all eleven windows. Where a fit or an average uses fewer, the text says which.

**The scanner for the first eight windows.** Their coils come from a C# program, ZetaCoils, in the folder `ZetaCoils/` of the repository (https://github.com/Spudster/zeta-big-coils).
- It evaluates Z(t) with the Riemann–Siegel formula and its first correction term, in double precision.
- It finds zeros as sign changes on a grid, with a 40 times finer rescan wherever |Z| dips towards zero without crossing, and refines each zero by bisection.
- It numbers the zeros from a Gram point below each chunk and checks the count at a Gram point above it.
- It samples each coil at 64 equal steps in t.

**Zero positions in the first eight windows.** For 11 zeros in each data file (the first one and ten chosen at random) we compared the scanner's height with `zetazero` from mpmath [MP], which finds the k-th zero independently, at 30-digit precision.
- **From zero #500,001 to #10⁹:** the largest difference in any file is between 3.9×10⁻⁷ and 9.5×10⁻⁷. That is the rounding of the six-decimal data files.
- **At #10¹⁰:** the largest difference is 2.4×10⁻⁶, a few times the rounding.
- **The lowest zeros are less accurate,** because only the first correction term is used. The error is 7.5×10⁻³ at zero #3, about 10⁻⁴ around zeros #100 to #1,000, about 10⁻⁵ around #3,000 to #30,000, and below 10⁻⁶ from zero #100,000 on.
- **In every case the error is under 0.2% of the local spacing between zeros,** and the zero numbers agree. Only the start of the lowest window is affected.

**Count checks.** All six ZetaCoils scans made for this note passed the count check in every chunk. The four older files were made with the same scanner; for them the comparison above confirms the numbering at the sampled zeros.

**Why the three highest windows needed a different scanner.** Near zero #10¹² the terms of the Riemann–Siegel sum have phases t·ln n of about 3×10¹² radians. A double holds such a number to about 5×10⁻⁴, so the Z that ZetaCoils computes there carries rounding noise of about 10⁻³.
- **Where it fails.** Where two zeros lie very close together, |Z| between them can be smaller than that noise, and the scanner then counts zeros that are not there. One example: the zeros #1,000,000,063,819 and #1,000,000,063,820 are 0.011 mean spacings apart, and |Z| reaches only 7×10⁻⁵ between them.
- **How often.** ZetaCoils was run on the first 300,000 coils from zero #10¹², and its count check failed in seven chunks.
- **A short test had not shown it.** An earlier accuracy test of ZetaCoils at this height, on 2,000 coils, had passed (`results/accuracy_1e12.md`). Pairs that close are rare, so a short test did not meet one.

**The precise scan.** The ninth, tenth and eleventh windows come from a second program, `analysis/precise_scan.py`. It uses the same formula with the same correction term, and removes the noise at its source:
- **Exact phases.** It writes t = t₀ + d, where t₀ is a whole number and d is small. It reduces t₀·ln n modulo 2π in integer arithmetic, with the logarithms stored to 120 binary places, so nothing is lost there. It takes θ(t₀) from mpmath at 50 digits. Only the small remaining part, which depends on d, is computed in double precision.
- **A polynomial in each cell.** Within a cell of width 0.5 in t, the main sum is a Taylor polynomial with 30 terms in the offset from the middle of the cell. That makes Z cheap to evaluate on a fine grid (256 points per cell).
- **Zeros** are sign changes on that grid, refined by bisection. Every dip of |Z| without a sign change is examined separately. There were none in the ninth window, one in the tenth and one in the eleventh. Each turned out to be a close pair of zeros.
- **Zero numbers** follow from the smooth counting function: zero number n lies near θ(t)/π = n − 3/2. A missed or doubled zero would shift every later zero by a whole unit. The mean offset of a block of 500 zeros is never larger than 0.0070 in the ninth window, 0.0060 in the tenth and 0.0046 in the eleventh.
- **Coil sizes** are measured as in ZetaCoils, at 64 equal steps in t.

**Checks of the precise scan near zero #10¹²** (`results/precise_scan_1e12.md`):
- **Against mpmath.** At 126 random points in the window, Z agrees with `siegelz` at 30 digits to 1.1×10⁻¹⁰.
- **Against the 30-digit reference of the earlier accuracy test.** 49 zeros agree to 9.8×10⁻¹¹, and the flat lengths of 48 coils to 6.9×10⁻¹⁰.
- **Against ZetaCoils where ZetaCoils works.** The precise scan was run on all 100,000 coils of the window at zero #10¹⁰. Every row agrees, and all 99,998 coils that can be classified come out big or not big as in the ZetaCoils file (`results/precise_scan_check_1e10.md`). So the change of scanner between the eighth and the ninth window does not change what is measured.
- **Against ZetaCoils at zero #10¹².** Of the 300,000 rows that ZetaCoils wrote, 296,203 describe the same coil as the precise scan. The other 3,797 are mislabeled. They form seven stretches, one for each failed chunk. On the rows that agree, "big" by flat length differs for 52 of 296,183 coils.

**Checks of the precise scan near zero #10¹³** (`results/precise_scan_1e13.md`, `results/accuracy_1e13.md`). ZetaCoils was not run at this height, so the checks here are against mpmath alone:
- **Z.** At 120 random points in the window, Z agrees with `siegelz` at 30 digits to 8.6×10⁻¹².
- **Zeros and sizes.** For the first 48 coils of the window, a 30-digit reference was computed with mpmath. The 49 zeros agree with it to 5×10⁻⁷ and the flat lengths and reaches to 5×10⁻⁶. Those are the roundings of the data file, which holds heights to six decimals and sizes to five. All 46 coils that can be classified come out big or not big as in the reference.
- **The zero number.** mpmath's `zetazero` finds zero number 10¹³ within 1.9×10⁻⁴ of the first zero of the scan, where the mean spacing is 0.2354. So the numbering of the window is confirmed independently of the smooth count.

**Checks of the precise scan near zero #10¹⁴** (`results/precise_scan_1e14.md`, `results/accuracy_1e14.md`). ZetaCoils was not run at this height either:
- **Z.** At 120 random points in the window, Z agrees with `siegelz` at 30 digits to 7.0×10⁻¹².
- **The zero count.** In all 20 runs the sign of Z alternates from zero to zero, and the zero numbers agree with the smooth count: the mean offset of a block of 500 zeros is never larger than 0.0046.
- **Zeros and sizes.** For the first 48 coils of the window, a 30-digit reference was computed with mpmath. The 49 zeros agree with it to 5×10⁻⁷ and the flat lengths and reaches to 5×10⁻⁶, the roundings of the data file. All 46 coils that can be classified come out big or not big as in the reference.
- **The zero number.** mpmath's `zetazero` finds zero number 10¹⁴ within 1.3×10⁻³ of the first zero of the scan, where the mean spacing is 0.2174. So the numbering of this window is confirmed independently of the smooth count as well.

The 2 million coils near zero #10¹² took 37 minutes on the PC used here, those near zero #10¹³ took 74 minutes and those near zero #10¹⁴ took 203 minutes. The number of terms in the sum grows like the square root of the height.

**Errors.** Neighbouring coils are correlated, so the standard errors come from a moving-block bootstrap [K]: 300 resamples of blocks of 1,000 consecutive coils. The block size hardly matters: blocks of 500, 1,000 and 5,000 coils give ±0.0019, ±0.0019 and ±0.0020 for the window at #10⁸. An error from 300 resamples is itself uncertain by a few percent. For the three highest windows, sections 10 to 12 check it against the scatter between the 20 runs that make up each window.

**Table 1.** B for zeta in the eleven windows, for the three size measures and for the gaps (± one standard error). The last three windows come from the precise scan.

| First zero | Coils | Height t | N₀ | Flat length | 3D length | Reach | Gap |
|---|---|---|---|---|---|---|---|
| 1 | 500,000 | 14 | 9.94 | 2.1290 ± 0.0022 | 2.1252 ± 0.0023 | 2.2059 ± 0.0024 | 1.8190 ± 0.0016 |
| 500,001 | 500,000 | 3.19×10⁵ | 11.19 | 2.1356 ± 0.0024 | 2.1317 ± 0.0024 | 2.2114 ± 0.0026 | 1.8212 ± 0.0018 |
| 10⁷ | 1,000,000 | 4.99×10⁶ | 13.63 | 2.1430 ± 0.0020 | 2.1399 ± 0.0020 | 2.2195 ± 0.0021 | 1.8245 ± 0.0015 |
| 3×10⁷ | 500,000 | 1.39×10⁷ | 14.61 | 2.1426 ± 0.0029 | 2.1395 ± 0.0029 | 2.2201 ± 0.0031 | 1.8250 ± 0.0020 |
| 10⁸ | 1,000,000 | 4.27×10⁷ | 15.74 | 2.1471 ± 0.0020 | 2.1443 ± 0.0020 | 2.2247 ± 0.0021 | 1.8277 ± 0.0016 |
| 3×10⁸ | 300,000 | 1.20×10⁸ | 16.76 | 2.1517 ± 0.0036 | 2.1487 ± 0.0036 | 2.2316 ± 0.0040 | 1.8307 ± 0.0026 |
| 10⁹ | 300,000 | 3.72×10⁸ | 17.90 | 2.1555 ± 0.0036 | 2.1531 ± 0.0036 | 2.2299 ± 0.0039 | 1.8351 ± 0.0025 |
| 10¹⁰ | 100,000 | 3.29×10⁹ | 20.08 | 2.1531 ± 0.0062 | 2.1507 ± 0.0062 | 2.2269 ± 0.0069 | 1.8376 ± 0.0047 |
| 10¹² | 2,000,000 | 2.68×10¹¹ | 24.48 | 2.1642 ± 0.0016 | 2.1625 ± 0.0016 | 2.2430 ± 0.0016 | 1.8380 ± 0.0010 |
| 10¹³ | 2,000,000 | 2.45×10¹² | 26.69 | 2.1681 ± 0.0013 | 2.1665 ± 0.0013 | 2.2474 ± 0.0015 | 1.8403 ± 0.0011 |
| 10¹⁴ | 2,000,000 | 2.25×10¹³ | 28.91 | 2.1724 ± 0.0015 | 2.1708 ± 0.0015 | 2.2525 ± 0.0016 | 1.8425 ± 0.0011 |

## 3. The random-matrix side

For a Haar-distributed N×N unitary matrix with eigenangles θ₁ < … < θ_N, the characteristic polynomial

Λ(x) = ∏ₖ (1 − e^(i(θₖ − x)))

vanishes exactly at the eigenangles, as ζ(½+it) does at its zeros. A coil is the curve Λ(x) for x between two consecutive eigenangles, going round the circle. Its flat length, its reach and its gap are defined as for zeta; there is no counterpart of the 3D length. This family of matrices is the circular unitary ensemble, CUE.

**Simulation.** We draw the matrices with the QR recipe of Mezzadri [Me] and sample each coil at 48 steps. There are 20 matrix sizes from N = 2 to 96: about 400,000 coils for each of 17 sizes, and about 3 million coils for each of N = 48, 64 and 96. Standard errors come from the spread between batches.

**Table 2.** B for random unitary matrices (a selection of the 20 sizes; all are in `results/cue.json`).

| N | Flat length | Reach | Gap |
|---|---|---|---|
| 4 | 2.1034 ± 0.0033 | 2.1457 ± 0.0029 | 1.8785 ± 0.0024 |
| 5 | 2.1349 ± 0.0031 | 2.1926 ± 0.0034 | 1.8523 ± 0.0022 |
| 6 | 2.1546 ± 0.0030 | 2.2220 ± 0.0035 | 1.8484 ± 0.0027 |
| 8 | 2.1720 ± 0.0037 | 2.2458 ± 0.0039 | 1.8455 ± 0.0030 |
| 10 | 2.1808 ± 0.0044 | 2.2598 ± 0.0046 | 1.8471 ± 0.0022 |
| 12 | 2.1884 ± 0.0027 | 2.2696 ± 0.0026 | 1.8478 ± 0.0021 |
| 16 | 2.1913 ± 0.0027 | 2.2727 ± 0.0028 | 1.8479 ± 0.0023 |
| 24 | 2.1911 ± 0.0027 | 2.2732 ± 0.0028 | 1.8448 ± 0.0021 |
| 48 | 2.1932 ± 0.0012 | 2.2756 ± 0.0013 | 1.8464 ± 0.0011 |
| 64 | 2.1941 ± 0.0013 | 2.2781 ± 0.0015 | 1.8480 ± 0.0010 |
| 96 | 2.1927 ± 0.0012 | 2.2765 ± 0.0012 | 1.8477 ± 0.0008 |
| **limit** | **2.1935 ± 0.0007** | **2.2770 ± 0.0007** | **1.8473 ± 0.0005** |
| limit, calculated (see below) | | | 1.8470 |

**Small matrices.** N = 2 gives B = 1 and N = 3 gives B = 2 exactly, for any size measure: with two coils on a circle one of them is big, and with three coils exactly one is. The curve is meaningful from N = 4.

**The limit.** For coil sizes, B rises towards its limit roughly like 1/N², the order expected for finite-size corrections to local CUE statistics [BFM]. The offset is still about 0.005 at N = 12, so a plain average over large sizes sits a little below the limit. We take the limit to be the intercept of the fit B(N) = B∞ + b/N² over N ≥ 12. Other reasonable choices agree to within about 0.001 (`results/cue_limit.md`). For flat length:
- **Fit over N ≥ 12** (the value used): 2.1935 ± 0.0007.
- **Fit over N ≥ 6:** 2.1942 ± 0.0006.
- **Fit over N ≥ 6 with a 1/N⁴ term added:** 2.1937 ± 0.0007.
- **Plain average over N ≥ 48:** 2.1931 ± 0.0007.

The gap statistic is different: it approaches its limit from above, and from N = 6 on it is within the simulation's errors of it.

**The gap value can be calculated, and the calculation confirms the simulation** (`analysis/gap_exact.py`, `results/gap_exact.md`). The eigenangles of a Haar unitary matrix form a determinantal point process. So the joint density of three consecutive gaps is known: it is a Jánossy density of that process [BoS], built from the sine kernel in the limit of large N. Integrating it numerically [Bo] over the region where the middle gap is the largest gives the probability p that a gap is big.
- **The limit:** p = 0.351245, so B = 1.8470. The simulation gave 1.8473 ± 0.0005, which is 0.6 standard errors away.
- **Size by size:** the calculated B is 1.8730 at N = 4, 1.8552 at N = 5 and 1.8504 at N = 6. Against the calculated values, the 18 simulated sizes from N = 4 to 96 have χ² = 13.6.
- **How fast it converges:** the calculated B lies 0.0260 above its limit at N = 4, 0.0034 at N = 6, 0.0010 at N = 8 and 0.00017 at N = 12.
- **A check of the calculation:** for N = 4 the same probability was obtained a second way, by integrating the density of the four eigenangles directly. The two agree to ten digits.
- **In words:** of three consecutive gaps, the middle one is the largest with probability 0.3512, and each outer one with probability 0.3244. For independent gaps all three would be 1/3.
- **The tables keep the simulated limit.** The predictions tested in sections 10 to 12 were made with it. With the calculated limit every gap shortfall of zeta would be 0.0003 smaller, which is well below the error of any window.
- **Only the gap version can be done this way.** The size of a coil depends on all the zeros, and we know of no formula for flat length or reach.

## 4. B at every height

Table 1 and Figure 1 give the main result.

- **B is above 2 and rises slowly with height.** For flat length it goes from 2.1290 ± 0.0022 at the bottom to 2.1724 ± 0.0015 at zero #10¹⁴.
- **It stays below the random-matrix limit at every height.** The shortfall for flat length falls from 0.0646 in the lowest window to 0.0211 in the highest. For reach it falls from 0.0711 to 0.0244.
- **The three size measures tell the same story.** Flat and 3D length differ by 0.002 to 0.004 throughout. Reach gives a higher B with the same trend.

![B for random matrices against matrix size, with zeta placed at two candidate sizes](../results/fig1_overview.png)

**Figure 1.** B (flat length) for random unitary matrices against matrix size, with the eleven zeta windows placed at N₀ and at the effective size of [BBLM].

**Neither standard identification of zeta with a matrix size works for B** (Figure 1).
- **Placed at N = N₀** (9.9 to 28.9), zeta lies below the random-matrix curve. Its values of B are those of matrices of size 4.8 to 8.1.
- **Placed at the effective size N_eff of [BBLM]** (2.3 to 6.7 here), zeta lies above the curve. At those sizes the random-matrix curve gives 1.29 to 2.16. The distance shrinks quickly with height: zeta is 0.84 above the curve in the lowest window and 0.009 above it in the highest.

This does not contradict [BBLM]. Their effective size was derived for the spacing distribution, and to leading order in an expansion that cannot be trusted at sizes as small as 2 to 6.

## 5. Most of B is neighbour correlation

**The formula.** Suppose the logarithms of the sizes formed a stationary Gaussian sequence with correlation ρ₁ between neighbours and ρ₂ between next-neighbours. Then the probability that a coil is big would be

p = 1/4 + arcsin(r)/(2π), with r = (1 − 2ρ₁ + ρ₂) / (2(1 − ρ₁)).

- **Where it comes from.** A coil is big when the two differences "this coil minus its left neighbour" and "this coil minus its right neighbour" are both positive. Those two differences are jointly Gaussian with correlation r, and the probability that two such variables are both positive is given by Sheppard's formula [Sh]. The same expression appears in the time-series literature [BS, T] and, in exactly this form, in Cheng and Ginos [CGi].
- **What r means.** It is the correlation between the two drops from a coil to its neighbours. Independent sizes give r = 1/2, hence p = 1/3 and B = 2. A slowly varying factor shared by nearby coils raises ρ₁ and ρ₂ together and cancels out of r.

We call the resulting value of 1/p − 1 the **copula B**. It uses only two measured numbers, ρ₁ and ρ₂.

**Table 3.** Correlations of log flat length for zeta, the copula B, and the share of B − 2 that it reproduces.

| First zero | N₀ | ρ₁ | ρ₂ | r | Copula B | Measured B | Share of B − 2 |
|---|---|---|---|---|---|---|---|
| 1 | 9.94 | +0.0855 | −0.0400 | 0.4314 | 2.1153 ± 0.0008 | 2.1290 ± 0.0022 | 89% |
| 500,001 | 11.19 | +0.1132 | −0.0151 | 0.4277 | 2.1217 ± 0.0010 | 2.1356 ± 0.0024 | 90% |
| 10⁷ | 13.63 | +0.1552 | +0.0240 | 0.4224 | 2.1308 ± 0.0009 | 2.1430 ± 0.0020 | 91% |
| 3×10⁷ | 14.61 | +0.1696 | +0.0370 | 0.4201 | 2.1347 ± 0.0014 | 2.1426 ± 0.0029 | 94% |
| 10⁸ | 15.74 | +0.1838 | +0.0504 | 0.4183 | 2.1379 ± 0.0011 | 2.1471 ± 0.0020 | 94% |
| 3×10⁸ | 16.76 | +0.1967 | +0.0615 | 0.4159 | 2.1421 ± 0.0021 | 2.1517 ± 0.0036 | 94% |
| 10⁹ | 17.90 | +0.2086 | +0.0724 | 0.4139 | 2.1454 ± 0.0021 | 2.1555 ± 0.0036 | 94% |
| 10¹⁰ | 20.08 | +0.2269 | +0.0911 | 0.4121 | 2.1485 ± 0.0039 | 2.1531 ± 0.0062 | 97% |
| 10¹² | 24.48 | +0.2632 | +0.1255 | 0.4066 | 2.1582 ± 0.0009 | 2.1642 ± 0.0016 | 96% |
| 10¹³ | 26.69 | +0.2780 | +0.1398 | 0.4043 | 2.1621 ± 0.0008 | 2.1681 ± 0.0013 | 96% |
| 10¹⁴ | 28.91 | +0.2906 | +0.1526 | 0.4028 | 2.1648 ± 0.0009 | 2.1724 ± 0.0015 | 96% |

**What the table shows:**
- **The copula B reproduces 89% to 97% of zeta's departure from 2** for flat length, and 83% to 92% for reach. The rest comes from the log sizes not being exactly Gaussian. So B is, for the most part, a compact way of reading the short-range correlations of coil sizes. That limits how new the statistic is, and we want to be upfront about it.
- **In random matrices ρ₁ and ρ₂ keep growing with N, but r does not.** From N = 12 to N = 96, ρ₁ goes from +0.1619 to +0.4574 and ρ₂ from −0.0158 to +0.3387, while r only moves from 0.3940 to 0.3906. Its limit, from the same kind of fit as in section 3, is r = 0.3903. So comparing ρ₁ between zeta and random matrices would mislead; r is the quantity to compare.
- **Zeta's r is higher than the random-matrix value and falls slowly towards it:** from 0.4314 to 0.4028 for flat length, against 0.3903. For reach it falls from 0.3988 to 0.3673, against 0.3528.
- **This difference in r carries the whole shortfall.** The gap between the copula B of random matrices (limit 2.1867 ± 0.0007) and that of zeta is 94% to 112% of the gap in the measured B for flat length, and 88% to 115% for reach. The non-Gaussian remainder is about the same on both sides: the copula reproduces 96% of the random-matrix B − 2 for flat length.

In plain terms: in zeta, the drop from a coil to its left neighbour and the drop to its right neighbour are more alike than in random matrices, by an amount that shrinks with height. This describes the shortfall precisely. It does not explain it. Section 9 explains a part of it.

## 6. How fast does the shortfall close? The first eight windows

Write d(N₀) for the shortfall: the random-matrix limit minus zeta's B. We fitted several forms to the eight windows below zero #10¹² (`analysis/fit_alpha.py`). These fits were made before the ninth window existed, and this section gives them as they stood. Section 10 adds the ninth window, section 11 the tenth and section 12 the eleventh. The uncertainty of the random-matrix limit is the same for all windows, so it enters the fits as a shared offset, not as independent noise.

**Table 4.** Fits of the shortfall d(N₀) to the eight windows below zero #10¹². χ² values are followed by their degrees of freedom.

| Form | Flat length | Reach |
|---|---|---|
| d = c/N₀^α, α free | α = 0.75 (1σ range 0.66 to 0.83), χ² = 2.50 / 6 | α = 0.68 (0.59 to 0.76), χ² = 2.57 / 6 |
| d = c/N₀ | χ² = 10.55 / 7 | χ² = 16.73 / 7 |
| d = c/N₀² | χ² = 172.58 / 7 | χ² = 209.98 / 7 |
| d = a/N₀ + b/N₀² | a = 0.858 ± 0.066, b = −2.21 ± 0.77, χ² = 2.44 / 6 | a = 1.017 ± 0.071, b = −3.11 ± 0.83, χ² = 2.66 / 6 |
| d = a/N₀² + b/N₀³ | a = 19.51 ± 0.94, b = −132.6 ± 10.3, χ² = 6.87 / 6 | a = 22.54 ± 1.00, b = −156.3 ± 11.0, χ² = 8.61 / 6 |
| Zeta's limit left free, B = L − c/N₀ | L = 2.1803 ± 0.0047, which is 2.8σ below the CUE limit; χ² = 2.64 / 6 | L = 2.2579 ± 0.0050, 3.8σ below; χ² = 2.62 / 6 |
| Zeta's limit left free, B = L − c/N₀² | L = 2.1607 ± 0.0024, 13.0σ below; c = 3.19, χ² = 3.69 / 6 | L = 2.2379 ± 0.0026, 14.4σ below; c = 3.26, χ² = 3.39 / 6 |

**What the eight windows say:**
- **A pure 1/N₀² law that ends at the random-matrix limit is ruled out.** It fits badly (χ² = 172.58 for 7 degrees of freedom, flat length).
- **A 1/N₀² law that ends lower fits well.** With zeta's limit left free, B = L − c/N₀² fits the eight windows, but L lands 13 to 14 standard errors below the random-matrix limit. Taken alone, that looks like a reason to discard the form, because zeta is expected to reach the random-matrix value. Section 9 gives a reason to take it seriously: one identified mechanism produces a term of exactly this form, with a coefficient close to the fitted one, and what it leaves over does not change across these eight windows. The tests of sections 10 to 12 go against it all the same.
- **The best single power is below 1:** α = 0.75 for flat length and 0.68 for reach.
- **A pure 1/N₀ law is under some strain.** It is acceptable for flat length (probability 0.16) and poor for reach (0.019). Left free, its limit falls 2.8σ and 3.8σ short of the random-matrix value.
- **A 1/N₀ law with a correction fits well.** The form a/N₀ + b/N₀², with b negative, fits as well as the free power.
- **A 1/N₀² law with a large correction cannot be excluded.** The form a/N₀² + b/N₀³ fits acceptably, though worse than the 1/N₀ form by 4.4 in χ² for flat length and 6.0 for reach. It needs a correction term about 7 times the leading coefficient, which is unnatural but not impossible.

**Robustness.** The free power barely moves under the changes we tried:
- **Without the lowest window:** α = 0.73 (0.59 to 0.86) for flat length and 0.68 (0.56 to 0.81) for reach.
- **Without the window at #10¹⁰:** 0.76 (0.66 to 0.85) and 0.70 (0.61 to 0.78).
- **With the random-matrix limit taken from the fit over N ≥ 6:** 0.74 (0.65 to 0.82) and 0.67 (0.59 to 0.75).

The preference for the 1/N₀ form over the 1/N₀² form does depend on the lowest window. Without it, the two give χ² = 2.23 and 2.74 for flat length (5 degrees of freedom), and 2.61 and 5.02 for reach.

**The copula B gives the same verdict with smaller errors.** Fitting the shortfall of the copula B gives α = 0.84 (0.81 to 0.88) for flat length and 0.83 (0.80 to 0.87) for reach. With all eight windows the 1/N₀ form is clearly better (χ² = 2.31 against 10.08 for flat length). Without the lowest window the two are again level (2.09 against 1.61).

![Zeta's B against height with two fitted forms](../results/fig2_height.png)

**Figure 2.** Zeta's B (flat length) against height. The three curves are the two two-term forms of Table 4 and the two-part picture of section 9.3. All three are fitted to the eight windows below zero #10¹² and extended upwards. The diamonds are the ninth, tenth and eleventh windows, which were scanned after the curves were fixed (sections 10 to 12); their errors, ±0.0016, ±0.0013 and ±0.0015, are about the size of the symbols. The dotted curve starts at the top of the lowest window, which is wide and is plotted at its mean height.

**Summary, and three predictions.** Over the eight windows the shortfall closes about as fast as 1/N₀, that is, like 1/log t. Fits to them cannot separate three descriptions: a true 1/log t law, a 1/(log t)² law with a large correction, and a 1/(log t)² approach to a level below the random-matrix value. The three do separate higher up (Figure 2). At zero #10¹² (N₀ = 24.48) they predict these shortfalls for flat length:
- **a/N₀ + b/N₀²:** 0.0314 ± 0.0015.
- **a/N₀² + b/N₀³:** 0.0235 ± 0.0009.
- **The two-part picture of section 9.3,** if its remainder stays where it is: 0.0377 ± 0.0016.

For reach the three are 0.0364 ± 0.0016, 0.0270 ± 0.0009 and 0.0390 ± 0.0018.

**These predictions were written down before the scan.** They stood in the previous draft of this note, together with what to expect from a test. A window of 300,000 coils had given a standard error of 0.0036 lower down. So a scan of that size near #10¹² would separate the highest prediction from the lowest by about four standard errors, and neighbouring ones by about two: informative, though not decisive. Section 10 reports the test.

## 7. A control: the gaps between zeros

Is the shortfall a property of the sizes of the coils, or is it already present in the positions of the zeros? To find out, we computed B with the normalised gap between consecutive zeros as the "size". That is a pure spacing statistic.

**A check against published work.** For the first million gaps our count gives a fraction of turning points (peaks plus troughs) of 0.7092, with peaks at 0.3546. Tarnopolski [T] reports 0.709 for the same sequence. This confirms our peak counting on independent ground.

**Results** (last column of Table 1, and Table 2):
- **For gaps B is below 2,** because neighbouring gaps are anti-correlated: a long gap tends to sit next to a short one.
- **Random matrices give 1.8473 ± 0.0005,** approached from above (1.8785 at N = 4, 1.8523 at N = 5). A direct calculation gives 1.8470 for the limit (section 3).
- **Zeta is below that at every height:** from 1.8190 ± 0.0016 at the bottom to 1.8425 ± 0.0011 at #10¹⁴. The shortfall falls from 0.0283 to 0.0048.
- **The correlations show the same pattern as for coil sizes.** Zeta's r falls from 0.6065 to 0.5917, towards the random-matrix value 0.5889, and the copula carries 76% to 112% of the shortfall.

**How it closes.** The same fits as in section 6, to the eight windows below zero #10¹², give:
- **Free power:** α = 0.97 (0.82 to 1.12), χ² = 6.97 / 6.
- **Pure 1/N₀:** fits (χ² = 7.00 / 7). With zeta's limit left free it gives 1.8473 ± 0.0034, equal to the random-matrix limit.
- **Pure 1/N₀²:** ruled out (χ² = 47.28 / 7; a free limit lands 6.1σ low).
- **a/N₀ + b/N₀²:** a = 0.310 ± 0.049, b = −0.21 ± 0.57, χ² = 6.87 / 6.
- **a/N₀² + b/N₀³:** a = 7.85 ± 0.70, b = −50.3 ± 7.6, χ² = 3.80 / 6. This is the best fit, again with a large correction.

Sections 10 to 12 compare the two-term forms with the ninth, the tenth and the eleventh window.

![Shortfall for coil sizes and for gaps against height](../results/fig3_deficits.png)

**Figure 3.** The shortfall below the random-matrix limit for coil sizes (flat length) and for the gaps in the eleven windows, on logarithmic scales, with reference slopes.

**What the control shows:**
- **The shortfall is not specific to the sizes of the coils.** The positions of the zeros alone produce one of the same kind, and it also closes slowly. Whatever causes it is at least partly in the statistics of the zeros themselves.
- **The size of the coils adds to it.** The shortfall for flat length is 2 to 4 times the one for gaps, and over the eight windows it closes somewhat more slowly (α = 0.75 against 0.97). The two ranges for α barely overlap, so on eight windows this is suggestive, not established. With all eleven windows the single powers are 0.95 (0.91 to 1.00) for flat length and 1.35 (1.27 to 1.45) for the gaps, and the two ranges are well apart (section 12). Section 9.3 finds one difference between the two: slow waves in the positions of the zeros matter for the coil sizes and hardly at all for the gaps.
- **The effective matrix size does not describe the gap statistic either.** Random matrices approach their limit from above, zeta from below.

## 8. The hybrid Euler–Hadamard model

A natural explanation to try is arithmetic. The primes shape the values of ζ, and a random matrix knows nothing about primes. The hybrid model of Gonek, Hughes and Keating [GHK] combines the two. It writes ζ(½+it) ≈ P_X·Z_X, where P_X is the Euler product over the primes up to X and Z_X is a smoothed product over the zeros. Following their Section 4, we model the zeros by the eigenangles of a Haar unitary matrix and treat the two factors as independent.

**What we simulated.** The model can be written exactly in a form that is easy to simulate (derivation in the header of `analysis/hybrid.py`):
- **Z_X** is the CUE characteristic polynomial with its slow Fourier modes tapered away: those with frequency below log X, in units of t.
- **P_X** supplies those frequencies from the primes, with an independent, uniformly random phase for each prime in place of p^(−it).
- **The model's zeros are exactly the CUE eigenangles.** The primes change the sizes of the coils, never the zeros.

We checked this form numerically against the direct definition: the difference shrinks from 4.3×10⁻³ to 2.7×10⁻⁴ as the direct sum is refined (`results/hybrid_check.txt`). We ran the matrix size N = round(N₀), which is the choice of [GHK], and N = 48, which is close to the large-N limit. We also ran two weight functions allowed by their Theorem 1, a smooth one and a sharp one. Each point uses 200,000 coils.

**Table 5.** B (flat length) in the hybrid model, with N = round(N₀) and the smooth weight. X = 1 means no primes.

| N₀ | X = 1 | X = 3 | X = 10 | X = 30 | X = 100 | zeta at this height |
|---|---|---|---|---|---|---|
| 10 | 2.1761 ± 0.0053 | 2.1826 ± 0.0043 | 2.0950 ± 0.0032 | 2.0343 ± 0.0044 | 2.0264 ± 0.0036 | 2.1293 ± 0.0021 |
| 15 | 2.1852 ± 0.0065 | 2.1854 ± 0.0057 | 2.1555 ± 0.0052 | 2.1059 ± 0.0036 | 2.0573 ± 0.0056 | 2.1441 ± 0.0020 |
| 20 | 2.1878 ± 0.0054 | 2.1832 ± 0.0042 | 2.1730 ± 0.0044 | 2.1463 ± 0.0052 | 2.1075 ± 0.0045 | 2.1532 ± 0.0060 |

Zeta's values are interpolated between the neighbouring windows of Table 1.

![Hybrid model B against X at three heights](../results/fig4_hybrid.png)

**Figure 4.** The hybrid model's B against the length X of its Euler product, at three heights.

**What we found:**
- **Without primes the model returns the random-matrix values,** as it should (compare the X = 1 column with Table 2).
- **B then falls steadily as more primes are included,** in every setting we tried. So the model has no prediction for B that is independent of X. For the moments of ζ, [GHK] show that the dependence on X cancels between the two factors. For this statistic it does not.
- **Zeta's value lies inside the range the model sweeps,** so for each height some X matches it: X = 6.2, 10.6, 12.9, 13.7 and 22.6 for N₀ = 10, 12.5, 15, 17.5 and 20. But the matching X depends on choices that should not matter. At N₀ = 15 it is 12.9 (range 11.5–14.3) with the smooth weight, 4.1 (2.6–6.3) with the sharp weight, and 6.4 (5.7–7.3) with N = 48. A match obtained by tuning X is a fit, not an explanation.
- **Where B matches, the correlations do not.** At N₀ = 15 and X = 10 the model has ρ₁ = +0.108 and ρ₂ = −0.048, against zeta's +0.184 and +0.050 in the window at N₀ = 15.7.
- **The gap shortfall of section 7 is out of the model's reach.** Its zeros are CUE eigenangles, so its gap statistic is CUE's.

**Our reading.** The primes up to X carry frequencies up to log X. Once log X is a fair fraction of N₀, those are oscillations only a few zero spacings long. Treating them as independent of the zeros cuts the link between a coil's size and the zeros next to it, and B lives on exactly that scale. So the hybrid model, in this form, cannot test whether the primes cause the shortfall. A test would need a model in which the zeros themselves carry arithmetic correlations, in the spirit of Bogomolny and Keating [BK], or the lower-order terms that the ratios conjecture provides [CS]. We have not attempted either. Section 9 takes a more direct route: it works with the zeros themselves.

## 9. Where the shortfall comes from: waves in the positions of the zeros

Four experiments on the zeros themselves. The third gives a partial explanation of the shortfall; the fourth is a model that failed. They were first made on the eight windows below zero #10¹², and the conclusions drawn then are marked as such. The tables include the three windows scanned later.

**Tool 1: coils rebuilt from the zeros.** Z(t) is fixed by its zeros, so the size of a coil can be rebuilt from the zeros around it. We use unfolded positions x = θ(t)/π, in which consecutive zeros are one unit apart on average. For coil k we keep the K zeros on each side of it and replace all the others by a uniform background of density 1:

log |F(u)| = Σ log |u − xⱼ| − (u − a)(log(u − a) − 1) − (b − u)(log(b − u) − 1),

where the sum runs over the zeros j = k − K, …, k + 1 + K, a is half a unit below the lowest of them and b is half a unit above the highest. The reach of a coil is the largest |F| on it, and its flat length is the length of the curve F(u)·e^(−iπu). A coil and its two neighbours are always rebuilt from the same set of zeros. The same construction is applied to the eigenangles of random unitary matrices of size 256 (about a million coils).

- **It reproduces B.** With K = 100 the rebuilt B agrees with the true one to within 0.002 in every window and for random matrices, and 99.9% of the coils come out big or not big as they do with the true flat lengths (`results/zeros_only.md`).
- **At K = 64, the depth used in sections 9.2 and 9.3, it is less exact in the eleventh window.** There the rebuilt B is 2.1754 and the true one 2.1724. In the ten lower windows the two differ by 0.0017 at most. So for the eleventh window the shortfall and the remainder on rebuilt coils run low, and section 12 gives the remainder on the true values of B as well.
- **A detail for the three highest windows.** At those heights a double cannot hold t to the six decimals of the data files. So there the unfolded positions are summed up from the unfolded gaps in the files, which are accurate to 5×10⁻⁷ each.

**Tool 2: waves.** Write the unfolded zeros as xₙ = n + uₙ. The displacement uₙ says how far zero n sits from perfectly even spacing. Up to a constant it is minus the fluctuating part of the function that counts the zeros, and that is, formally, a sum of oscillations with one term for each prime power pᵏ [BeK, equation 2.6]:

uₙ ≈ constant + (1/π) Σ sin(k·γₙ·log p) / (k·p^(k/2)).

Counted in zeros, the term of pᵏ is a wave with k·log p / N₀ cycles per zero. The slowest wave belongs to the prime 2: one cycle every N₀/log 2 zeros, which is 14 to 42 zeros over our heights.

- **Zeta's zeros carry no wave slower than that of the prime 2. The eigenangles of a random matrix carry waves of every length.** This difference is known (section 13); the experiments below measure what it does to B.
- **How the waves are separated.** We take the Fourier transform of the sequence uₙ and remove every component below a chosen frequency ν_c, in cycles per zero. For zeta at height N₀, that removes the push of all prime powers below e^(ν_c·N₀). The same filter is always applied to zeta and to random matrices, because filtering zeta alone would prove nothing: any point set becomes more regular when its slow waves are removed.
- **A check of the formula.** The part of zeta's uₙ slower than 0.1 cycles per zero has a correlation of 0.978 to 0.990 with the prime sum over the matching prime powers. The exception is one window with 0.893, where the wave of the prime 3 lies on the cut. For 0.2 cycles per zero the correlation is 0.917 to 0.975 (`results/spectral_filter.md`).

### 9.1 The shortfall is short-range

**Table 6.** The shortfall (random matrices minus zeta, B from rebuilt flat length) when each coil is rebuilt from K zeros on each side, for seven of the eleven windows. For comparison, the true shortfalls of section 4 for these seven windows are 0.0646, 0.0506, 0.0464, 0.0381, 0.0293, 0.0255 and 0.0211.

| K | Zeros 1–500k | From #10⁷ | From #10⁸ | From #10⁹ | From #10¹² | From #10¹³ | From #10¹⁴ |
|---|---|---|---|---|---|---|---|
| 1 | 0.0352 ± 0.0045 | 0.0253 ± 0.0040 | 0.0215 ± 0.0041 | 0.0193 ± 0.0057 | 0.0133 ± 0.0035 | 0.0080 ± 0.0035 | 0.0064 ± 0.0035 |
| 2 | 0.0537 ± 0.0040 | 0.0451 ± 0.0035 | 0.0400 ± 0.0036 | 0.0290 ± 0.0052 | 0.0225 ± 0.0032 | 0.0181 ± 0.0032 | 0.0146 ± 0.0032 |
| 4 | 0.0534 ± 0.0034 | 0.0451 ± 0.0030 | 0.0435 ± 0.0031 | 0.0339 ± 0.0047 | 0.0273 ± 0.0027 | 0.0216 ± 0.0026 | 0.0186 ± 0.0026 |
| 8 | 0.0566 ± 0.0032 | 0.0444 ± 0.0028 | 0.0400 ± 0.0030 | 0.0326 ± 0.0044 | 0.0258 ± 0.0026 | 0.0212 ± 0.0025 | 0.0179 ± 0.0026 |
| 16 | 0.0677 ± 0.0032 | 0.0520 ± 0.0029 | 0.0471 ± 0.0030 | 0.0373 ± 0.0044 | 0.0271 ± 0.0026 | 0.0238 ± 0.0026 | 0.0199 ± 0.0026 |
| 64 | 0.0632 ± 0.0031 | 0.0492 ± 0.0028 | 0.0444 ± 0.0029 | 0.0389 ± 0.0042 | 0.0291 ± 0.0026 | 0.0241 ± 0.0026 | 0.0173 ± 0.0026 |
| 100 | 0.0630 ± 0.0031 | 0.0517 ± 0.0027 | 0.0451 ± 0.0029 | 0.0378 ± 0.0041 | 0.0286 ± 0.0025 | 0.0247 ± 0.0025 | 0.0203 ± 0.0025 |

- **About half of the shortfall is visible in four zeros.** K = 1 uses only the four zeros that bound a coil and its two neighbours. Averaged over all eleven windows it gives 45% of the true shortfall.
- **With K = 2 to 8 it is 81% to 90%, and from K = 12 on it is all there** (96% to 99%, again averaged over the windows).
- **A caution about small K.** With few zeros the rebuilt B is itself far from the true one (2.3506 for random matrices at K = 1, against 2.1935). So the first rows compare two distorted statistics. They show that zeta and random matrices already differ in the nearest zeros. They do not show how B is built up.
- **The prime waves are visible in the rebuilding.** Between K = 12 and K = 100 the rebuilt B of random matrices moves by 0.0026, while zeta's moves up and down by 0.0037 to 0.0140, depending on the window. A plausible reason is that the edge of the rebuilding window cuts through the long waves of the smallest primes.

### 9.2 Most of it is carried by the slower waves

Here the same waves are removed from zeta and from random matrices, and B is computed from coils rebuilt (K = 64) from the filtered points (`results/spectral_filter.md`).

- **Below the prime-2 wave, zeta has nothing to remove.** The cut ν_c = 0.03 lies below the prime-2 wave in the eight lower windows, and there zeta's B changes by at most 0.0004. In the three highest windows the prime-2 wave lies at 0.028, 0.026 and 0.024 cycles per zero, just below that cut. There the filter removes it, and zeta's B changes by up to 0.0063. The B of random matrices falls from 2.1964 to 2.1892.
- **With the slower waves removed from both, little of the shortfall is left.** Averaged over the eleven windows, the difference between random matrices and zeta is 0.0449 before filtering. It is 0.0074 with everything slower than 0.2 cycles per zero removed, 0.0031 with 0.25 and 0.0026 with 0.3. So more than 80% of the shortfall is carried by waves longer than five zero spacings, and more than 90% by waves longer than four.
- **A correction is included in those three numbers.** A matrix of size 256 has waves only at multiples of 1/256 cycles per zero, so its cut cannot be placed exactly at ν_c, and B falls steeply with the cut. The numbers above move the random-matrix value to the exact cut by interpolation. Without that step they would be 0.0040, 0.0093 and 0.0065 (`results/spectral_filter.md`, "The cut on the CUE side").
- **Single primes matter.** At a given cut the difference jumps from window to window by much more than its statistical error (for ν_c = 0.1 it ranges from 0.0096 to 0.0509). The reason is that the wave of one small prime falls just above the cut in one window and just below it in the next.

Sections 9.1 and 9.2 do not contradict each other. A wave many zeros long tilts the sizes of neighbouring coils, and a tilt can be seen in a handful of zeros.

### 9.3 The waves zeta cannot have

The cleanest cut removes from random matrices exactly what zeta lacks: every wave slower than the wave of the prime 2. For each window we put the cut at 0.98·log 2 / N₀, with N₀ taken at the top of the window so that the cut lies below the prime-2 wave throughout, and removed those waves from the random matrices only (`analysis/slow_wave_cut.py`).

- **A built-in check.** The same cut applied to zeta should change nothing. It changes zeta's B by at most 0.0006 in any window.
- **Placing the cut on the random-matrix side.** A matrix of size 256 has waves only at multiples of 1/256 cycles per zero, so only a whole number of them can be removed. We measured B with the 5, 6, …, 16 slowest waves removed and, for each window, interpolated between the two neighbouring values.

**Table 7.** The shortfall split in two, with B from rebuilt flat length (K = 64). Random matrices with all their waves give 2.1953 ± 0.0025. N₀ differs slightly from Table 1 because 3,000 coils are dropped at each end of a window.

| First zero | N₀ | Cut (cycles per zero) | Zeta | Random matrices without the slow waves | Shortfall | Part due to the slow waves | Share | Remainder |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.96 | 0.0627 | 2.1297 ± 0.0024 | 2.1640 ± 0.0024 | 0.0657 | 0.0313 ± 0.0013 | 48% | 0.0343 ± 0.0034 |
| 500,001 | 11.19 | 0.0593 | 2.1345 ± 0.0025 | 2.1675 ± 0.0025 | 0.0608 | 0.0278 ± 0.0012 | 46% | 0.0330 ± 0.0035 |
| 10⁷ | 13.63 | 0.0497 | 2.1435 ± 0.0019 | 2.1758 ± 0.0024 | 0.0518 | 0.0196 ± 0.0013 | 38% | 0.0323 ± 0.0031 |
| 3×10⁷ | 14.61 | 0.0465 | 2.1411 ± 0.0029 | 2.1779 ± 0.0023 | 0.0543 | 0.0175 ± 0.0012 | 32% | 0.0368 ± 0.0037 |
| 10⁸ | 15.74 | 0.0432 | 2.1482 ± 0.0020 | 2.1802 ± 0.0023 | 0.0472 | 0.0151 ± 0.0010 | 32% | 0.0321 ± 0.0031 |
| 3×10⁸ | 16.76 | 0.0405 | 2.1529 ± 0.0034 | 2.1822 ± 0.0024 | 0.0424 | 0.0131 ± 0.0010 | 31% | 0.0293 ± 0.0042 |
| 10⁹ | 17.90 | 0.0380 | 2.1545 ± 0.0037 | 2.1840 ± 0.0024 | 0.0408 | 0.0113 ± 0.0009 | 28% | 0.0295 ± 0.0044 |
| 10¹⁰ | 20.08 | 0.0338 | 2.1542 ± 0.0069 | 2.1872 ± 0.0024 | 0.0412 | 0.0081 ± 0.0010 | 20% | 0.0330 ± 0.0073 |
| 10¹² | 24.48 | 0.0278 | 2.1637 ± 0.0015 | 2.1888 ± 0.0024 | 0.0316 | 0.0065 ± 0.0008 | 21% | 0.0250 ± 0.0029 |
| 10¹³ | 26.69 | 0.0255 | 2.1686 ± 0.0015 | 2.1891 ± 0.0023 | 0.0267 | 0.0063 ± 0.0008 | 24% | 0.0204 ± 0.0028 |
| 10¹⁴ | 28.91 | 0.0235 | 2.1752 ± 0.0015 | 2.1903 ± 0.0023 | 0.0201 | 0.0050 ± 0.0008 | 25% | 0.0151 ± 0.0028 |

![Random matrices with and without their slow waves, against zeta](../results/fig5_slow_waves.png)

**Figure 5.** B from rebuilt flat length for random matrices, for random matrices without the waves slower than the prime-2 wave, and for zeta.

**What the table shows:**
- **One identified difference accounts for 48% of the shortfall in the lowest window and 20% to 25% in the four highest.** Nothing in this part is fitted to zeta. It follows from the random-matrix simulation and from where the prime-2 wave lies.
- **This part falls like 1/N₀².** Over the twelve measured cuts it follows 7.92 × (cut)² to within 0.0012, and the cut is proportional to 1/N₀. That makes it 3.66/N₀².
- **In the three highest windows this part is near the limit of what the simulation resolves.** There the cut removes only five to seven waves of the matrices of size 256, and the measured parts, 0.0065 ± 0.0008, 0.0063 ± 0.0008 and 0.0050 ± 0.0008, scatter around that law by about their errors. So the shares of 21%, 24% and 25% are uncertain by a few percentage points, and the small rise from one to the next means nothing.
- **In the eight windows below zero #10¹² the remainder shows no trend.** Its weighted mean is 0.0327 ± 0.0013, and a constant fits all eight (χ² = 2.7 for 7 degrees of freedom). A fit of the form N₀^(−β) gives β = 0.14 ± 0.20. On those windows alone, a decay like 1/N₀, which is β = 1, was excluded by about four standard errors, and a slow decay, with β up to about 0.5, was not. So over those windows the measured change of the shortfall with height comes from the explained part.
- **In the three windows scanned later the remainder is lower:** 0.0250 ± 0.0029 at zero #10¹², 0.0204 ± 0.0028 at zero #10¹³ and 0.0151 ± 0.0028 at zero #10¹⁴. Sections 10 to 12 show that the drop is significant, and why the level stretch below it did not mean a constant.

**The same picture on the true values of B.** Table 7 uses rebuilt coils. With the scanner's values of Table 1, B plus the slow-wave part of its window is the same number in each of the eight lower windows: 2.1624 ± 0.0015 (χ² = 3.7 for 7 degrees of freedom). That level lies 0.0312 ± 0.0016 below the random-matrix limit. In the ninth window the sum is 2.1708, in the tenth 2.1744 and in the eleventh 2.1774.

**Agreement with a fit that knew none of this.** In Table 4 the form B = L − c/N₀², fitted to the eight windows with a free level, gave L = 2.1607 ± 0.0024 and c = 3.19 for flat length. The values derived here are 2.1624 ± 0.0015 and 3.42. (This coefficient is the one that goes with the mean N₀ of each window, as in that fit. The 3.66 above goes with the top of each window, and the two differ because the lowest window is wide.) This agreement made the two-part picture look stronger than it was. Both describe the eight windows, and both miss the three windows scanned later (sections 10 to 12).

**Reach and gaps:**
- **Reach gives the same picture, less cleanly.** The slow-wave part is 59% of the shortfall in the lowest window and 18% to 22% in the four highest. Over the eight lower windows the remainder is 0.0324 ± 0.0014 and a constant fits it (χ² = 5.2 for 7), but the fitted trend points upwards: β = −0.35 ± 0.22. In the ninth window it is 0.0285 ± 0.0029, in the tenth 0.0245 ± 0.0029 and in the eleventh 0.0164 ± 0.0030. The level on the true values of the eight windows is 2.2451 ± 0.0016 and the coefficient 4.41, against 2.2379 ± 0.0026 and 3.26 from the fit of Table 4. That agreement is poorer than for flat length.
- **The gaps are different.** The slow waves account for 5% of the gap shortfall at most (0.0012 of 0.0263 in the lowest window). Nearly all of it is remainder, and for the gaps the remainder shrinks with height throughout: β = 0.97 ± 0.27 over the eight lower windows and 1.28 ± 0.21 over all eleven, where a constant is rejected (χ² = 97.7 for 10 degrees of freedom).

**A way to read the slow-wave part.** A slow wave in the positions of the zeros comes with a slow wave in the size of Z. Across three neighbouring coils such a wave is a tilt: one neighbour is raised and the other lowered. A tilt makes it less likely that the middle coil is the largest of the three, so it lowers the fraction of big coils and raises B. Random matrices get such tilts from waves of every length. Zeta gets none from waves longer than that of the prime 2, so its B is lower. The same reasoning says the gaps should hardly be affected, because a slow wave shifts neighbouring gaps by almost the same amount, and that is what the gaps show. This reading is consistent with the direction of the effect, with its growth as the square of the cut, and with the gaps. We have not tested it beyond that.

**What it predicted higher up.** If the remainder had stayed where it was, the shortfall at zero #10¹² would have been 0.0377 ± 0.0016 for flat length and 0.0390 ± 0.0018 for reach. This is the third prediction of section 6. Section 10 shows that it failed, and sections 11 and 12 that it fails by more with each step higher.

### 9.4 A model that failed

If zeta is a random matrix whose slow waves have been replaced by prime waves, one could try to build it that way. We took random-matrix eigenangles, removed every wave slower than a split frequency ν_c, and put in the waves of the formula above for the prime powers below e^(ν_c·N₀), with an independent random phase for each prime (`analysis/prime_transplant.py`). Unlike the hybrid model of section 8, this changes the zeros themselves, and the coil sizes follow from the zeros.

- **Its B depends on where the split is put.** In the window from #10⁸, where zeta has 2.1482 (rebuilt), the model gives 2.1498, 2.1504, 2.1095 and 2.0735 for splits at 0.15, 0.2, 0.25 and 0.3 cycles per zero. The other windows behave alike (`results/prime_transplant.md`). In the ninth, where zeta has 2.1637, the model gives 2.1694, 2.1518, 2.1260 and 2.0819. In the tenth, where zeta has 2.1686, it gives 2.1757, 2.1538, 2.1303 and 2.0835. In the eleventh, where zeta has 2.1752, it gives 2.1811, 2.1596, 2.1320 and 2.0921. A sound model would not depend on the split.
- **A control shows why.** Replacing the slow waves of each matrix by the slow waves of a different matrix, with no primes involved, already changes B: from 2.1964 to 2.2146, 2.2332, 2.2330 and 2.2358 for the same four splits. In a random matrix the slow and the fast waves are not independent of each other, and the model treats them as if they were.
- **So this is a negative result.** The agreement near a split of 0.15 to 0.2 is tuning, as with X in section 8.

### 9.5 What is and is not established

- **Established:** the shortfall is short-range (9.1); most of it is carried by waves longer than five spacings (9.2); a part of it, about half at the bottom of our range and between a fifth and a quarter at the top, is the effect of waves that random matrices have and zeta cannot have, and that part falls like 1/N₀² (9.3).
- **Corrected by the three later windows: the remainder is not constant.** It is level between N₀ = 10 and 20, lower at N₀ = 24.5, lower again at N₀ = 26.7 and lower again at N₀ = 28.9 (9.3 and sections 10 to 12). An earlier draft left open whether it closes. It does.
- **Not known: what the remainder is, and by what law it shrinks.** By 9.2 it sits mostly in the waves between the prime-2 wave and about 0.25 cycles per zero. There zeta has a few separate prime waves where a random matrix has a continuous range of them.

## 10. The test near zero #10¹²

Sections 6 and 9 left three descriptions of the shortfall that the first eight windows could not tell apart. Each gave a prediction for zero #10¹². This section reports the test (`analysis/prediction_test.py`).

**What was fixed beforehand:**
- **The predictions.** They are listed at the end of section 6. The script recomputes them from the eight windows below zero #10¹² alone, so the tested window cannot enter them.
- **The sample.** The previous draft planned 300,000 coils from zero #10¹².

**What was changed, and when.** The window was extended to 2,000,000 coils, because the precise scan of section 2 turned out to be fast enough.
- **The size of the extension was fixed, and the extension was started, before the statistics of the planned 300,000 coils were computed.**
- **One number had been seen by then:** the B of the first 100,000 coils, 2.1617, without an error bar.
- **Because the extension was not part of the plan, Table 8 shows the planned sample as well.**

**Table 8.** Zeta's B at zero #10¹² (N₀ = 24.48) against the three predictions. The last two columns give measured minus predicted B with its standard error and, in brackets, the ratio of the two.

| Size | Description | Predicted B | Planned sample, 300,000 coils | Whole window, 2,000,000 coils |
|---|---|---|---|---|
| Flat length | measured B | | 2.1615 ± 0.0038 | 2.1642 ± 0.0016 |
| | a/N₀ + b/N₀² | 2.1621 | −0.0006 ± 0.0041 (−0.2) | +0.0021 ± 0.0021 (+1.0) |
| | a/N₀² + b/N₀³ | 2.1700 | −0.0085 ± 0.0039 (−2.2) | −0.0058 ± 0.0018 (−3.2) |
| | two-part picture, remainder fixed | 2.1558 | +0.0057 ± 0.0041 (+1.4) | +0.0084 ± 0.0021 (+3.9) |
| | no shortfall at all | 2.1935 | −0.0320 ± 0.0039 (−8.2) | −0.0293 ± 0.0017 (−17.2) |
| Reach | measured B | | 2.2393 ± 0.0042 | 2.2430 ± 0.0016 |
| | a/N₀ + b/N₀² | 2.2406 | −0.0013 ± 0.0044 (−0.3) | +0.0024 ± 0.0022 (+1.1) |
| | a/N₀² + b/N₀³ | 2.2500 | −0.0107 ± 0.0043 (−2.5) | −0.0070 ± 0.0019 (−3.7) |
| | two-part picture, remainder fixed | 2.2380 | +0.0013 ± 0.0045 (+0.3) | +0.0050 ± 0.0023 (+2.1) |
| | no shortfall at all | 2.2770 | −0.0376 ± 0.0042 (−8.9) | −0.0340 ± 0.0018 (−19.0) |

The error of each difference combines the error of the tested window with the error of the prediction. The latter comes from the eight lower windows and, where it enters, from the random-matrix limit.

**What the test shows:**
- **The shortfall is still there.** At N₀ = 24.48 it is 0.0293 ± 0.0017 for flat length, 17 standard errors from zero.
- **The 1/N₀ form passes.** The measured B is 1.0 standard errors from its prediction for flat length and 1.1 for reach.
- **The 1/N₀² form with its fitted correction does not.** Zeta's B is 3.2 standard errors below what it predicts for flat length, and 3.7 for reach. The shortfall closes more slowly than that form allows.
- **The two-part picture with a fixed remainder does not either.** Zeta's B is 3.9 standard errors above its prediction for flat length, and 2.1 for reach. The remainder of section 9.3 has shrunk.
- **The planned sample alone decides nothing.** On 300,000 coils the three differences are −0.2, −2.2 and +1.4 standard errors for flat length. The previous draft expected as much.
- **The error bar holds up without the bootstrap.** The window is made of 20 runs of 100,000 coils. Their values of B (flat length) have a standard deviation of 0.0068, which puts the error of their mean at 0.0015, against the bootstrap's 0.0016. B shows no drift from run to run (`results/precise_scan_1e12.md`).

**All nine windows together.** Table 9 repeats the fits of Table 4 with the ninth window included.

**Table 9.** Fits of the shortfall d(N₀) to all nine windows. χ² values are followed by their degrees of freedom.

| Form | Flat length | Reach |
|---|---|---|
| d = c/N₀^α, α free | α = 0.84 (1σ range 0.78 to 0.90), χ² = 4.57 / 7 | α = 0.79 (0.73 to 0.84), χ² = 5.54 / 7 |
| d = c/N₀ | χ² = 11.26 / 8 | χ² = 18.96 / 8 |
| d = c/N₀² | χ² = 246.22 / 8 | χ² = 305.84 / 8 |
| d = a/N₀ + b/N₀² | a = 0.818 ± 0.053, b = −1.74 ± 0.62, χ² = 3.47 / 7 | a = 0.971 ± 0.056, b = −2.57 ± 0.66, χ² = 3.82 / 7 |
| d = a/N₀² + b/N₀³ | a = 20.58 ± 0.88, b = −144.8 ± 9.6, χ² = 17.04 / 7 | a = 23.89 ± 0.93, b = −171.6 ± 10.2, χ² = 22.13 / 7 |
| Zeta's limit left free, B = L − c/N₀ | L = 2.1868 ± 0.0028, which is 2.4σ below the CUE limit; χ² = 5.65 / 7 | L = 2.2667 ± 0.0029, 3.4σ below; χ² = 7.20 / 7 |
| Zeta's limit left free, B = L − c/N₀² | L = 2.1675 ± 0.0016, 15.1σ below; c = 4.12, χ² = 17.01 / 7 | L = 2.2461 ± 0.0017, 16.9σ below; c = 4.38, χ² = 19.81 / 7 |

- **The 1/N₀ form with a correction describes all nine windows** (χ² = 3.47 and 3.82 for 7 degrees of freedom). Its coefficients moved little: for flat length from a = 0.858, b = −2.21 to a = 0.818, b = −1.74.
- **The 1/N₀² form with a correction now fits poorly:** χ² = 17.04 for flat length (probability 0.017) and 22.13 for reach (0.0024).
- **So does a 1/N₀² approach to a lower level,** which had fitted the eight windows well: χ² = 17.01 and 19.81.
- **The single power moved up,** from 0.75 to 0.84 for flat length and from 0.68 to 0.79 for reach. A pure 1/N₀ law is acceptable for flat length (χ² = 11.26 for 8 degrees of freedom, probability 0.19) and poor for reach (18.96, probability 0.015).
- **The strain on the limit remains.** A 1/N₀ law with a free limit still lands below the random-matrix value, by 2.4 standard errors for flat length and 3.4 for reach. The form with the random-matrix limit and a correction term fits without that strain, so the data do not call for a different limit.
- **The lowest window still matters.** Without it, the two two-term forms give χ² = 3.47 and 7.79 for flat length (6 degrees of freedom), and 3.72 and 12.44 for reach. Fitted without it, the 1/N₀² form had predicted a shortfall of 0.0250 ± 0.0011 at #10¹² for flat length. The measurement misses that by 2.3 standard errors, not 3.2. For reach it is 2.7, not 3.7.
- **The copula B is harder to fit.** Its errors are about half as large, and with nine windows neither two-term form describes it well (χ² = 16.49 and 24.54 for flat length, 7 degrees of freedom). The 1/N₀ form is the better of the two.

**The remainder at zero #10¹².** Section 9.3 split the shortfall into the slow-wave part, which follows from random matrices alone, and a remainder.
- **On rebuilt coils** (Table 7): the remainder at #10¹² is 0.0250 ± 0.0029, against a mean of 0.0327 ± 0.0013 in the eight lower windows. The difference is −0.0077 ± 0.0021, which is 3.6 standard errors. The error of the difference leaves out the error of plain random matrices, which both sides share.
- **On the true values of B:** B plus the slow-wave part is 2.1708 at #10¹², against the level 2.1624 ± 0.0015 of the eight lower windows. That is +0.0084 ± 0.0021, or 3.9 standard errors. One level for all nine windows fits poorly (χ² = 25.4 for 8 degrees of freedom). The remainder is 0.0227 ± 0.0019 at #10¹², against 0.0312 ± 0.0016 lower down.
- **Reach points the same way, weakly.** On rebuilt coils its remainder is 0.0285 ± 0.0029 against 0.0324 ± 0.0014, which is 1.7 standard errors lower. On the true values the difference is 2.1 standard errors, and one level for all nine windows still fits (χ² = 13.1 for 8).
- **How fast it shrinks is poorly determined.** A power law N₀^(−β) through the nine remainders gives β = 0.30 ± 0.14 for flat length and −0.02 ± 0.15 for reach. These errors are partly shared between windows, so they are conservative.

**Why the first eight windows could not show this.** Take the form a/N₀ + b/N₀² that passed the test, with the coefficients fitted to the eight lower windows, and subtract the slow-wave part of each window. What is left in those eight windows is 0.0327, 0.0313, 0.0315, 0.0309, 0.0306, 0.0302, 0.0298 and 0.0291: nearly level. So a 1/N₀ law for the whole shortfall, with a 1/N₀² law for one part of it, imitates a constant remainder between N₀ = 10 and 20. The same form gives 0.0248 at #10¹², and the measured remainder there is 0.0227 ± 0.0019. The level remainder of section 9.3 was a correct observation. It was not evidence of a level at which the shortfall would stop.

**The gaps.** The previous draft gave no prediction for the gaps. But the fit report of the eight windows held the same two fitted forms (section 7), so they can be compared in the same way.
- **Measured:** B = 1.8380 ± 0.0010, a shortfall of 0.0093 ± 0.0011.
- **The form a/N₀ + b/N₀²** predicted 0.0123 ± 0.0011. The measured B is 2.1 standard errors above that prediction.
- **The form a/N₀² + b/N₀³** predicted 0.0097 ± 0.0007. The measured B is 0.3 standard errors from it.
- **With all nine windows** the single power is α = 1.17 (1.06 to 1.27). The form a/N₀² + b/N₀³ fits best (χ² = 3.88 for 7 degrees of freedom), and its coefficients hardly moved when the ninth window was added: a = 7.78 ± 0.64 and b = −49.5 ± 7.0, against 7.85 and −50.3. The form a/N₀ + b/N₀² gives χ² = 11.23.
- **So the gaps and the coil sizes differ.** For the gaps, a 1/N₀² law with a large correction describes all nine windows and predicted the ninth. That is the order of the leading correction that [BBLM] found for the spacing distribution. For the coil sizes the same form failed the test. The coil sizes carry something that closes more slowly than the positions of the zeros do.

**What the test does not show:**
- **It does not prove a 1/N₀ law.** It shows that, of three extrapolations made in advance, the 1/N₀ one landed within its error and the other two did not.
- **It does not exclude every 1/N₀² law.** A form with further correction terms could be made to pass through all nine windows.
- **It says nothing about what the remainder is.**

**The next test.** The fits to all nine windows give these shortfalls at zero #10¹³ (N₀ = 26.69). We record them here before any scan at that height.
- **Flat length:** 0.0282 ± 0.0012 from a/N₀ + b/N₀², and 0.0213 ± 0.0007 from a/N₀² + b/N₀³.
- **Reach:** 0.0328 ± 0.0012 and 0.0245 ± 0.0008.
- **Gaps:** 0.0099 ± 0.0008 and 0.0083 ± 0.0005.

A window of 2 million coils there would have a standard error near 0.0016. For the coil sizes it would separate the two forms by about three standard errors.

**The plan for that window,** fixed before the scan:
- **Size:** 2,000,000 coils from zero #10¹³ on, in 20 runs of 100,000, made with the precise scan of section 2 (`scripts/precise_1e13.ps1`). The window is not extended or cut, whatever the first runs show.
- **Comparison:** measured minus predicted B for the two forms above, for flat length, for reach and, this time announced, for the gaps. The predictions are evaluated at the window's own N₀.
- **Also reported:** the same two forms fitted without the lowest window, and the remainder of section 9.3 at the new height. There is no announced prediction for the remainder.

Everything in this section up to here stood in the previous draft. Section 11 reports the test.

## 11. The second test, near zero #10¹³

Section 10 ended with two predictions each for flat length, reach and the gaps at zero #10¹³, and with a plan for the window there. This section reports that test (`analysis/prediction_test.py`, `results/z1e13_test.md`).

**What was fixed beforehand:**
- **The predictions.** They are listed at the end of section 10. The script recomputes them from the nine windows below zero #10¹³ alone, so the tested window cannot enter them.
- **The sample.** 2,000,000 coils from zero #10¹³, in 20 runs of 100,000. The plan was committed to the project's working repository before the scan started (commit 193f249, 24 November 2026). The public repository starts from a later snapshot and does not hold that history.

**What was changed:** nothing. The window was scanned once, at the planned size. While the scan was running, the B of its first run alone had been seen (2.1619, without an error bar).

**Table 10.** Zeta's B at zero #10¹³ (N₀ = 26.69) against the two predictions. The fourth column gives measured minus predicted B with its standard error and, in brackets, the ratio of the two. The last column repeats the comparison with both forms fitted without the lowest window, that is, to eight windows. Those were not the announced predictions.

| Size | Description | Predicted B | Measured minus predicted B | Same, fitted without the lowest window |
|---|---|---|---|---|
| Flat length | measured B = 2.1681 ± 0.0013 | | | |
| | a/N₀ + b/N₀² | 2.1653 | +0.0028 ± 0.0017 (+1.6) | +0.0027 ± 0.0018 (+1.5) |
| | a/N₀² + b/N₀³ | 2.1723 | −0.0042 ± 0.0015 (−2.8) | −0.0026 ± 0.0016 (−1.6) |
| | no shortfall at all | 2.1935 | −0.0255 ± 0.0015 (−17.0) | |
| Reach | measured B = 2.2474 ± 0.0015 | | | |
| | a/N₀ + b/N₀² | 2.2442 | +0.0032 ± 0.0018 (+1.7) | +0.0029 ± 0.0019 (+1.5) |
| | a/N₀² + b/N₀³ | 2.2525 | −0.0051 ± 0.0017 (−3.1) | −0.0033 ± 0.0017 (−1.9) |
| | no shortfall at all | 2.2770 | −0.0296 ± 0.0016 (−18.1) | |
| Gaps | measured B = 1.8403 ± 0.0011 | | | |
| | a/N₀ + b/N₀² | 1.8374 | +0.0030 ± 0.0013 (+2.3) | +0.0022 ± 0.0013 (+1.7) |
| | a/N₀² + b/N₀³ | 1.8390 | +0.0014 ± 0.0012 (+1.2) | +0.0013 ± 0.0012 (+1.1) |
| | no shortfall at all | 1.8473 | −0.0070 ± 0.0012 (−5.9) | |

The error of each difference combines the error of the tested window with the error of the prediction, as in Table 8.

![The two forms fitted to nine windows, and the tenth window](../results/fig6_second_test.png)

**Figure 6.** The second test for flat length. The two curves are the two-term forms fitted to the nine windows below zero #10¹³, and the grey bands are the standard errors of what they predict. The diamond is the tenth window, scanned afterwards. Only the upper heights are shown.

**What the second test shows for the coil sizes:**
- **The shortfall is still there, and it has shrunk again.** At N₀ = 26.69 it is 0.0255 ± 0.0015 for flat length, 17 standard errors from zero. From the ninth window to the tenth, B rose by 0.0038 ± 0.0021 for flat length and by 0.0044 ± 0.0022 for reach. Each step is about two standard errors, so the two highest windows alone show the rise only weakly.
- **The 1/N₀ form passes again.** The measured B is 1.6 standard errors from its prediction for flat length and 1.7 for reach.
- **The 1/N₀² form with its fitted correction misses again,** by 2.8 standard errors for flat length and 3.1 for reach. It had been refitted with the ninth window included, and zeta's B still came out below it.
- **Both tests went the same way, and the measurement fell between the two forms each time.** For flat length the measured B was above the 1/N₀ prediction by 1.0 standard errors at #10¹² and by 1.6 at #10¹³. It was below the 1/N₀² prediction by 3.2 and by 2.8. So the shortfall closes somewhat faster than the fitted 1/N₀ form says, and clearly more slowly than the fitted 1/N₀² form says.
- **The two tests are not independent evidence.** The predictions of the second were fitted with the window of the first included.
- **The curves of Figure 2 give the same picture one step further up.** They were fitted to the eight windows below zero #10¹² only. At #10¹³ the measured B is 1.9 standard errors above the 1/N₀ curve and 3.2 below the 1/N₀² curve for flat length, and 2.0 and 3.6 for reach. The third curve, the two-part picture with a fixed remainder, lies 6.0 standard errors below the measurement for flat length and 3.5 for reach.
- **Without the lowest window the second test does not decide.** With both forms fitted to the eight windows from zero #500,001 on, the measurement lies between them at about equal distance: +1.5 and −1.6 standard errors for flat length, +1.5 and −1.9 for reach. At #10¹² the same comparison had still gone against the 1/N₀² form, by 2.3 and 2.7 standard errors. So the choice between the two forms leans on the lowest window, as it did in sections 6 and 10.
- **The error bar holds up without the bootstrap.** The values of B (flat length) in the 20 runs have a standard deviation of 0.0044, which puts the error of their mean at 0.0010, against the bootstrap's 0.0013. The fitted drift of B from run to run is +0.00028 ± 0.00017 per run, which is 1.6 standard errors from zero (`results/precise_scan_1e13.md`).

**The gaps, announced this time:**
- **Measured:** B = 1.8403 ± 0.0011, a shortfall of 0.0070 ± 0.0012.
- **The form a/N₀² + b/N₀³** predicted 0.0083 ± 0.0005. The measured B is 1.2 standard errors above that prediction.
- **The form a/N₀ + b/N₀²** predicted 0.0099 ± 0.0008. The measured B is 2.3 standard errors above that prediction.
- **So the outcome of section 10 is repeated,** this time with the comparison announced: for the gaps the 1/N₀² form passes and the 1/N₀ form does not. The measured B is above both predictions, so the gap shortfall is closing a little faster than either form says.

**All ten windows together.** Table 11 repeats the fits of Tables 4 and 9 with the tenth window included.

**Table 11.** Fits of the shortfall d(N₀) to all ten windows. χ² values are followed by their degrees of freedom.

| Form | Flat length | Reach |
|---|---|---|
| d = c/N₀^α, α free | α = 0.90 (1σ range 0.85 to 0.95), χ² = 7.50 / 8 | α = 0.85 (0.81 to 0.90), χ² = 9.23 / 8 |
| d = c/N₀ | χ² = 11.31 / 9 | χ² = 19.05 / 9 |
| d = c/N₀² | χ² = 302.28 / 9 | χ² = 374.12 / 9 |
| d = a/N₀ + b/N₀² | a = 0.774 ± 0.045, b = −1.22 ± 0.53, χ² = 6.08 / 8 | a = 0.922 ± 0.048, b = −2.00 ± 0.57, χ² = 6.73 / 8 |
| d = a/N₀² + b/N₀³ | a = 21.20 ± 0.84, b = −152.0 ± 9.1, χ² = 23.08 / 8 | a = 24.62 ± 0.90, b = −180.1 ± 9.7, χ² = 29.64 / 8 |
| Zeta's limit left free, B = L − c/N₀ | L = 2.1901 ± 0.0020, which is 1.6σ below the CUE limit; χ² = 8.67 / 8 | L = 2.2706 ± 0.0022, 2.8σ below; χ² = 11.29 / 8 |
| Zeta's limit left free, B = L − c/N₀² | L = 2.1712 ± 0.0012, 16.5σ below; c = 4.65, χ² = 29.19 / 8 | L = 2.2503 ± 0.0013, 18.4σ below; c = 4.97, χ² = 33.94 / 8 |

- **The 1/N₀ form with a correction describes all ten windows** (χ² = 6.08 and 6.73 for 8 degrees of freedom). Its correction term has become smaller with each window added: for flat length b went from −2.21 with eight windows to −1.74 with nine and −1.22 ± 0.53 with ten.
- **The 1/N₀² forms fit poorly.** With a correction term, χ² = 23.08 for flat length (probability 0.0033) and 29.64 for reach. With a free level, 29.19 and 33.94.
- **The single power has moved up with each window:** 0.75, 0.84 and now 0.90 for flat length; 0.68, 0.79 and 0.85 for reach. A fitted power that keeps rising is what a sum of two or more terms looks like when it is read as one power. So we do not take 0.90 as a measured exponent. The data are consistent with a leading 1/N₀ term for the coil sizes, and they do not establish one.
- **A pure 1/N₀ law** is acceptable for flat length (χ² = 11.31 for 9 degrees of freedom, probability 0.255) and poor for reach (19.05, probability 0.025).
- **The strain on the limit has eased.** A 1/N₀ law with a free limit now lands 1.6 standard errors below the random-matrix value for flat length, where it was 2.8 with eight windows and 2.4 with nine. For reach it is 2.8, after 3.8 and 3.4.
- **The lowest window still matters.** Without it the single power is 0.94 (0.88 to 1.00) for flat length, and the two two-term forms give χ² = 5.69 and 9.96 (7 degrees of freedom). For reach they give 5.98 and 15.49.
- **The copula B is not described by any of these forms.** Its errors are smaller than those of B, and with ten windows the two two-term forms give χ² = 32.55 and 29.72 for flat length (8 degrees of freedom). A single power gives 1.00 (0.97 to 1.02), with χ² = 33.84.
- **The gaps.** The single power is 1.27 (1.18 to 1.37), after 0.97 with eight windows and 1.17 with nine. The form a/N₀² + b/N₀³ fits all ten windows (χ² = 5.12 for 8 degrees of freedom), with coefficients that have hardly moved since the eight-window fit: a = 7.60 ± 0.62 and b = −47.3 ± 6.7. The form a/N₀ + b/N₀² gives χ² = 16.34 (probability 0.038).

**The remainder at zero #10¹³.** Section 9.3 split the shortfall into the slow-wave part, which follows from random matrices alone, and a remainder. No prediction for the remainder had been announced.
- **On rebuilt coils** (Table 7): the remainder at #10¹³ is 0.0204 ± 0.0028, against a mean of 0.0327 ± 0.0013 in the eight windows below zero #10¹². The difference is −0.0123 ± 0.0021, which is 5.8 standard errors. At #10¹² the remainder was 0.0250 ± 0.0029.
- **On the true values of B:** B plus the slow-wave part is 2.1744 at #10¹³, against the level 2.1624 ± 0.0015 of the eight lower windows. That is +0.0120 ± 0.0020, or 6.0 standard errors. The remainder is 0.0192 ± 0.0017, against 0.0312 ± 0.0016 lower down and 0.0227 ± 0.0019 at #10¹². One level for all ten windows is ruled out (χ² = 65.0 for 9 degrees of freedom).
- **Reach now shows it too.** On rebuilt coils its remainder is 0.0245 ± 0.0029, which is 3.4 standard errors below the mean of the eight lower windows; at #10¹² it was 1.7. On the true values the difference is 3.5 standard errors, and one level for all ten windows fits poorly (χ² = 27.4 for 9 degrees of freedom, probability 0.0012).
- **So the remainder closes.** The level stretch between N₀ = 10 and 20 is followed by two lower values, each lower than the one before.
- **How fast it closes is still poorly determined.** A power law N₀^(−β) through the ten remainders gives β = 0.42 ± 0.12 for flat length and 0.13 ± 0.12 for reach. A single power is a poor description of a quantity that is level up to N₀ = 20 and falls after that.
- **The form that passed both tests runs a little high here as well.** The form a/N₀ + b/N₀², fitted to the eight lower windows and with the slow-wave part taken off, gives a remainder of 0.0228 at #10¹³. The measured one is 0.0192 ± 0.0017. This is the same difference as in the comparison with the curves of Figure 2 above, seen from another side, and not a separate finding.
- **The gaps.** Their remainder is nearly their whole shortfall. It is 0.0053 ± 0.0022 at #10¹³ on rebuilt positions, and a power law through the ten values gives β = 1.22 ± 0.22.

**What the two tests do not show:**
- **They do not prove a 1/N₀ law for the coil sizes.** Two extrapolations of the form a/N₀ + b/N₀² held, each within two standard errors, and both times the measurement lay on the same side of the prediction.
- **They do not exclude every 1/N₀² law.** A form with further correction terms could be made to pass through all ten windows. The fitted two-term form missed by about three standard errors each time, which is strong but not overwhelming, and without the lowest window it missed by less than two the second time.
- **They say nothing about what the remainder is.**

**The next test.** The fits to all ten windows give these shortfalls at zero #10¹⁴ (N₀ = 28.91). We record them here before any scan at that height.
- **Flat length:** 0.0253 ± 0.0010 from a/N₀ + b/N₀², and 0.0191 ± 0.0006 from a/N₀² + b/N₀³.
- **Reach:** 0.0295 ± 0.0010 and 0.0220 ± 0.0007.
- **Gaps:** 0.0083 ± 0.0007 and 0.0071 ± 0.0005.

**The plan, should that window be scanned:** 2,000,000 coils from zero #10¹⁴ on, in 20 runs of 100,000, with the precise scan (`scripts/precise_1e14.ps1`), not extended or cut. The comparison is the one of Table 10. For the coil sizes the two forms would lie about four standard errors apart. The scan would take about four hours on the PC used here.

Everything in this section up to here stood in the previous draft. Section 12 reports the test.

## 12. The third test, near zero #10¹⁴

Section 11 ended with two predictions each for flat length, reach and the gaps at zero #10¹⁴, and with a plan for the window there. This section reports that test (`analysis/prediction_test.py`, `results/z1e14_test.md`).

**What was fixed beforehand:**
- **The predictions.** They are listed at the end of section 11. The script recomputes them from the ten windows below zero #10¹⁴ alone, so the tested window cannot enter them.
- **The sample.** 2,000,000 coils from zero #10¹⁴, in 20 runs of 100,000.
- **Where both were recorded.** They stood in draft 4 of this note (24 November 2026). That draft was in the public repository before the scan.

**What was changed:** nothing. The window was scanned at the planned size.
- **The scan was started three times.** The first start was stopped by hand after eight minutes. The second ended after six minutes, for a reason we did not establish. Neither had written a data file, and no value of B had been seen. The third start ran through.
- **What had been seen before the test was computed:** the B of each of the 20 runs, which the scan's own summary lists (`results/precise_scan_1e14.md`).

**Table 12.** Zeta's B at zero #10¹⁴ (N₀ = 28.91) against the two predictions. The columns are those of Table 10. The last column repeats the comparison with both forms fitted without the lowest window, that is, to nine windows. Those were not the announced predictions.

| Size | Description | Predicted B | Measured minus predicted B | Same, fitted without the lowest window |
|---|---|---|---|---|
| Flat length | measured B = 2.1724 ± 0.0015 | | | |
| | a/N₀ + b/N₀² | 2.1682 | +0.0042 ± 0.0017 (+2.5) | +0.0039 ± 0.0017 (+2.3) |
| | a/N₀² + b/N₀³ | 2.1745 | −0.0021 ± 0.0016 (−1.3) | −0.0006 ± 0.0016 (−0.3) |
| | no shortfall at all | 2.1935 | −0.0211 ± 0.0016 (−12.9) | |
| Reach | measured B = 2.2525 ± 0.0016 | | | |
| | a/N₀ + b/N₀² | 2.2475 | +0.0051 ± 0.0018 (+2.8) | +0.0047 ± 0.0018 (+2.5) |
| | a/N₀² + b/N₀³ | 2.2550 | −0.0024 ± 0.0017 (−1.4) | −0.0007 ± 0.0017 (−0.4) |
| | no shortfall at all | 2.2770 | −0.0244 ± 0.0017 (−14.1) | |
| Gaps | measured B = 1.8425 ± 0.0011 | | | |
| | a/N₀ + b/N₀² | 1.8390 | +0.0035 ± 0.0013 (+2.8) | +0.0028 ± 0.0013 (+2.2) |
| | a/N₀² + b/N₀³ | 1.8402 | +0.0024 ± 0.0012 (+2.0) | +0.0022 ± 0.0012 (+1.8) |
| | no shortfall at all | 1.8473 | −0.0048 ± 0.0012 (−3.9) | |

The error of each difference combines the error of the tested window with the error of the prediction, as in Table 8.

![The two forms fitted to ten windows, and the eleventh window](../results/fig7_third_test.png)

**Figure 7.** The third test for flat length. The two curves are the two-term forms fitted to the ten windows below zero #10¹⁴, and the grey bands are the standard errors of what they predict. The diamond is the eleventh window, scanned afterwards. Only the upper heights are shown.

**What the third test shows for the coil sizes:**
- **The shortfall is still there, and it has shrunk again.** At N₀ = 28.91 it is 0.0211 ± 0.0016 for flat length, 13 standard errors from zero. From the tenth window to the eleventh, B rose by 0.0043 ± 0.0020 for flat length and by 0.0052 ± 0.0022 for reach.
- **This time the 1/N₀ form misses.** The measured B is 2.5 standard errors above its prediction for flat length and 2.8 for reach. The shortfall is smaller than that form said.
- **This time the 1/N₀² form with its fitted correction passes.** The measured B is 1.3 standard errors below its prediction for flat length and 1.4 for reach.
- **So the third test went the other way from the first two.** In all three the measurement fell between the two forms. In the first two it lay nearer the 1/N₀ form, and in the third nearer the 1/N₀² form.
- **The 1/N₀ form has been too low three times, by more each time.** For flat length the measured B was above its prediction by 1.0, 1.6 and 2.5 standard errors at #10¹², #10¹³ and #10¹⁴. For reach it was 1.1, 1.7 and 2.8. Each of these predictions came from a fresh fit that included the earlier test windows, and each fit was pulled the same way again.
- **The 1/N₀² form has been too high three times, by less each time.** For flat length the measured B was below its prediction by 3.2, 2.8 and 1.3 standard errors. For reach it was 3.7, 3.1 and 1.4.
- **The three tests are not independent evidence.** Each prediction was fitted with the windows of the earlier tests included.
- **The curves of Figure 2 give the same picture.** They were fitted to the eight windows below zero #10¹² only. At #10¹⁴ the measured B is 3.0 standard errors above the 1/N₀ curve and 2.0 below the 1/N₀² curve for flat length, and 3.3 and 2.2 for reach. In B that is 0.0059 above the one and 0.0033 below the other, where at #10¹² the measurement lay close to the 1/N₀ curve. The third curve, the two-part picture with a fixed remainder, lies 7.2 standard errors below the measurement for flat length and 5.3 for reach.
- **The lowest window does not change this outcome.** With both forms fitted to the nine windows from zero #500,001 on, the 1/N₀ form still misses, by 2.3 standard errors for flat length and 2.5 for reach. The 1/N₀² form then lands on the measurement: 0.3 and 0.4 standard errors.
- **The error bar holds up without the bootstrap.** The values of B (flat length) in the 20 runs have a standard deviation of 0.0051, which puts the error of their mean at 0.0011, against the bootstrap's 0.0015. The fitted drift of B from run to run is −0.00027 ± 0.00020 per run, which is 1.4 standard errors from zero (`results/precise_scan_1e14.md`).

**The gaps:**
- **Measured:** B = 1.8425 ± 0.0011, a shortfall of 0.0048 ± 0.0012.
- **The form a/N₀² + b/N₀³** predicted 0.0071 ± 0.0005. The measured B is 2.0 standard errors above that prediction.
- **The form a/N₀ + b/N₀²** predicted 0.0083 ± 0.0007. The measured B is 2.8 standard errors above that prediction.
- **So this time neither form passes cleanly.** The 1/N₀² form, which had predicted the ninth and the tenth window, is two standard errors off. The measured B was already above both predictions at #10¹³. The gap shortfall is closing faster than either form says.

**All eleven windows together.** Table 13 repeats the fits of Tables 4, 9 and 11 with the eleventh window included.

**Table 13.** Fits of the shortfall d(N₀) to all eleven windows. χ² values are followed by their degrees of freedom.

| Form | Flat length | Reach |
|---|---|---|
| d = c/N₀^α, α free | α = 0.95 (1σ range 0.91 to 1.00), χ² = 13.08 / 9 | α = 0.91 (0.87 to 0.95), χ² = 16.99 / 9 |
| d = c/N₀ | χ² = 14.13 / 10 | χ² = 21.45 / 10 |
| d = c/N₀² | χ² = 319.90 / 10 | χ² = 396.90 / 10 |
| d = a/N₀ + b/N₀² | a = 0.735 ± 0.042, b = −0.74 ± 0.50, χ² = 11.89 / 9 | a = 0.872 ± 0.045, b = −1.40 ± 0.53, χ² = 14.39 / 9 |
| d = a/N₀² + b/N₀³ | a = 21.32 ± 0.83, b = −153.5 ± 8.9, χ² = 23.74 / 9 | a = 24.77 ± 0.88, b = −181.9 ± 9.5, χ² = 30.43 / 9 |
| Zeta's limit left free, B = L − c/N₀ | L = 2.1925 ± 0.0017, which is 0.6σ below the CUE limit; χ² = 13.82 / 9 | L = 2.2739 ± 0.0018, 1.6σ below; χ² = 18.90 / 9 |
| Zeta's limit left free, B = L − c/N₀² | L = 2.1736 ± 0.0010, 16.6σ below; c = 5.00, χ² = 43.91 / 9 | L = 2.2532 ± 0.0011, 18.5σ below; c = 5.41, χ² = 53.21 / 9 |

- **The 1/N₀ form with a correction is still the better description of all eleven windows,** although its extrapolation has just missed. It gives χ² = 11.89 for flat length (9 degrees of freedom, probability 0.22) and 14.39 for reach (0.11). The form a/N₀² + b/N₀³ gives 23.74 (probability 0.0047) and 30.43 (0.00037).
- **How both can be true.** The test compares the eleventh window with a curve fitted to the other ten. Table 13 fits the curve to all eleven, and the 1/N₀ form can follow the new window by changing its coefficients. It has done so with every window added: for flat length the correction term b went from −2.21 with eight windows to −1.74, −1.22 and now −0.74 ± 0.50, and a went from 0.858 to 0.735. A form whose coefficients keep moving in one direction describes the data it has seen and cannot be trusted further up.
- **It is moving towards a pure 1/N₀ law.** With b at 1.5 standard errors from zero, the correction term is no longer needed for flat length. A pure 1/N₀ law fits the eleven windows (χ² = 14.13 for 10 degrees of freedom, probability 0.17). Its coefficient is 0.676, the same as on the first eight windows alone. For reach a pure 1/N₀ law remains poor (21.45, probability 0.018).
- **The single power has moved up again:** 0.75, 0.84, 0.90 and now 0.95 for flat length; 0.68, 0.79, 0.85 and 0.91 for reach. It has risen with every window, so we still do not take it as a measured exponent.
- **The strain on the limit is gone for flat length.** A 1/N₀ law with a free limit now lands 0.6 standard errors below the random-matrix value, after 2.8, 2.4 and 1.6. For reach it is 1.6, after 3.8, 3.4 and 2.8.
- **A 1/N₀² approach to a lower level is ruled out more firmly:** χ² = 43.91 and 53.21 for 9 degrees of freedom.
- **Without the lowest window the two forms cannot be told apart.** The single power is then 1.00 (0.95 to 1.06) for flat length and 0.97 (0.92 to 1.02) for reach. The two two-term forms give χ² = 10.60 and 9.97 for flat length (8 degrees of freedom), and 12.26 and 15.51 for reach. So the preference for the 1/N₀ form in Table 13 rests on the lowest window, as the earlier preferences did.
- **The copula B is not described by any of these forms.** With eleven windows the two two-term forms give χ² = 44.11 and 32.66 for flat length (9 degrees of freedom). A single power gives 1.02 (1.00 to 1.05), with χ² = 43.31.
- **The gaps.** The single power is 1.35 (1.27 to 1.45), after 0.97, 1.17 and 1.27. The form a/N₀² + b/N₀³ fits all eleven windows (χ² = 8.48 for 9 degrees of freedom), with a = 7.41 ± 0.61 and b = −45.0 ± 6.6. The form a/N₀ + b/N₀² does not (χ² = 23.54, probability 0.0051).

**The remainder at zero #10¹⁴.** No prediction for the remainder had been announced.
- **The slow-wave part** is 0.0050 ± 0.0008 there, which is 25% of the shortfall on rebuilt coils. The cut removes between five and six waves of the matrices of size 256.
- **On rebuilt coils** (Table 7): the remainder at #10¹⁴ is 0.0151 ± 0.0028, against a mean of 0.0327 ± 0.0013 in the eight windows below zero #10¹². The difference is −0.0176 ± 0.0021, which is 8.3 standard errors. At #10¹² the remainder was 0.0250 ± 0.0029 and at #10¹³ it was 0.0204 ± 0.0028. In this window the rebuilt B is 0.003 above the true one, more than in any lower window (section 9, Tool 1), so the value on the true B in the next item is the safer one.
- **On the true values of B:** B plus the slow-wave part is 2.1774 at #10¹⁴, against the level 2.1624 ± 0.0015 of the eight lower windows. That is +0.0150 ± 0.0021, or 7.2 standard errors. The remainder is 0.0161 ± 0.0018, against 0.0312 ± 0.0016 lower down, 0.0227 ± 0.0019 at #10¹² and 0.0192 ± 0.0017 at #10¹³. One level for all eleven windows is ruled out (χ² = 104.8 for 10 degrees of freedom).
- **Reach shows the same.** On rebuilt coils its remainder is 0.0164 ± 0.0030, which is 6.9 standard errors below the mean of the eight lower windows. On the true values the difference is 5.3 standard errors, and one level for all eleven windows is ruled out (χ² = 55.5 for 10 degrees of freedom).
- **So the remainder keeps closing, and it has about halved.** It was level between N₀ = 10 and 20, and each of the three windows above is lower than the one before.
- **How fast it closes is still poorly determined.** A power law N₀^(−β) through the eleven remainders gives β = 0.53 ± 0.11 for flat length and 0.26 ± 0.12 for reach. As in section 11, a single power is a poor description of a quantity that is level up to N₀ = 20 and falls after that.
- **The form of Figure 2 runs high here too.** The form a/N₀ + b/N₀², fitted to the eight lower windows and with the slow-wave part taken off, gives a remainder of 0.0220 at #10¹⁴. The measured one is 0.0161 ± 0.0018. This is the miss of that curve seen from another side, and not a separate finding.
- **The gaps.** Their remainder is 0.0029 ± 0.0022 at #10¹⁴ on rebuilt positions, and a power law through the eleven values gives β = 1.28 ± 0.21.

**What the three tests show, taken together:**
- **The shortfall closes.** It has fallen in every one of the three test windows, for flat length, for reach and for the gaps, and so has the unexplained remainder.
- **For the coil sizes the rate lies between the two fitted forms.** Three times the measurement fell between a/N₀ + b/N₀² and a/N₀² + b/N₀³. Neither form has predicted all three windows.
- **Neither two-term form is a safe guide further up.** The 1/N₀ form passed two tests and missed the third. The 1/N₀² form missed two and passed the third.

**What they do not show:**
- **They do not establish a 1/N₀ law, and they do not establish a 1/N₀² law.** After the first two tests the 1/N₀ form looked the better guide. The third test does not bear that out.
- **They do not exclude either family.** A pure 1/N₀ law still fits the eleven windows for flat length. A 1/N₀² law with further correction terms could be made to pass through them as well.
- **They say nothing about what the remainder is.**

**A next test.** The fits to all eleven windows give these shortfalls at zero #10¹⁵ (N₀ = 31.13). We record them here before any scan at that height.
- **Flat length:** 0.0228 ± 0.0009 from a/N₀ + b/N₀², and 0.0169 ± 0.0006 from a/N₀² + b/N₀³.
- **Reach:** 0.0266 ± 0.0009 and 0.0195 ± 0.0006.
- **Gaps:** 0.0070 ± 0.0007 and 0.0062 ± 0.0004.

No scan at that height is planned. It would take about three times as long as the one near zero #10¹⁴, which is about eleven hours on the PC used here. A window of 2 million coils would again separate the two forms by about four standard errors for the coil sizes.

## 13. Related work

We found no earlier study of B, of its dependence on height, or of its random-matrix value. The search covered the web, arXiv and zbMATH Open. It did not include MathSciNet, and three zbMATH topics could not be queried (details in `docs/literature.md`). We also asked on the question site MathOverflow on 24 November 2026 (https://mathoverflow.net/q/518185). After ten days no earlier study had been named. One comment recalled that the gap version had come up at a workshop, with no written source given, and that its random-matrix value had turned out not to be a simple calculation. The nearest work comes from three directions.

**The same object with a different question.** The reach Mₙ = max |ζ(½+it)| between consecutive zeros has a literature of its own:
- Conrey and Ghosh [CG] gave a mean value of ζ at its relative extrema on the critical line.
- Hall [H03, H06] bounded moments of Mₙ, including for gaps shorter than a given multiple of the average, and Steuding [S] continued that work.
- Milinovich [M] bounded the moments of ζ at its relative extrema.

None of these looks at how consecutive values of Mₙ are ordered.

**The same question about a different sequence.** Counting peaks or turning points of a sequence is a standard tool of time-series analysis [BS]. Tarnopolski [T] applied it to the normalised gaps between the first 10⁶ + 1 zeros and reported a fraction of turning points of 0.709. That is one number at one height, with no random-matrix comparison. We reproduce it in section 7.

**A neighbouring statistic: ratios of consecutive spacings.** In the physics literature a spacing is often compared with the one next to it through their ratio. Atas, Bogomolny, Giraud and Roux [ABGR] derived the distribution of the ratio of two consecutive level spacings for the classical random-matrix ensembles. Atas, Bogomolny, Giraud, Vivo and Vivo [ABGVV] calculated joint densities of such ratios. Both papers compare their formulas with zeros of zeta.
- **How it relates to B.** A gap is big exactly when the ratio on its left is above 1 and the ratio on its right is below 1. So the gap version of B (section 7) depends on two consecutive ratios at once, that is, on three consecutive gaps.
- **What we take from it.** The gap version belongs to a family of statistics for which analytic random-matrix results exist. Section 3 makes use of that: it calculates the limit, 1.8470, to set beside the simulated 1.8473 ± 0.0005. We did not come across this number in the literature we searched.
- **What it does not cover.** These papers are about spacings, not about the sizes of the coils. We checked their records and abstracts, not their full text, and neither abstract mentions the frequency of local maxima.

**Three consecutive zeros in another problem.** Farmer [F25] traces a second peak in the distribution of the zeros of the derivative of random characteristic polynomials to three consecutive zeros whose two gaps are both larger than average. There the two gaps are each compared with the average spacing, not with each other, so the event is a different one from a big gap.

**The zeros beyond the reach of random matrices.** That the zeros follow random-matrix statistics only up to a certain separation is known. Berry [Be] obtained, by semiclassical arguments, a formula for the variance of the number of zeros in an interval. It has the random-matrix form only for intervals much shorter than ln(E/2π)/(2π ln 2) mean spacings at height E; for much longer intervals the variance oscillates about a fixed level. He reports that zeros computed by Odlyzko near the 10¹²-th confirm the formula. Berry and Keating [BeK] give a short argument: the shortest "period" in the prime sum is log 2, so universality should break down beyond about log(t/2π)/log 2 mean spacings. That length is the wavelength of the prime-2 wave of section 9. What section 9 adds is a measurement of what this known difference does to B.

**Context for the size of the corrections.**
- Bogomolny, Bohigas, Leboeuf and Monastra [BBLM] showed that, to leading order, the nearest-neighbour spacing distribution of the zeros at height E deviates from its limit like that of unitary matrices of an effective size N_eff = ln(E/2π)/√(12Λ), with Λ = 1.57314….
- Bornemann, Forrester and Mays [BFM] showed that the corrections to CUE spacing distributions are of order 1/N².
- Nishigaki [N] treated the joint distribution of two consecutive spacings and their ratio.
- Farmer [F] describes "carrier waves": slow changes in the scale of ζ that persist over many zeros. They are a natural source of the positive correlations between neighbouring coil sizes.
- In style, this note follows the numerical study of Amzallag, Arguin, Bailey, Hui and Rao [AABHR].

## 14. Caveats and what would help

**Caveats:**
- **The limit is assumed, not shown.** We compare zeta with the large-N random-matrix value on the assumption that zeta's B tends to it. That is the standard expectation, but nothing proves it for this statistic. With all eleven windows, a pure 1/N₀ law with a free limit lands 0.6σ (flat length) and 1.6σ (reach) below the random-matrix value (Table 13). On eight windows it was 2.8σ and 3.8σ, so the data no longer hint at a different limit.
- **The tests are three windows, and the size of the first was changed.** For the first test the plan was 300,000 coils, and on those the test decides nothing. Its verdict rests on the extension to 2 million coils, which was fixed after one number from the first 100,000 coils had been seen (section 10 gives the details). The second and the third test were run exactly as planned (sections 11 and 12).
- **The margins are about three standard errors, and the tests disagree.** In the first two tests the fitted 1/N₀² form missed by about that much for the coil sizes and the 1/N₀ form passed. In the third the 1/N₀ form missed by 2.5 to 2.8 standard errors and the 1/N₀² form passed. Misses of that size are strong but not overwhelming. The tests are also not independent, because each prediction was fitted with the windows of the earlier tests.
- **The tests rule out extrapolations, not families.** The form a/N₀² + b/N₀³ was extended from N₀ ≤ 20 to 24.5, then refitted and extended to 26.7, and it missed both times. Refitted again and extended to 28.9, it passed, and the form a/N₀ + b/N₀² missed. Neither a 1/N₀ law nor a 1/N₀² law with further correction terms is excluded. At these heights the effective matrix size of [BBLM] is only 2 to 6, so slowly converging expansions are to be expected.
- **No single power has settled.** The fitted power for flat length rose from 0.75 to 0.84, 0.90 and 0.95 as the three highest windows were added, and for the gaps from 0.97 to 1.17, 1.27 and 1.35 (section 12). Whatever the true form is, a single power read off this range of heights is not it.
- **Two scanners.** The first eight windows and the three highest come from different programs. They agree on every coil of the window at #10¹⁰ (section 2). That is the evidence that the step between the eighth and the ninth window is not an artefact. At zeros #10¹³ and #10¹⁴ only the precise scan was run, and it was checked there against mpmath.
- **Section 9 rests on single runs.** It uses one sample of random matrices (size 256, about a million coils), one rebuilding depth (K = 64) and one placement of the cut (0.98 of the prime-2 frequency). The slow-wave part scales with the square of the cut, so a cut at 0.90 of that frequency would make it about a sixth smaller.
- **The split of section 9.3 says less than it seemed to.** The slow-wave part is a property of random matrices, and it stands. The remainder is only what is left, and its flatness over the first eight windows did not mean that it is constant (sections 10 to 12).
- **The rebuilt coils are an approximation.** They reproduce the true B to within 0.002, which is small beside the shortfall and about the size of its statistical errors.
- **The range of heights is short.** N₀ runs from 10 to 28.9, and each further unit needs zeros about 2.7 times higher.
- **The random-matrix limit depends mildly on how it is taken.** Reasonable choices span 2.1931 to 2.1942 for flat length (section 3). The fitted power moves by 0.01 between them. Only for the gaps is the limit confirmed by a calculation.
- **The lowest window is special.** It covers N₀ from 0.8 to 10.8, its first zeros are the least accurate, and some conclusions about the form of the approach change when it is dropped (sections 6 and 10 to 12). In particular, without it the second test does not separate the two fitted forms, and the fits to all eleven windows do not prefer either form. In section 9.3 its cut is set for the top of the window, so for the lower zeros in it some waves that zeta lacks are left in, and its slow-wave part is slightly underestimated.
- **The size measures are not independent evidence.** Flat length, 3D length and reach are computed from the same coils.
- **The errors looked slightly generous on eight windows.** The best fits there have χ² near 2.5 for 6 degrees of freedom, a little low. With eleven windows the best fits have χ² of 12 to 14 for 9 degrees of freedom, which is on the high side but acceptable.
- **The correlations of the random-matrix runs have no error bars of their own.** The error on the copula limit comes from the scatter between matrix sizes.
- **The hybrid model was tried in one form:** two weight functions, with primes independent of zeros. Other forms might behave differently. The same holds for the model of section 9.4.
- **The literature search was not exhaustive** (section 13).

**What would help:**
- **A window near zero #10¹⁵.** The precise scan has no height limit of its own; its cost per coil grows like the square root of the height. Section 12 lists what the fits to all eleven windows predict there. Each further factor of ten in the zero number costs about three times as much and adds only 2.2 to N₀, so this route gains height slowly. Three such steps have not settled the rate, and a fourth may not either.
- **More coils lower down.** The choice between the forms leans on the lowest window, and the windows between zeros #3×10⁸ and #10¹⁰ have 100,000 to 300,000 coils each, with errors two to four times those of the three highest windows. Scanning them to 2 million coils with the precise scan should cost much less than the window near zero #10¹⁴ did, and would tighten every fit.
- **An explanation of the remainder.** By section 9 the unexplained part sits where zeta has a few separate prime waves and a random matrix has a continuous range. The arithmetic corrections to the correlations of the zeros [BK] describe that difference, so a prediction of B from them would be the natural test. It would also have to give the rate at which the shortfall closes.
- **Theory for the gap statistic.** The joint distribution of consecutive spacings is known for random matrices, and its finite-size corrections have been worked out [BFM, N]. A prediction for the gap version of B from the same arithmetic corrections could be compared directly with section 7. It is the simpler case, since the slow waves play almost no part in it (section 9.3). It also depends only on two consecutive spacing ratios, and joint densities of such ratios have been calculated for random matrices [ABGVV]. The random-matrix side of that comparison is already exact (section 3). What is missing is the zeta side: the size of the arithmetic corrections.
- **Odlyzko's published correlations of consecutive spacings** (*Mathematics of Computation* 48 (1987) 273–308) would be a useful cross-check of section 7. We could not retrieve the paper while preparing this draft.

## 15. Reproducing the numbers

Every number in this note comes from a file in `results/`, written by a script in `analysis/`. `python analysis/check_note.py` looks up each number quoted here among those files.

| What | Command | Output in `results/` |
|---|---|---|
| Zeta scans, first eight windows | `scripts\run_phase2.ps1` | CSV files in `data\`; `phase2_spotcheck.txt` |
| Precise scan near zero #10¹² | `scripts\precise_1e12.ps1` (runs `analysis/precise_scan.py` and `analysis/precise_summary.py`) | CSV files in `data\`; `precise_scan_1e12.md`, one report per run in `precise_1e12/` |
| Precise scan near zero #10¹³ | `scripts\precise_1e13.ps1` (the same, 74 minutes) | CSV files in `data\`; `precise_scan_1e13.md`, one report per run in `precise_1e13/` |
| Precise scan near zero #10¹⁴ | `scripts\precise_1e14.ps1` (the same, 203 minutes) | CSV files in `data\`; `precise_scan_1e14.md`, one report per run in `precise_1e14/` |
| The precise scan against ZetaCoils at zero #10¹⁰ | `analysis/precise_scan.py --compare` | `precise_scan_check_1e10.md` |
| ZetaCoils near zero #10¹² (cross-check only) | `scripts\run_1e12.ps1` | CSV files in `data\` |
| Precision checks | `analysis/spotcheck.py` | `spotcheck_existing.txt`, `spotcheck_low.txt` |
| Statistics per window | `analysis/stats.py --size flat\|3d\|reach\|gap` | `phase2_flat.json`, `phase2_3d.json`, `phase2_reach.json`, `phase2_gap.json` |
| Block-size check | `analysis/stats.py --block 500\|1000\|5000` | `block_sensitivity.txt` |
| Random matrices | `analysis/cue.py`, `analysis/cue_merge.py` | `cue.json` |
| Random-matrix limits | `analysis/cuelimit.py` | `cue_limit.md` |
| Zeta against CUE | `analysis/compare.py` | `phase2_compare_*.md` |
| Fits of the shortfall | `analysis/fit_alpha.py` | `phase2_alpha_*.md`, `phase2_alpha_cop_*.md` |
| Correlations and the copula | `analysis/copula_compare.py` | `phase2_copula_*.md` |
| Turning points of the gaps | `analysis/turning_points.py` | `turning_points_1m.txt` |
| Hybrid model | `analysis/hybrid.py`, `analysis/hybrid_report.py` | `hybrid_scan.json`, `hybrid_report_*.md`, `hybrid_check.txt` |
| Coils rebuilt from the nearest zeros | `analysis/zeros_only.py` | `zeros_only.md`, `zeros_only.json` |
| The same filter on zeta and on random matrices | `analysis/spectral_filter.py` | `spectral_filter.md`, `spectral_filter.json` |
| Slow waves removed from random matrices | `analysis/slow_wave_cut.py` | `slow_wave_cut.md`, `slow_wave_cut.json` |
| Random matrices with prime waves put in | `analysis/prime_transplant.py` | `prime_transplant.md`, `prime_transplant.json` |
| The gap value for random matrices, calculated | `analysis/gap_exact.py` (about ten minutes) | `gap_exact.md`, `gap_exact.json` |
| ZetaCoils accuracy at zero #10¹², 2,000 coils | `analysis/accuracy_check.py` | `accuracy_1e12.md` |
| The precise scan against a 30-digit reference at zero #10¹³, 48 coils | `analysis/accuracy_check.py --precise` | `accuracy_1e13.md` |
| The same at zero #10¹⁴, 48 coils (2 hours 48 minutes) | `analysis/accuracy_check.py --precise` | `accuracy_1e14.md` |
| Test of the predictions for zero #10¹² | `analysis/prediction_test.py` | `z1e12_test.md` (planned sample), `z1e12x_test.md` (whole window) |
| Test of the predictions for zero #10¹³ | `analysis/prediction_test.py --test-from 10000000000000` | `z1e13_test.md` |
| Test of the predictions for zero #10¹⁴ | `analysis/prediction_test.py --test-from 100000000000000` | `z1e14_test.md` |
| Figures | `analysis/figures.py` | `fig1_overview.png` to `fig7_third_test.png` |

`scripts\analyze.ps1` reruns everything from "Statistics per window" down to "Hybrid model", the three tests of the predictions and the figures, from the data already on disk. It does not rerun the random-matrix and hybrid simulations, or the four scripts of section 9, which take between a quarter of an hour and about an hour each.

## References

All entries were checked against a primary record (Crossref, arXiv or zbMATH); `docs/literature.md` says how.

- **[AABHR]** E. Amzallag, L.-P. Arguin, E. Bailey, K. Hui, R. Rao, "Evidence of random matrix corrections for the large deviations of Selberg's central limit theorem", *Experimental Mathematics* 33(1) (2024) 123–135. arXiv:2104.07403.
- **[ABGR]** Y. Y. Atas, E. Bogomolny, O. Giraud, G. Roux, "Distribution of the ratio of consecutive level spacings in random matrix ensembles", *Physical Review Letters* 110 (2013) 084101. arXiv:1212.5611.
- **[ABGVV]** Y. Y. Atas, E. Bogomolny, O. Giraud, P. Vivo, E. Vivo, "Joint probability densities of level spacing ratios in random matrices", *J. Phys. A: Math. Theor.* 46 (2013) 355204. arXiv:1305.7156.
- **[BBLM]** E. Bogomolny, O. Bohigas, P. Leboeuf, A. G. Monastra, "On the spacing distribution of the Riemann zeros: corrections to the asymptotic result", *J. Phys. A: Math. Gen.* 39 (2006) 10743–10754. arXiv:math/0602270.
- **[Be]** M. V. Berry, "Semiclassical formula for the number variance of the Riemann zeros", *Nonlinearity* 1(3) (1988) 399–407.
- **[BeK]** M. V. Berry, J. P. Keating, "The Riemann zeros and eigenvalue asymptotics", *SIAM Review* 41(2) (1999) 236–266.
- **[BFM]** F. Bornemann, P. J. Forrester, A. Mays, "Finite size effects for spacing distributions in random matrix theory: circular ensembles and Riemann zeros", *Studies in Applied Mathematics* 138(4) (2017) 401–437. arXiv:1608.04638.
- **[BK]** E. B. Bogomolny, J. P. Keating, "Gutzwiller's trace formula and spectral statistics: beyond the diagonal approximation", *Physical Review Letters* 77 (1996) 1472–1475.
- **[Bo]** F. Bornemann, "On the numerical evaluation of Fredholm determinants", *Mathematics of Computation* 79 (2010) 871–915. arXiv:0804.2543.
- **[BoS]** A. Borodin, A. Soshnikov, "Janossy densities. I. Determinantal ensembles", *Journal of Statistical Physics* 113 (2003) 595–610. arXiv:math-ph/0212063.
- **[BS]** C. Bandt, F. Shiha, "Order patterns in time series", *Journal of Time Series Analysis* 28(5) (2007) 646–665.
- **[CGi]** D. Cheng, J. Ginos, "Local maxima of discrete Gaussian processes: exact distributions and infill limits", arXiv:2610.27687 (2026).
- **[CG]** J. B. Conrey, A. Ghosh, "A mean value theorem for the Riemann zeta-function at its relative extrema on the critical line", *J. London Math. Soc.* (2) 32 (1985) 193–202.
- **[CS]** J. B. Conrey, N. C. Snaith, "Applications of the L-functions ratios conjectures", *Proc. London Math. Soc.* 94(3) (2007) 594–646.
- **[F]** D. W. Farmer, "Currently there are no reasons to doubt the Riemann Hypothesis", arXiv:2211.11671 (2022).
- **[F25]** D. W. Farmer, "The bimodal distribution in the derivative of unitary polynomials", arXiv:2502.13384 (2025).
- **[GHK]** S. M. Gonek, C. P. Hughes, J. P. Keating, "A hybrid Euler–Hadamard product for the Riemann zeta function", *Duke Mathematical Journal* 136(3) (2007) 507–549. arXiv:math/0511182.
- **[H03]** R. R. Hall, "On the extreme values of the Riemann zeta-function between its zeros on the critical line", *J. Reine Angew. Math.* 560 (2003) 29–41.
- **[H06]** R. R. Hall, "Extreme values of the Riemann zeta-function on short zero intervals", *Acta Arithmetica* 121(3) (2006) 259–273.
- **[K]** H. R. Künsch, "The jackknife and the bootstrap for general stationary observations", *Annals of Statistics* 17(3) (1989) 1217–1241.
- **[KS]** J. P. Keating, N. C. Snaith, "Random matrix theory and ζ(1/2+it)", *Communications in Mathematical Physics* 214 (2000) 57–89.
- **[M]** M. B. Milinovich, "Moments of the Riemann zeta-function at its relative extrema on the critical line", *Bull. London Math. Soc.* 43(6) (2011) 1119–1129. arXiv:1106.1154.
- **[Me]** F. Mezzadri, "How to generate random matrices from the classical compact groups", *Notices of the AMS* 54 (2007) 592–604. arXiv:math-ph/0609050.
- **[MP]** The mpmath development team, mpmath: a Python library for arbitrary-precision floating-point arithmetic, version 1.3.0. https://mpmath.org
- **[N]** S. M. Nishigaki, "Distributions of consecutive level spacings of circular unitary ensemble and their ratio: finite-size corrections and Riemann ζ zeros", arXiv:2507.10193 (2025).
- **[S]** J. Steuding, "Simple zeros and extreme values of the Riemann zeta-function on the critical line with respect to the zero-spacing", *J. Ramanujan Math. Soc.* 22(1) (2007) 15–33.
- **[Sh]** W. F. Sheppard, "On the application of the theory of error to cases of normal distribution and normal correlation", *Phil. Trans. R. Soc. London A* 192 (1899) 101–167.
- **[T]** M. Tarnopolski, "Analytical representation of Gaussian processes in the 𝒜–𝒯 plane", *Physical Review E* 100 (2019) 062144. arXiv:1910.14018.

## Contributions

- **Carlos Rafael Gomez Viramontes** conceived the project. The picture of ζ(½+it) as a corkscrew of coils, the definition of a big coil and the statistic B come from his zeta corkscrew project, and the ZetaCoils scanner that produced the first eight windows is part of that project. He directed the work, decided what to pursue, and is responsible for the content.
- **Claude** (AI models made by Anthropic, used through Claude Code and an earlier chat session) wrote the analysis code in this repository, including the precise scanner used near zeros #10¹², #10¹³ and #10¹⁴, ran the scans and simulations, carried out the literature search and the reference checks, did the statistical analysis, and drafted the text and figures.
