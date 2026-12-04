# Literature check (Phase 1 first pass and Phase 1b, 2026-11-23)

**Question:** has anyone studied B, the average number of non-big coils between consecutive big coils? Equivalently, the frequency of strict local maxima ("peaks") in the sequence of per-gap sizes: between-zero arc lengths, or the reaches Mₙ = max |ζ(½+it)| on [γₙ, γₙ₊₁]. Has anyone compared it with random matrices?

## Answer

**No paper found that studies B or an equivalent statistic, its height dependence, or a random-matrix comparison.** The nearest work comes from two directions, and neither covers it:

1. **Same object, different statistic.** Hall, Steuding, Conrey–Ghosh and Milinovich study Mₙ (our "reach") through moments and extreme values, sometimes conditioned on the gap. None of them looks at how consecutive Mₙ are ordered.
2. **Same statistic, different sequence.** Counting peaks or turning points is a classical time-series tool (the turning-point test, order patterns). **Tarnopolski (2019) applied it to the normalised zero spacings:** he reports a fraction of turning points 𝒯 = 0.709 for the first 10⁶ + 1 zeros. That is one number, used as an illustration, with no height dependence and no random-matrix comparison.

**Honest view of novelty.** The coil-size version of B, its slow rise with height and the CUE comparison look new as far as this search can tell. But the result is modest in kind:
- B is mostly fixed by the lag-1 and lag-2 correlations of log size (`results/summary.md`, section 3).
- The peak-counting idea is classical.
- A specialist would probably read our main finding as a statement about the short-range correlation structure of log |ζ| between zeros.

The write-up should frame B as an ordinal statistic on Hall's Mₙ (and on arc lengths), cite Tarnopolski for the spacing analogue, and be upfront about the copula point.

## Scope of the search

- **Web search,** several rounds (extended mode for the hard queries).
- **arXiv full-text search** for "ordinal patterns" with zeta zeros, "turning points" with Riemann zeros, and local maxima with the Hardy Z-function.
- **zbMATH Open API.** These queries worked:
  - maxima between consecutive zeros,
  - extreme values between its zeros,
  - Steuding's title,
  - local maxima, Hardy function, zeros,
  - ordinal patterns, zeros,
  - turning points, zeta zeros,
  - relative extrema, zeta, critical line.

  **Three topics could not be searched** in any form tried (HTTP 404 from the API, 403 from the HTML fallback): local extrema on the critical line, Gram intervals with maxima, and the characteristic polynomial's maximum between eigenvalues. Absence of hits there is not established. (Queries with quotes or OR also failed, but their plain-word versions worked and are included in the list above.)
- **MathOverflow and Mathematics Stack Exchange were not searched.** The search tool cannot read those sites, so their threads never appear in its results (noticed on 2026-11-24). Carlos asked there on 2026-11-24; what came back is under "Checked after the MathOverflow comment" below.
- **No MathSciNet access.** A MathSciNet search remains the one gap worth closing before submitting anything.

**What "verified" means below:** the bibliographic data were checked against a primary record: the arXiv abstract page, a zbMATH record, the publisher's PDF, or the reference list of a verified paper. Content claims rest on the abstract or zbMATH review unless the note says the paper itself was read.

## Same object: Mₙ = max |ζ(½+it)| between consecutive zeros

- **J. B. Conrey and A. Ghosh,** "A mean value theorem for the Riemann zeta-function at its relative extrema on the critical line", *J. London Math. Soc.* (2) 32 (1985) 193–202. Verified via zbMATH (Zbl 0582.10028) and Hall's reference list.
  - Leading term (e² − 5)/(2π)·T(log T)² for the second moment at the extrema, assuming RH. The constant is as quoted in the Hughes–Lugmayer–Pearce-Crump abstract.
- **R. R. Hall,** "The behaviour of the Riemann zeta-function on the critical line", *Mathematika* 46(2) (1999) 281–313, doi:10.1112/S0025579300007762. Bibliographic data verified via Crossref and Hall (2006)'s reference list. Content not read (the publisher page returned 403).
- **R. R. Hall,** "A Wirtinger type inequality and the spacing of the zeros of the Riemann zeta-function", *J. Number Theory* 93 (2002) 235–245. Verified via Hall (2006)'s reference list.
- **R. R. Hall,** "On the extreme values of the Riemann zeta-function between its zeros on the critical line", *J. Reine Angew. Math.* 560 (2003) 29–41, Zbl 1119.11049. Verified via zbMATH.
  - Defines Mₙ and bounds Σ Mₙ^{2k} (k = 1, 2) over gaps shorter than 2πθ/log T.
  - **This is the origin of our "reach" as a studied object.**
- **R. R. Hall,** "Extreme values of the Riemann zeta-function on short zero intervals", *Acta Arith.* 121.3 (2006) 259–273, Zbl 1149.11040. Verified by reading the publisher's PDF.
  - Studies "the distribution of the extreme values taken by |ζ(1/2+it)| between adjacent zeros, conditional on the zero spacing".
  - This is the impan.pl publication 82765 that the first pass couldn't attribute.
- **J. Steuding,** "Simple zeros and extreme values of the Riemann zeta-function on the critical line with respect to the zero-spacing", *J. Ramanujan Math. Soc.* 22(1) (2007) 15–33, Zbl 1195.11112. Verified via zbMATH. A companion to Hall's work.
- **M. B. Milinovich,** "Moments of the Riemann zeta-function at its relative extrema on the critical line", *Bull. London Math. Soc.* 43(6) (2011) 1119–1129, arXiv:1106.1154, Zbl 1300.11088. Verified via zbMATH.
  - Upper and lower bounds of order (log T)^{k²} for the mean over zeros of max |ζ|^{2k} between consecutive zeros.
- **C. Hughes, S. Lugmayer and A. Pearce-Crump,** "The second moment of the Riemann zeta function at its local extrema", arXiv:2411.05573 (2024). Verified via arXiv. Lower-order terms for the Conrey–Ghosh moment.
- **S. H. Saker and J. Steuding,** "Large gaps between consecutive maxima of the Riemann zeta-function on the critical line", arXiv:1109.3855. **Withdrawn by the authors "due to an error"** (arXiv page and zbMATH record). **Do not cite it as a result.** The first pass listed it as a normal paper.

None of these studies whether Mₙ exceeds its neighbours, or anything about the ordering of consecutive Mₙ.

## Same statistic: peaks, turning points and order patterns

- **M. Tarnopolski,** "Analytical representation of Gaussian processes in the 𝒜–𝒯 plane", *Phys. Rev. E* 100 (2019) 062144, arXiv:1910.14018. Verified; the zeta section was read in the paper itself.
  - Section VI.B, "Zeros of the Riemann ζ", takes the normalised spacings δₙ = (γₙ₊₁ − γₙ)·ln(γₙ/2π)/2π of the first 10⁶ + 1 zeros (from LMFDB). It places them at (𝒜, 𝒯) = (1.350, 0.709), where 𝒯 is the fraction of turning points.
  - **This is the closest prior statistic.** It's the same peak counting, applied to spacings instead of coil sizes, at one height range only.
  - **Our cross-check:** `python analysis/turning_points.py ../ZetaFunction/data/coils1m_part1.zip+../ZetaFunction/data/coils1m_part2.zip --col unfolded_gap` gives 𝒯 = 0.7092 for zeros 1 to 10⁶. That matches 0.709 and confirms our peak counting independently.
  - **For gaps, B = 1/p − 1 = 1.820,** below 2 because neighbouring gaps are anti-correlated (lag-1 correlation of log gap −0.34). Coil sizes are positively correlated and give B > 2.
- **C. Bandt and F. Shiha,** "Order patterns in time series", *J. Time Series Analysis* 28(5) (2007) 646–665, doi:10.1111/j.1467-9892.2007.00528.x. Verified via RePEc.
  - Probabilities of order patterns in Gaussian and ARMA processes.
  - Tarnopolski attributes his length-3 pattern formulas to this paper.
- **The copula formula in `stats.py`** is the length-3 peak probability for a stationary Gaussian sequence: p = 1/4 + arcsin(r)/(2π), with r = (1 − 2ρ₁ + ρ₂)/(2(1 − ρ₁)). It follows from Sheppard's orthant formula for the two differences X₀ − X₋₁ and X₀ − X₁.
  - **Checked:** it agrees with Tarnopolski's Eq. (1) in the autocorrelation form, and gives p = 1/3 (B = 2) for i.i.d. values.
  - **Sheppard's original:** W. F. Sheppard, "On the application of the theory of error to cases of normal distribution and normal correlation", *Phil. Trans. R. Soc. London A* 192 (1899) 101–167. Verified via Crossref (doi:10.1098/rsta.1899.0003).
- **D. Cheng and J. Ginos,** "Local Maxima of Discrete Gaussian Processes: Exact Distributions and Infill Limits", arXiv:2610.27687 (Oct 2026). Verified via arXiv (abstract only).
  - "Exact sitewise peak probabilities ... using the covariance of a site and its two neighbors."
  - **Their formula is ours.** Their Corollary 2.4 (eqs. 2.10–2.11) gives p = 1/4 + arcsin(q)/(2π) with q = (1 − 2r(d) + r(2d)) / (2(1 − r(d))), read from the arXiv HTML version.

## Finite-height corrections: why B behaves differently from spacing statistics

- **E. Bogomolny, O. Bohigas, P. Leboeuf and A. G. Monastra,** "On the spacing distribution of the Riemann zeros: corrections to the asymptotic result", *J. Phys. A* 39 (2006) 10743–10754, arXiv:math/0602270. Verified.
  - To leading order, zeta's spacing deviations "are the same as those of unitary random matrices of finite dimension" N_eff = log(E/2π)/√(12Λ), Λ = 1.57314….
- **F. Bornemann, P. J. Forrester and A. Mays,** "Finite size effects for spacing distributions in random matrix theory: circular ensembles and Riemann zeros", *Studies in Applied Mathematics* 138(4) (2017) 401–437, arXiv:1608.04638. Verified (journal details via Crossref); the body was read through Section 4.
  - For CUE, p^CUE(s) = p₂(s) + r₂(s)/N² + O(N⁻⁴): the leading correction is **1/N²**.
  - For the Riemann zeros, the matching correction is proportional to ρ̄⁻², with ρ̄ = log(E/2π)/2π. So it falls off like 1/(log E)². The last step is our arithmetic from their formulas.
- **S. M. Nishigaki,** "Distributions of consecutive level spacings of circular unitary ensemble and their ratio: finite-size corrections and Riemann ζ zeros", arXiv:2507.10193 (2025). Verified (abstract only).
  - The joint distribution of two consecutive spacings has O(N⁻²) corrections in CUE. For the gap ratio they cancel down to O(N⁻⁴), and for zeta the ratio's deviation "scales as (log(T/2π))^{-3}".

**What this means for us, after the control (`results/summary.md`, section 5):**
- **Our CUE coil-size B approaches its limit like 1/N²,** as expected for a local CUE statistic.
- **Zeta's coil-size B deficit falls off about like N0^−0.75** over N0 = 10–20 (with the corrected CUE limit; see `results/summary.md`).
- **I first read this as "an order slower than spacing statistics, so amplitudes are responsible". The control does not support that.** B computed on the gaps themselves (a spacing statistic) also shows a zeta deficit, 0.028 at N0 = 10 down to 0.009 at N0 = 20, with a similar shape:
  - free α = 0.97,
  - 1/N0² + 1/N0³ fits as well as or better than 1/N0 + 1/N0².
- **Neither statistic can separate 1/log T from 1/(log T)² with a large correction** at these heights.
- **BBLM's N_eff mapping can't be tested properly for gap-B,** because CUE's gap-B is already flat by N = 6.
- **Weak remaining evidence for an amplitude effect:** the coil deficit is 2–4 times the gap deficit, and decays a bit more slowly.
- **Worth checking against the classic data:** A. M. Odlyzko, "On the distribution of spacings between zeros of the zeta function", *Mathematics of Computation* 48 (1987) 273–308 (bibliographic data verified via Crossref). It tabulates correlations between consecutive spacings. Our zeta lag-1 correlation of log gaps (−0.34 at N0 = 10, −0.32 at N0 = 20) is more negative than CUE's (−0.29). The PDF at umn.edu failed TLS verification from this PC, so the paper itself is unread; download it in a browser if needed.

## Hybrid model, carrier waves, value distribution

- **S. M. Gonek, C. P. Hughes and J. P. Keating,** "A hybrid Euler–Hadamard product for the Riemann zeta function", *Duke Math. J.* 136(3) (2007) 507–549, doi:10.1215/S0012-7094-07-13634-2, arXiv:math/0511182. Verified. The model for Phase 3b.
- **D. W. Farmer,** "Currently there are no reasons to doubt the Riemann Hypothesis", arXiv:2211.11671 (2022). Verified.
  - "Carrier waves", a term from Hejhal and from Bombieri–Hejhal, are the slowly varying scale factor that "is responsible for the bulk of the value distribution". A qualitative explanation of our positive ρ₁, ρ₂, and a natural source of a shared slow component.
- **Y. V. Fyodorov, S. Gnutzmann and J. P. Keating,** "Extreme values of CUE characteristic polynomials: a numerical study", *J. Phys. A* 51 (2018) 464001, arXiv:1806.00286. Verified.
  - Numerical evidence for "a correlation between extreme values of the characteristic polynomials and large gaps in the spectrum", and convergence rates. Useful context for reach.
- **K. Soundararajan,** "The distribution of values of zeta and L-functions", arXiv:2112.03389 (2022 ICM survey). Verified. Surveys Fyodorov–Hiary–Keating and related work.
- **E. Amzallag, L.-P. Arguin, E. Bailey, K. Hui and R. Rao,** "Evidence of random matrix corrections for the large deviations of Selberg's central limit theorem", *Experimental Mathematics* 33(1) (2024) 123–135 (online December 2021), doi:10.1080/10586458.2021.2011806, arXiv:2104.07403. Verified via Crossref and arXiv.
  - The closest in **style** to our note: a numerical study of finite-height random-matrix corrections. A good template.
- **P. J. Forrester and A. Mays,** "Finite size corrections in random matrix theory and Odlyzko's data set for the Riemann zeros", arXiv:1506.06531. From the first pass; not re-checked.
- **"Numerical study of the derivative of the Riemann zeta function at zeros",** arXiv:1105.4312. From the first pass; not re-checked.

## Checked and not relevant

- **B. Winn,** "Derivative moments for characteristic polynomials from the CUE", arXiv:1109.0227 (*Commun. Math. Phys.* 315 (2012) 531–562, per a citing paper's reference list). Joint moments of the CUE characteristic polynomial and its derivative. **Not** about its values at local maxima between eigenvalues, which was the hope.
- **A. Ivić,** "Hardy's function Z(t) – results and problems", arXiv:1601.06512. The full text was read. Nothing on extrema between zeros or their ordering. Its Section 4 is about the measure of the sets where Z > 0 and Z < 0.
- **O. Shanker,** "Entropy of Riemann zeta zero sequence", *Advanced Modeling and Optimization* 15(2) (2013). The paper was read. It encodes zeros as counts per Gram interval, not ordinal patterns.
- **Name matches only:** J. P. Keating, "Resummation and the turning points of zeta functions" (1997; semiclassical turning points); S. Crowley, arXiv:1512.03707 (extrema of a function built from Z′/Z); M. Takalo, arXiv:2006.04196 and 2001.11353 (distributions of differences between zeros).

## Also verified for the note (2026-11-23)

These are cited in `docs/note.md` and were checked against Crossref or arXiv records:
- **F. Mezzadri,** "How to generate random matrices from the classical compact groups", *Notices of the AMS* 54 (2007) 592–604, arXiv:math-ph/0609050. The recipe behind `analysis/cue.py`.
- **J. P. Keating and N. C. Snaith,** "Random matrix theory and ζ(1/2+it)", *Communications in Mathematical Physics* 214 (2000) 57–89. The identification N = ln(t/2π).
- **H. R. Künsch,** "The jackknife and the bootstrap for general stationary observations", *Annals of Statistics* 17(3) (1989) 1217–1241. The moving-block bootstrap.
- **E. B. Bogomolny and J. P. Keating,** "Gutzwiller's trace formula and spectral statistics: beyond the diagonal approximation", *Physical Review Letters* 77 (1996) 1472–1475. Arithmetic corrections to the pair correlation of the zeros.
- **J. B. Conrey and N. C. Snaith,** "Applications of the L-functions ratios conjectures", *Proc. London Math. Soc.* 94(3) (2007) 594–646.
- **S. M. Gonek, C. P. Hughes and J. P. Keating** and **J. B. Conrey and A. Ghosh:** journal details re-confirmed via Crossref.

## Added for draft 2 of the note (2026-11-24)

Section 9 of the note rests on a known fact: the zeros follow random-matrix statistics only up to a separation set by the prime 2. Two references for it:
- **M. V. Berry,** "Semiclassical formula for the number variance of the Riemann zeros", *Nonlinearity* 1(3) (1988) 399–407, doi:10.1088/0951-7715/1/3/001. Bibliographic data verified via Crossref. Content rests on the abstract (read through OpenAlex; the paper itself was not read).
  - The number variance has the random-matrix (GUE) form for intervals of L ≪ L_max = ln(E/2π)/(2π ln 2) mean spacings. For L ≫ L_max it oscillates about a fixed level.
  - The abstract reports agreement with Odlyzko's computation from 10⁵ zeros near the 10¹²-th.
- **M. V. Berry and J. P. Keating,** "The Riemann zeros and eigenvalue asymptotics", *SIAM Review* 41(2) (1999) 236–266, doi:10.1137/S0036144598347497. Bibliographic data verified via Crossref. **The paper itself was read** (PDF from Berry's publications page).
  - Equation (2.6): the fluctuating part of the zero-counting function is, formally, N_fl(t) = −(1/π) Σ_p Σ_m exp(−½·m·log p)/m · sin(t·m·log p). The authors call the series "divergent but formally exact". This is the prime sum used in `analysis/spectral_filter.py`, and our own check of it against the measured zeros is in `results/spectral_filter.md`.
  - Section 3: "universality for zeros near t should break down beyond about log(t/2π)/log 2 mean spacings", because the shortest period is log 2. That length is the wavelength of our prime-2 wave.

**What this means for novelty.** The ingredient of section 9 (no waves slower than the prime 2's) is known. What the note adds is the size of its effect on B, and the observation that the rest of the shortfall does not move over N₀ = 10 to 20.

## Added for draft 4 of the note (2026-11-24, evening): ratios of consecutive spacings

Found by a web search on "local maximum of consecutive spacings". Both entries were verified against their Crossref records (DOI) and their arXiv records, and their abstracts were read. The full texts were not read.

- **Y. Y. Atas, E. Bogomolny, O. Giraud and G. Roux,** "Distribution of the ratio of consecutive level spacings in random matrix ensembles", *Phys. Rev. Lett.* 110 (2013) 084101, DOI 10.1103/PhysRevLett.110.084101, arXiv:1212.5611.
  - Wigner-like surmises for the distribution of the ratio of two consecutive level spacings in the classical ensembles, with zeros of zeta among the examples.
- **Y. Y. Atas, E. Bogomolny, O. Giraud, P. Vivo and E. Vivo,** "Joint probability densities of level spacing ratios in random matrices", *J. Phys. A: Math. Theor.* 46 (2013) 355204, DOI 10.1088/1751-8113/46/35/355204, arXiv:1305.7156.
  - Joint densities of ratios of spacings for finite matrices, with explicit small-N calculations, compared with simulations and with zeros of zeta.
- **How they relate to B.** A gap is a local maximum exactly when the ratio on its left is above 1 and the ratio on its right is below 1. So the gap version of B is a statistic of two consecutive ratios (three consecutive gaps). Neither abstract mentions the frequency of local maxima. The coil sizes are outside their scope.
- **The check this suggested was done** (`analysis/gap_exact.py`, `results/gap_exact.md`): the probability that the middle one of three consecutive gaps is the largest, calculated for every matrix size and for the sine process. The limit is p = 0.351245, B = 1.8470, against the simulated 1.8473 ± 0.0005. We did not come across this number in what we searched.
- **Two references for the method,** both verified against their Crossref and arXiv records (abstracts read, full texts not):
  - **A. Borodin and A. Soshnikov,** "Janossy densities. I. Determinantal ensembles", *J. Stat. Phys.* 113 (2003) 595–610, DOI 10.1023/A:1026025003309, arXiv:math-ph/0212063. On Jánossy densities of determinantal point processes. The note uses their standard expression through the resolvent kernel; the N = 4 check in `gap_exact.py` confirms that expression without relying on the citation.
  - **F. Bornemann,** "On the numerical evaluation of Fredholm determinants", *Math. Comp.* 79 (2010) 871–915, DOI 10.1090/S0025-5718-09-02280-7, arXiv:0804.2543. Nyström's method with Gauss–Legendre nodes for Fredholm determinants.
- **Not cited:** V. Oganesyan and D. A. Huse, *Phys. Rev. B* 75 (2007) 155111 (Crossref record verified). It is commonly credited with introducing the spacing ratio, but we did not verify that from its text.

## Checked after the MathOverflow comment (2026-12-04)

The question was posted on MathOverflow on 2026-11-24 (https://mathoverflow.net/q/518185). Ten days later it had no answers and one comment on the mathematics, from D. W. Farmer. It recalls that the gap version, a gap larger (or smaller) than both neighbours, was discussed at a workshop. It also recalls that its random-matrix value turned out not to be a simple calculation, and suggests a link with zeros of the derivative of the characteristic polynomial. No reference is named. The papers checked after it are below.

- **E. Dueñez, D. W. Farmer, S. Froehlich, C. Hughes, F. Mezzadri and T. Phan,** "Roots of the derivative of the Riemann zeta function and of characteristic polynomials", *Nonlinearity* 23 (2010) 2599–2621 (per the arXiv record), arXiv:1002.0372. The main text (pages 1 to 18 of the arXiv version) was read.
  - It treats derivative zeros near the unit circle through the single-gap distribution only. Nothing compares a gap with both neighbours.
  - It leaves open the cause of a "second bump" in the distribution of the derivative's zeros. It also remarks that a zero of ζ′ seems "missing" when zeros are far apart or when two large gaps follow each other.
  - Not cited for now. It would become relevant if the workshop discussion is found.
- **M. Radziwiłł,** "Gaps between zeros of ζ(s) and the distribution of zeros of ζ′(s)", arXiv:1301.3232 (2013). Pages 1 to 4 were read in full, and sections 1 to 6 in the HTML version. It uses single-gap distribution functions only. Not relevant.
- **D. W. Farmer,** "The bimodal distribution in the derivative of unitary polynomials", arXiv:2502.13384 (2025, v1; no journal reference on the arXiv record). Text read in the HTML version; figures and equations not checked.
  - **The closest found.** It traces the "second bump" left open in the 2010 paper to three consecutive zeros whose two gaps are both larger than average (section 2, Claim 2.1). It counts that event in a U(20) simulation but does not calculate its frequency.
  - **Not our statistic:** each gap is compared with the average, not one gap with both neighbours. No source is cited for such a frequency.
  - **Cited** in the note (section 12) and the paper ("Earlier work") as [F25], from 2026-12-04. The arXiv record (title, sole author, 19 February 2025, no journal reference) was confirmed through the arXiv API.
- **A web search** for the probability that a spacing is larger than both neighbours in the sine process found nothing.

## Still open

- **The earlier discussion of the gap version** that Farmer recalls: where it was, and whether anything was written down.
- **A search of MathOverflow itself** for the statistic, and for the probability that a spacing exceeds both neighbours in the sine process. The site cannot be opened from here; a web search found no earlier question.

- A MathSciNet search, and the three zbMATH topics that could not be searched (listed above).
- Fyodorov–Keating and Fyodorov–Hiary–Keating: get exact references if a later draft uses them (draft 1 of the note does not).
- Odlyzko (1987): read the paper for its correlations of consecutive spacings and how they change with height (the PDF couldn't be fetched here).
