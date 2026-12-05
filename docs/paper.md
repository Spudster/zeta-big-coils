# Big coils of the Riemann zeta function

**How often is a coil of ζ(½+it) larger than both of its neighbours?**

**Carlos Rafael Gomez Viramontes**

Short version · 5 December 2026 · prepared with Claude (Anthropic); see *Contributions* at the end.

This is the version for submission. The full record of the work is `docs/note.md` in the same repository: every check, every fit, the negative results in detail, and the commands that reproduce each number. References of the form "note §9" point to it.

## Abstract

Between consecutive zeros, ζ(½+it) traces a loop in the complex plane, which we call a coil. A coil is *big* if it is longer than both of its neighbours, and B is the average number of other coils between two consecutive big ones. Independent sizes would give exactly 2. From 10.2 million coils in eleven windows between the first zero and zero number 10¹⁴, we find that B rises from 2.129 to 2.172. For characteristic polynomials of random unitary matrices we measure 2.1935 ± 0.0007, and zeta is below that at every height. The shortfall shrinks as the height N₀ = ln(t/2π) grows. To find out how fast, we three times wrote down what competing fits predicted for a higher window and only then scanned it, with 2 million coils each time: near zero numbers 10¹², 10¹³ and 10¹⁴. Each time the measurement fell between a fitted 1/N₀ form and a fitted 1/N₀² form. In the first two tests the 1/N₀ form was 1.0 and 1.6 standard errors away and the 1/N₀² form 3.2 and 2.8. In the third it was the other way round: 2.5 and 1.3. So the shortfall closes faster than the fitted 1/N₀ form says and more slowly than the fitted 1/N₀² form says, and its rate remains open. For the gaps between zeros, used as a control, the 1/N₀² form predicted the first two windows and was 2.0 standard errors off at the third, and there the random-matrix value can also be calculated, which confirms the simulation. One part of the shortfall is explained. The zeros of zeta are displaced from even spacing by waves, one for each prime, and none is slower than the wave of the prime 2, while the eigenvalues of random matrices carry waves of every length. Removing from random matrices the waves that zeta cannot have accounts for 48% of the shortfall in the lowest window and 20% to 25% in the four highest, with nothing fitted to zeta. The remainder is unexplained, and it shrinks with height too. We found no earlier study of this statistic.

## 1. The statistic

Write ζ(½+it) = Z(t)·e^(−iθ(t)), where Z is Hardy's real-valued function and θ is the Riemann–Siegel theta function. Let γ₁ < γ₂ < … be the heights of the zeros on the critical line. As t runs from γₖ to γₖ₊₁, the point ζ(½+it) leaves the origin, draws a loop in the complex plane and returns to the origin. We call that loop **coil k**.

Each coil gets a size. We use two, and one control:

- **Flat length:** the length of the loop in the complex plane. This is the main measure.
- **Reach:** the largest value of |ζ(½+it)| on the coil. This is the quantity Mₙ studied by Hall [H03, H06].
- **Gap** (control): the distance γₖ₊₁ − γₖ, multiplied by the local density of zeros so that its average is 1.

A coil is **big** if its size is strictly greater than the sizes of both neighbouring coils. There is no threshold: "big" means a local maximum of the sequence of sizes. Let p be the fraction of coils that are big. Our statistic is

**B = the average number of coils that are not big between two consecutive big coils = 1/p − 1.**

Two facts frame what follows:

- **Independent sizes give exactly B = 2.** Among three consecutive coils with independent, identically distributed sizes, each is equally likely to be the largest, so p = 1/3. Any departure from 2 measures how the sizes of nearby coils depend on each other.
- **Height is measured by N₀ = ln(t/2π).** Near height t the zeros have density N₀/2π. In comparisons with random matrices, N₀ plays the role of the matrix size [KS].

Nothing here bears on the Riemann hypothesis. The statistic describes zeros on the critical line, which is all our scans look for.

**Earlier work.** We found no study of B, of its dependence on height, or of its random-matrix value. The search covered the web, arXiv and zbMATH Open, but not MathSciNet. We also asked on MathOverflow in November 2026 (https://mathoverflow.net/q/518185). After ten days no earlier study had been named. One comment recalled that the gap version had come up at a workshop, with no written source given, and that its random-matrix value had turned out not to be a simple calculation. The nearest work comes from three directions:

- **The same object with a different question.** The reach Mₙ has a literature of its own: Conrey and Ghosh [CG], Hall [H03, H06], Steuding [S] and Milinovich [M] study its mean values and moments. None looks at how consecutive values are ordered.
- **The same question about a different sequence.** Counting peaks of a sequence is a standard tool of time-series analysis [BS]. Tarnopolski [T] applied it to the gaps between the first 10⁶ + 1 zeros and reported a fraction of turning points of 0.709. Our count for the same sequence is 0.7092.
- **A neighbouring statistic.** Physicists compare a spacing with the one next to it through their ratio. Atas, Bogomolny, Giraud and Roux [ABGR] derived the distribution of that ratio for the classical random-matrix ensembles, and Atas et al. [ABGVV] calculated joint densities of such ratios. Both compare with zeros of zeta. A gap is big exactly when the ratio on its left is above 1 and the ratio on its right is below 1, so the gap version of B (section 6) depends on two consecutive ratios at once and belongs to that family of statistics. The coil sizes do not. Section 3 calculates the random-matrix value of the gap version. Three consecutive zeros also appear in Farmer's account [F25] of a second peak in the distribution of the zeros of the derivative of random characteristic polynomials. There the two gaps are each compared with the average spacing, not with each other.

## 2. Data

**Windows.** The data are 10.2 million coils in eleven windows, from the first zero to zero number 10¹⁴ (Table 1). The lowest window is wide in units of N₀; the others are narrow.

**Two scanners.** Both evaluate Z(t) with the Riemann–Siegel formula and its first correction term, find zeros as sign changes on a grid, refine them by bisection, and sample each coil at 64 equal steps in t.

- **The first eight windows** come from a C# program in double precision. Its zeros agree with `zetazero` from mpmath [MP] to between 4×10⁻⁷ and 2.4×10⁻⁶ in every file from zero #500,001 upwards. The first zeros of the lowest window are less accurate, but always within 0.2% of the local spacing.
- **Double precision fails near zero #10¹².** The phases t·ln n of the sum are then about 3×10¹² radians, which a double holds to about 5×10⁻⁴, so Z carries rounding noise of about 10⁻³. Where two zeros lie very close together, |Z| between them is smaller than that noise and the scanner counts zeros that are not there. In 300,000 coils its own count check failed seven times, and 3,797 of its rows are mislabeled.
- **The three highest windows** come from a second program that removes the noise at its source. It writes t = t₀ + d with t₀ a whole number, reduces t₀·ln n modulo 2π in integer arithmetic, and computes only the small part that depends on d in double precision.

**Checks of the second program:**

- **Against mpmath at 30 digits:** Z agrees to 1.1×10⁻¹⁰ near zero #10¹², to 8.6×10⁻¹² near zero #10¹³ and to 7.0×10⁻¹² near zero #10¹⁴, at more than a hundred random points each.
- **Against the first program where that one works:** on all 100,000 coils of the window at zero #10¹⁰ every row agrees, and every coil that can be classified comes out the same in both, big or not big.
- **Zero count:** it checks its numbering against the smooth counting function. Over each window the mean offset of a block of 500 zeros never exceeds 0.0070.
- **Zero numbers at #10¹³ and #10¹⁴:** mpmath's `zetazero` finds zero number 10¹³ within 1.9×10⁻⁴ of the first zero of its window, where the mean spacing is 0.2354, and zero number 10¹⁴ within 1.3×10⁻³, where the mean spacing is 0.2174.

**Errors.** Neighbouring coils are correlated, so standard errors come from a moving-block bootstrap [K] with blocks of 1,000 coils. Each of the three highest windows consists of 20 runs of 100,000 coils. The scatter between the runs gives ±0.0015, ±0.0010 and ±0.0011 for flat length, against the bootstrap's ±0.0016, ±0.0013 and ±0.0015.

**Table 1.** B for zeta in the eleven windows (± one standard error), and the correlation r of section 4 for flat length.

| First zero | Coils | N₀ | B, flat length | B, reach | B, gap | r |
|---|---|---|---|---|---|---|
| 1 | 500,000 | 9.94 | 2.1290 ± 0.0022 | 2.2059 ± 0.0024 | 1.8190 ± 0.0016 | 0.4314 |
| 500,001 | 500,000 | 11.19 | 2.1356 ± 0.0024 | 2.2114 ± 0.0026 | 1.8212 ± 0.0018 | 0.4277 |
| 10⁷ | 1,000,000 | 13.63 | 2.1430 ± 0.0020 | 2.2195 ± 0.0021 | 1.8245 ± 0.0015 | 0.4224 |
| 3×10⁷ | 500,000 | 14.61 | 2.1426 ± 0.0029 | 2.2201 ± 0.0031 | 1.8250 ± 0.0020 | 0.4201 |
| 10⁸ | 1,000,000 | 15.74 | 2.1471 ± 0.0020 | 2.2247 ± 0.0021 | 1.8277 ± 0.0016 | 0.4183 |
| 3×10⁸ | 300,000 | 16.76 | 2.1517 ± 0.0036 | 2.2316 ± 0.0040 | 1.8307 ± 0.0026 | 0.4159 |
| 10⁹ | 300,000 | 17.90 | 2.1555 ± 0.0036 | 2.2299 ± 0.0039 | 1.8351 ± 0.0025 | 0.4139 |
| 10¹⁰ | 100,000 | 20.08 | 2.1531 ± 0.0062 | 2.2269 ± 0.0069 | 1.8376 ± 0.0047 | 0.4121 |
| 10¹² | 2,000,000 | 24.48 | 2.1642 ± 0.0016 | 2.2430 ± 0.0016 | 1.8380 ± 0.0010 | 0.4066 |
| 10¹³ | 2,000,000 | 26.69 | 2.1681 ± 0.0013 | 2.2474 ± 0.0015 | 1.8403 ± 0.0011 | 0.4043 |
| 10¹⁴ | 2,000,000 | 28.91 | 2.1724 ± 0.0015 | 2.2525 ± 0.0016 | 1.8425 ± 0.0011 | 0.4028 |
| **Random matrices, limit** | | | **2.1935 ± 0.0007** | **2.2770 ± 0.0007** | **1.8473 ± 0.0005** | **0.3903** |

## 3. The random-matrix benchmark

For a Haar-distributed N×N unitary matrix with eigenangles θ₁ < … < θ_N, the characteristic polynomial Λ(x) = ∏ₖ (1 − e^(i(θₖ − x))) vanishes exactly at the eigenangles, as ζ(½+it) does at its zeros. A coil is the curve Λ(x) for x between two consecutive eigenangles, and its flat length, reach and gap are defined as for zeta. This family of matrices is the circular unitary ensemble, CUE.

We drew the matrices with the QR recipe of Mezzadri [Me], for 20 sizes from N = 2 to 96: about 400,000 coils for each of 17 sizes, and about 3 million for each of N = 48, 64 and 96.

**The limit.** For coil sizes B rises towards its limit roughly like 1/N², the order expected for finite-size corrections to local CUE statistics [BFM]. At N = 12 it is 2.1884 ± 0.0027 for flat length. We take the limit to be the intercept of the fit B(N) = B∞ + b/N² over N ≥ 12, which gives the last row of Table 1. Other reasonable ways of taking the limit give between 2.1931 and 2.1942 for flat length. The gap statistic approaches its limit from above and much faster.

**A calculated check.** For the gap statistic the random-matrix value need not be simulated. The eigenangles form a determinantal point process, so the joint density of three consecutive gaps is a Jánossy density of that process [BoS], built from the sine kernel in the limit of large N. Integrating it numerically [Bo] over the region where the middle gap is the largest gives the probability that a gap is big.

- **The limit:** p = 0.351245, so B = 1.8470. The simulation gave 1.8473 ± 0.0005.
- **Size by size:** against the calculated values, the 18 simulated sizes from N = 4 to 96 have χ² = 13.6. The calculated B lies 0.0034 above its limit at N = 6 and 0.00017 at N = 12.
- **A check of the calculation:** for N = 4, integrating the density of the four eigenangles directly gives the same probability to ten digits.
- **The tables keep the simulated limit,** because the predictions of section 5 were made with it. The calculated one would lower each gap shortfall by 0.0003.

## 4. Zeta falls short of random matrices

![B for random matrices against matrix size, with zeta placed at two candidate sizes](../results/fig1_overview.png)

**Figure 1.** B (flat length) for random unitary matrices against matrix size, with the eleven zeta windows placed at N₀ and at the effective size of [BBLM].

- **B is above 2 and rises slowly with height:** from 2.1290 ± 0.0022 to 2.1724 ± 0.0015 for flat length.
- **It stays below the random-matrix limit at every height.** The shortfall for flat length falls from 0.0646 in the lowest window to 0.0211 in the highest. For reach it falls from 0.0711 to 0.0244.
- **Neither standard identification of zeta with a matrix size describes B** (Figure 1). Placed at N = N₀, zeta lies below the random-matrix curve: its values of B are those of matrices of size 4.8 to 8.1. Placed at the effective size of Bogomolny, Bohigas, Leboeuf and Monastra [BBLM], which is 2.3 to 6.7 here, it lies above the curve. That effective size was derived for the spacing distribution, to leading order, so this is no contradiction.

**Most of B is neighbour correlation.** Suppose the logarithms of the sizes formed a stationary Gaussian sequence with correlation ρ₁ between neighbours and ρ₂ between next-neighbours. A coil is big when the two differences "this coil minus its left neighbour" and "this coil minus its right neighbour" are both positive. Those differences have correlation

r = (1 − 2ρ₁ + ρ₂) / (2(1 − ρ₁)),

and Sheppard's formula [Sh] gives p = 1/4 + arcsin(r)/(2π). The same expression appears in the time-series literature [BS] and, in this form, in Cheng and Ginos [CGi].

- **This formula reproduces 89% to 97% of zeta's B − 2** for flat length, from the two measured correlations alone. So B is, for the most part, a compact reading of the short-range correlations of coil sizes. That limits how new the statistic is, and we say so plainly.
- **The quantity to compare is r, not ρ₁.** In random matrices ρ₁ keeps growing with N, from +0.1619 at N = 12 to +0.4574 at N = 96, while r stays put: 0.3940 and 0.3906, with limit 0.3903.
- **Zeta's r is higher and falls slowly towards that value** (Table 1): from 0.4314 to 0.4028. This difference carries the whole shortfall: computed from the correlations alone, the shortfall is 94% to 112% of the measured one.

In plain terms: in zeta, the drop from a coil to its left neighbour and the drop to its right neighbour are more alike than in random matrices, by an amount that shrinks with height. This describes the shortfall. It does not explain it.

## 5. How fast does the shortfall close? Three tests fixed in advance

Write d(N₀) for the shortfall: the random-matrix limit minus zeta's B. The error of the limit is the same for all windows, so it enters every fit as a shared offset.

**What the first eight windows could not decide.** Fitted to the windows below zero #10¹², three descriptions were all acceptable:

- **d = a/N₀ + b/N₀²,** a 1/N₀ law with a correction (χ² = 2.44 for 6 degrees of freedom, flat length);
- **d = a/N₀² + b/N₀³,** a 1/N₀² law with a large correction (χ² = 6.87);
- **a 1/N₀² approach to a level below the random-matrix limit,** which section 7 seemed to support.

A pure 1/N₀² law ending at the random-matrix limit was already ruled out (χ² = 172.58 for 7 degrees of freedom).

**The first test.** The three descriptions separate higher up. We wrote down what each predicts at zero #10¹² and then scanned the window there. The plan was 300,000 coils. The window was extended to 2 million after one number, the B of the first 100,000 coils, had been seen, and before any statistics were computed. On the planned sample alone the test decides nothing (note §10).

**The second test.** We then fitted the two two-term forms to all nine windows, recorded their predictions for zero #10¹³, and fixed the sample beforehand: 2 million coils, not to be extended or cut. That plan was committed to the project's working repository before the scan started (commit 193f249, 24 November 2026), and the window was scanned once. The public repository starts from a later snapshot and does not hold that history.

**The third test.** We fitted the two forms to all ten windows and recorded their predictions for zero #10¹⁴, with the same plan: 2 million coils, not to be extended or cut. Predictions and plan stood in the previous version of this paper and of the note, which were in the public repository before the scan. The window was scanned at the planned size.

**Table 2.** The three tests. Each prediction is the B that a form, fitted only to the windows below the tested one, gives at the height of the tested window. In brackets: measured minus predicted B, in standard errors of that difference.

| Tested window | Size | Measured B | a/N₀ + b/N₀² | a/N₀² + b/N₀³ | Level below the limit |
|---|---|---|---|---|---|
| Zero #10¹², N₀ = 24.48, predicted from 8 windows | Flat length | 2.1642 ± 0.0016 | 2.1621 (+1.0) | 2.1700 (−3.2) | 2.1558 (+3.9) |
| | Reach | 2.2430 ± 0.0016 | 2.2406 (+1.1) | 2.2500 (−3.7) | 2.2380 (+2.1) |
| | Gap (not announced) | 1.8380 ± 0.0010 | 1.8350 (+2.1) | 1.8376 (+0.3) | |
| Zero #10¹³, N₀ = 26.69, predicted from 9 windows | Flat length | 2.1681 ± 0.0013 | 2.1653 (+1.6) | 2.1723 (−2.8) | |
| | Reach | 2.2474 ± 0.0015 | 2.2442 (+1.7) | 2.2525 (−3.1) | |
| | Gap | 1.8403 ± 0.0011 | 1.8374 (+2.3) | 1.8390 (+1.2) | |
| Zero #10¹⁴, N₀ = 28.91, predicted from 10 windows | Flat length | 2.1724 ± 0.0015 | 2.1682 (+2.5) | 2.1745 (−1.3) | |
| | Reach | 2.2525 ± 0.0016 | 2.2475 (+2.8) | 2.2550 (−1.4) | |
| | Gap | 1.8425 ± 0.0011 | 1.8390 (+2.8) | 1.8402 (+2.0) | |

![Zeta's B against height with the curves fitted to the first eight windows](../results/fig2_height.png)

**Figure 2.** Zeta's B (flat length) against height. The three curves are fitted to the eight windows below zero #10¹² and extended upwards. The diamonds are the three windows scanned afterwards.

![The two forms fitted to ten windows, and the eleventh window](../results/fig7_third_test.png)

**Figure 3.** The third test for flat length. The curves are the two-term forms fitted to the ten windows below zero #10¹⁴, with the standard errors of what they predict. The diamond is the eleventh window.

**What the tests show for the coil sizes:**

- **The shortfall is still there at zero #10¹⁴:** 0.0211 ± 0.0016 for flat length, 13 standard errors from zero.
- **The 1/N₀ form passed the first two tests and missed the third.** It was within 1.0 to 1.7 standard errors at zeros #10¹² and #10¹³. At zero #10¹⁴ zeta's B came out 2.5 standard errors above it for flat length and 2.8 for reach.
- **The fitted 1/N₀² form missed the first two tests and passed the third.** Zeta's B came out below it by 2.8 to 3.7 standard errors at zeros #10¹² and #10¹³, and by 1.3 and 1.4 at zero #10¹⁴.
- **A level below the limit is out.** That description predicted too low a B at zero #10¹², by 3.9 standard errors for flat length. Carried on to zero #10¹⁴ unchanged, it is 7.2 standard errors too low.
- **All three times the measurement lay between the two fitted forms,** above the 1/N₀ prediction and below the 1/N₀² prediction. The first two times it lay nearer the 1/N₀ form, the third time nearer the 1/N₀² form. The shortfall closes faster than the fitted 1/N₀ form says and more slowly than the fitted 1/N₀² form says.

**All eleven windows.** The form a/N₀ + b/N₀² is still the better description of them (χ² = 11.89 for 9 degrees of freedom, flat length, with a = 0.735 ± 0.042 and b = −0.74 ± 0.50). The form a/N₀² + b/N₀³ fits poorly (χ² = 23.74, probability 0.0047). But the 1/N₀ form gets there by moving: its correction term was b = −2.21 on eight windows and has shrunk with every window added. That is why it can fit all eleven windows and still have predicted the eleventh too low. A single power d = c/N₀^α gives α = 0.95 (1σ range 0.91 to 1.00) for flat length and 0.91 (0.87 to 0.95) for reach.

**What the tests do not show:**

- **They do not establish a 1/N₀ law, nor a 1/N₀² law.** After two tests the 1/N₀ form looked the better guide, and the third test does not bear that out. The fitted single power rose from 0.75 on eight windows to 0.84, 0.90 and 0.95 as the three test windows were added. A power that keeps rising is what a sum of terms looks like when it is read as one power. The data are consistent with a leading 1/N₀ term and do not prove one.
- **They do not exclude every 1/N₀² law.** A form with more correction terms could pass through all eleven windows.
- **The choice between the two forms leans on the lowest window.** Fitted without it, the two forms describe the other ten windows equally well (χ² = 10.60 and 9.97 for 8 degrees of freedom, flat length). In the third test that window matters little for the 1/N₀ form, whose prediction is 2.3 standard errors too low without it and 2.5 with it.
- **The three tests are not independent.** Each prediction was fitted with the windows of the earlier tests.

**The next prediction.** Fitted to all eleven windows, the two forms give shortfalls of 0.0228 ± 0.0009 and 0.0169 ± 0.0006 for flat length at zero #10¹⁵ (N₀ = 31.13). We record them before any scan at that height.

## 6. A control: the gaps between zeros

Is the shortfall a property of the sizes of the coils, or is it already present in the positions of the zeros? Taking the normalised gap as the "size" makes B a pure spacing statistic.

- **For gaps B is below 2,** because a long gap tends to sit next to a short one. Random matrices give 1.8473 ± 0.0005 (calculated: 1.8470, section 3).
- **Zeta is below that at every height** (Table 1). The shortfall falls from 0.0283 in the lowest window to 0.0048 in the highest. So the positions of the zeros alone produce a shortfall of the same kind.
- **For the gaps the 1/N₀² form is the better guide, though it too ran low at the third test.** It was 0.3 standard errors from the measurement at zero #10¹², 1.2 at zero #10¹³ and 2.0 at zero #10¹⁴, while the 1/N₀ form was 2.1, 2.3 and 2.8 away (Table 2). Each time zeta's B was above both predictions, so the gap shortfall closes faster than either form says. With eleven windows a/N₀² + b/N₀³ fits (χ² = 8.48 for 9 degrees of freedom) and a/N₀ + b/N₀² fits poorly (23.54). A leading correction of order 1/N₀² is what [BBLM] found for the spacing distribution.
- **So the coil sizes carry something that closes more slowly than the positions of the zeros do.** The single powers on eleven windows are 0.95 (0.91 to 1.00) for flat length and 1.35 (1.27 to 1.45) for the gaps.

## 7. A partial explanation: waves in the positions of the zeros

**Coils rebuilt from zeros.** Z(t) is fixed by its zeros, so the size of a coil can be rebuilt from the zeros around it. We use unfolded positions x = θ(t)/π, in which consecutive zeros are one unit apart on average. For each coil we keep the K zeros on each side of it and replace all the others by a uniform background (note §9 gives the formula). With K = 100 the rebuilt B agrees with the true one to within 0.002 in every window. The same construction is applied to the eigenangles of random unitary matrices of size 256, about a million coils.

- **The shortfall is short-range.** Rebuilt from only the four zeros that bound a coil and its two neighbours (K = 1), zeta and random matrices already differ by 45% of the full shortfall, averaged over the windows. With K = 2 to 8 it is 81% to 90%, and from K = 12 on all of it is there.

**Waves.** Write the unfolded zeros as xₙ = n + uₙ, so that uₙ says how far zero n sits from even spacing. Up to a constant, uₙ is minus the fluctuating part of the function that counts the zeros. That is, formally, a sum of oscillations with one term for each prime power pᵏ [BeK]:

uₙ ≈ constant + (1/π) Σ sin(k·γₙ·log p) / (k·p^(k/2)).

Counted in zeros, the term of pᵏ is a wave with k·log p / N₀ cycles per zero. The slowest belongs to the prime 2: one cycle every N₀/log 2 zeros, which is 14 to 42 zeros over our heights.

- **Zeta's zeros carry no wave slower than that of the prime 2. The eigenangles of a random matrix carry waves of every length.** This difference is known: by semiclassical arguments, Berry [Be] and Berry and Keating [BeK] found that the zeros follow random-matrix statistics only up to separations of about N₀/log 2 mean spacings. What we add is a measurement of what it does to B.
- **The formula holds on the data.** The part of zeta's uₙ slower than 0.1 cycles per zero has a correlation of 0.978 to 0.990 with the prime sum over the matching prime powers. The one exception is a window with 0.893, where the wave of the prime 3 lies on the cut.
- **Most of the shortfall is carried by the slower waves.** When the same waves are filtered out of zeta and of random matrices alike, more than 80% of the shortfall goes with the waves longer than five zero spacings, and more than 90% with those longer than four.

**The waves zeta cannot have.** For each window we removed from the random matrices every wave slower than 0.98·log 2/N₀ cycles per zero, just below the prime-2 wave, and left zeta alone. As a check, the same cut applied to zeta changes its B by at most 0.0006. Table 3 splits the shortfall into the effect of this cut and a remainder.

**Table 3.** The shortfall split in two, with B from rebuilt flat length (K = 64). Random matrices with all their waves give 2.1953 ± 0.0025.

| First zero | N₀ | Shortfall | Part due to the slow waves | Share | Remainder |
|---|---|---|---|---|---|
| 1 | 9.96 | 0.0657 | 0.0313 ± 0.0013 | 48% | 0.0343 ± 0.0034 |
| 500,001 | 11.19 | 0.0608 | 0.0278 ± 0.0012 | 46% | 0.0330 ± 0.0035 |
| 10⁷ | 13.63 | 0.0518 | 0.0196 ± 0.0013 | 38% | 0.0323 ± 0.0031 |
| 3×10⁷ | 14.61 | 0.0543 | 0.0175 ± 0.0012 | 32% | 0.0368 ± 0.0037 |
| 10⁸ | 15.74 | 0.0472 | 0.0151 ± 0.0010 | 32% | 0.0321 ± 0.0031 |
| 3×10⁸ | 16.76 | 0.0424 | 0.0131 ± 0.0010 | 31% | 0.0293 ± 0.0042 |
| 10⁹ | 17.90 | 0.0408 | 0.0113 ± 0.0009 | 28% | 0.0295 ± 0.0044 |
| 10¹⁰ | 20.08 | 0.0412 | 0.0081 ± 0.0010 | 20% | 0.0330 ± 0.0073 |
| 10¹² | 24.48 | 0.0316 | 0.0065 ± 0.0008 | 21% | 0.0250 ± 0.0029 |
| 10¹³ | 26.69 | 0.0267 | 0.0063 ± 0.0008 | 24% | 0.0204 ± 0.0028 |
| 10¹⁴ | 28.91 | 0.0201 | 0.0050 ± 0.0008 | 25% | 0.0151 ± 0.0028 |

![Random matrices with and without their slow waves, against zeta](../results/fig5_slow_waves.png)

**Figure 4.** B from rebuilt flat length for random matrices, for random matrices without the waves slower than the prime-2 wave, and for zeta.

- **One identified difference accounts for 48% of the shortfall in the lowest window and 20% to 25% in the four highest.** Nothing in this part is fitted to zeta. It follows from the random-matrix simulation and from where the prime-2 wave lies.
- **This part falls like 1/N₀².** It follows 7.92 × (cut)² to within 0.0012, and the cut is proportional to 1/N₀.
- **The remainder is unexplained, and it closes too.** Over the eight windows below zero #10¹² it shows no trend: its weighted mean is 0.0327 ± 0.0013, and a constant fits (χ² = 2.7 for 7 degrees of freedom). That is why a level below the random-matrix limit looked plausible in section 5. In the three windows scanned later the remainder is 0.0250 ± 0.0029, 0.0204 ± 0.0028 and 0.0151 ± 0.0028, which is 3.6, 5.8 and 8.3 standard errors below that mean. In the highest window the rebuilt B is 0.003 above the true one, more than in any other; on the true values of B its remainder is 7.2 standard errors below the lower windows. By the filtering experiment it sits mostly in the waves between the prime-2 wave and about 0.25 cycles per zero, where zeta has a few separate prime waves and a random matrix has a continuous range.
- **Why eight windows could not show this.** A 1/N₀ law for the whole shortfall, minus a 1/N₀² law for one part of it, is nearly level between N₀ = 10 and 20 (note §10).
- **For the gaps the slow waves explain almost nothing:** 5% of the shortfall at most. That fits a simple reading. A slow wave shifts neighbouring gaps by almost the same amount. But it comes with a slow wave in the size of Z, which tilts the sizes of neighbouring coils against each other, and a tilt makes it less likely that the middle one of three coils is the largest.

**Two models that gave no prediction:**

- **The hybrid Euler–Hadamard model** of Gonek, Hughes and Keating [GHK] writes ζ as an Euler product over the primes up to X times a factor built from the zeros, and models that factor by a random-matrix characteristic polynomial. Its B falls steadily as X grows, in every setting we tried. So it has no prediction for B that is independent of X (note §8).
- **A model of our own** replaces the slow waves of random-matrix eigenangles by prime waves with independent random phases. Its B depends on where the split between slow and fast is put. A control shows why: in a random matrix the slow and the fast waves are not independent of each other (note §9.4).

## 8. Caveats

- **The limit is assumed, not shown.** We compare zeta with the large-N random-matrix value on the assumption that zeta's B tends to it. Nothing proves that for this statistic. With eleven windows, a pure 1/N₀ law with a free limit lands 0.6 standard errors below the random-matrix value for flat length and 1.6 for reach.
- **The margins of the tests are about three standard errors, and the tests disagree.** The first two favoured the 1/N₀ form and the third the 1/N₀² form. The three tests also share data, and the size of the first test window was changed during the test (section 5).
- **The range of heights is short.** N₀ runs from 10 to 28.9. Each further factor of ten in the zero number adds only 2.2 and costs about three times as much to scan.
- **The lowest window is special.** It is wide in N₀, its first zeros are the least accurate, and the choice between the two fitted forms depends on it.
- **The size measures are not independent evidence.** Flat length and reach are computed from the same coils.
- **Section 7 rests on single runs:** one sample of random matrices, one rebuilding depth and one placement of the cut.
- **Two programs made the data.** They agree on every coil of the window at zero #10¹⁰. Near zeros #10¹³ and #10¹⁴ only the second was run, checked against mpmath.
- **The literature search was not exhaustive.**

**What would help most** is theory: a prediction of B, or of its gap version, from the arithmetic corrections to the correlations of the zeros [BK]. The gap version is the simpler case: the slow waves play almost no part in it, and it depends only on two consecutive spacing ratios, whose joint densities have been calculated for random matrices [ABGVV]. Its random-matrix side is already exact (section 3).

## 9. Reproducing the numbers

The repository https://github.com/Spudster/zeta-big-coils holds all code, result files and the full note, including both scanners. Every number quoted here is produced by a script in `analysis/` and stored in a file in `results/`. The command `python analysis/check_note.py docs/paper.md` looks up each number of this paper among those files, and note §15 lists the command behind each result.

## References

All entries were checked against a primary record (Crossref, arXiv or zbMATH).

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
- **[F25]** D. W. Farmer, "The bimodal distribution in the derivative of unitary polynomials", arXiv:2502.13384 (2025).
- **[GHK]** S. M. Gonek, C. P. Hughes, J. P. Keating, "A hybrid Euler–Hadamard product for the Riemann zeta function", *Duke Mathematical Journal* 136(3) (2007) 507–549. arXiv:math/0511182.
- **[H03]** R. R. Hall, "On the extreme values of the Riemann zeta-function between its zeros on the critical line", *J. Reine Angew. Math.* 560 (2003) 29–41.
- **[H06]** R. R. Hall, "Extreme values of the Riemann zeta-function on short zero intervals", *Acta Arithmetica* 121(3) (2006) 259–273.
- **[K]** H. R. Künsch, "The jackknife and the bootstrap for general stationary observations", *Annals of Statistics* 17(3) (1989) 1217–1241.
- **[KS]** J. P. Keating, N. C. Snaith, "Random matrix theory and ζ(1/2+it)", *Communications in Mathematical Physics* 214 (2000) 57–89.
- **[M]** M. B. Milinovich, "Moments of the Riemann zeta-function at its relative extrema on the critical line", *Bull. London Math. Soc.* 43(6) (2011) 1119–1129. arXiv:1106.1154.
- **[Me]** F. Mezzadri, "How to generate random matrices from the classical compact groups", *Notices of the AMS* 54 (2007) 592–604. arXiv:math-ph/0609050.
- **[MP]** The mpmath development team, mpmath: a Python library for arbitrary-precision floating-point arithmetic, version 1.3.0. https://mpmath.org
- **[S]** J. Steuding, "Simple zeros and extreme values of the Riemann zeta-function on the critical line with respect to the zero-spacing", *J. Ramanujan Math. Soc.* 22(1) (2007) 15–33.
- **[Sh]** W. F. Sheppard, "On the application of the theory of error to cases of normal distribution and normal correlation", *Phil. Trans. R. Soc. London A* 192 (1899) 101–167.
- **[T]** M. Tarnopolski, "Analytical representation of Gaussian processes in the 𝒜–𝒯 plane", *Physical Review E* 100 (2019) 062144. arXiv:1910.14018.

## Contributions

- **Carlos Rafael Gomez Viramontes** conceived the project. The picture of ζ(½+it) as a corkscrew of coils, the definition of a big coil and the statistic B come from his zeta corkscrew project, and the scanner that produced the first eight windows is part of that project. He directed the work, decided what to pursue, and is responsible for the content.
- **Claude** (AI models made by Anthropic, used through Claude Code and an earlier chat session) wrote the analysis code, including the precise scanner used for the three highest windows, ran the scans and simulations, carried out the literature search and the reference checks, did the statistical analysis, and drafted the text and figures.
