# Results

**Status (2026-12-05):** the write-up is `docs/note.md` (draft 5, which adds the window near zero #10¹⁴ and the third test). A short version for submission is `docs/paper.md`. **Where this file and the note differ, the note is right.** The sections further down are the working record of how the analysis developed. They use an older random-matrix limit (see the correction below), and the ones written before the tests say that the remainder does not shrink, which the tests corrected.

## The third test, near zero #10¹⁴ (2026-12-05)

Draft 4 of the note recorded what the fits to ten windows predict at zero #10¹⁴, and fixed the sample beforehand: 2,000,000 coils, not to be extended or cut. Those predictions were in the public repository before the scan. The details are in the note, section 12.

**The scan** (`scripts\precise_1e14.ps1`, 20 runs, 203 minutes of computing).
- **It was started three times.** The first start was stopped by hand after eight minutes. The second ended after six minutes, for a reason that was not established. Neither had written a data file, and no value of B had been seen. The third start ran all 20 runs.
- **All 20 runs passed their own checks** (`results/precise_scan_1e14.md`): the zero count agrees with the smooth count, and Z agrees with mpmath at 30 digits to 7.0×10⁻¹².
- **ZetaCoils was not run at this height.**

**The outcome** (`results/z1e14_test.md`). Measured minus predicted B, in standard errors:

| Prediction | Flat | Reach | Gaps |
|---|---|---|---|
| a/N0 + b/N0², from ten windows (announced) | +2.5 | +2.8 | +2.8 |
| a/N0² + b/N0³, from ten windows (announced) | −1.3 | −1.4 | +2.0 |
| a/N0 + b/N0², fitted without the lowest window | +2.3 | +2.5 | +2.2 |
| a/N0² + b/N0³, fitted without the lowest window | −0.3 | −0.4 | +1.8 |
| a/N0 + b/N0², from the eight windows below #10¹² (the curve of Figure 2) | +3.0 | +3.3 | +3.8 |
| a/N0² + b/N0³, from the eight windows below #10¹² | −2.0 | −2.2 | +2.0 |
| Two-part picture with a fixed remainder, from the eight windows | +7.2 | +5.3 | |

- **Measured:** B = 2.1724 ± 0.0015 (flat), 2.2525 ± 0.0016 (reach), 1.8425 ± 0.0011 (gaps). The shortfall for flat length is 0.0211 ± 0.0016.
- **The verdict went the other way.** For the coil sizes the 1/N0 form predicted too low a B, by 2.5 and 2.8 standard errors, and the 1/N0² form passed. In the first two tests it was the 1/N0 form that passed.
- **Still between the two forms.** All three times the measurement lay above the 1/N0 prediction and below the 1/N0² prediction. So the shortfall closes faster than the fitted 1/N0 form says and more slowly than the fitted 1/N0² form says. Its rate is open.
- **The fits to all eleven windows still prefer the 1/N0 form** (χ² 11.89 against 23.74 for 9 degrees of freedom, flat length), but its correction term has shrunk with every window added, and without the lowest window the two forms fit equally well (10.60 against 9.97 for 8).
- **The gaps closed faster than both forms said:** the 1/N0² form is 2.0 off and the 1/N0 form 2.8.
- **The remainder shrank again.** For flat length it is 0.0151 ± 0.0028 at #10¹⁴ on rebuilt coils, against 0.0327 ± 0.0013 in the eight windows below #10¹² (8.3 standard errors; 7.2 on the true values).
- **The fitted single power keeps rising:** 0.75, 0.84, 0.90, 0.95 for flat length with eight to eleven windows; 0.97, 1.17, 1.27, 1.35 for the gaps.
- **A free limit no longer sits below the random-matrix value:** with a pure 1/N0 law it is 0.6σ (flat) and 1.6σ (reach) below.
- **An independent 30-digit reference for the first 48 coils** agrees with the file to its rounding, and mpmath's `zetazero` confirms that the first zero is number 10¹⁴ (`results/accuracy_1e14.md`).
- **Next predictions, for zero #10¹⁵:** 0.0228 ± 0.0009 against 0.0169 ± 0.0006 for the flat-length shortfall (note, section 12). No scan is planned.

## The gap value for random matrices, calculated (2026-11-24, late evening)

`analysis/gap_exact.py` calculates the gap version of B for Haar unitary matrices from the determinantal formulas, without simulation (`results/gap_exact.md`).
- **Limit (sine kernel):** p = 0.351245, B = 1.8470. Simulated: 1.8473 ± 0.0005 (0.6 standard errors).
- **All 18 simulated sizes** agree with the calculated values (χ² = 13.6 for 18).
- **Checks:** probabilities sum to 1 to 2×10⁻¹⁵; N = 4 agrees with a direct integration of the eigenangle density to 7×10⁻¹².
- **The note keeps the simulated limit in its tables,** because the tested predictions were made with it. The calculated one would lower each gap shortfall by 0.0003.

## The second test, near zero #10¹³ (2026-11-24)

Draft 3 of the note recorded what the fits to nine windows predict at zero #10¹³, and fixed the sample beforehand: 2,000,000 coils, not to be extended or cut (commit `193f249`, made before the scan). The window was then scanned once. The details are in the note, section 11.

**The scan** (`scripts\precise_1e13.ps1`, 20 runs, 74 minutes).
- **All 20 runs passed their own checks** (`results/precise_scan_1e13.md`): the zero count agrees with the smooth count, and Z agrees with mpmath at 30 digits to 8.6×10⁻¹².
- **An independent 30-digit reference for the first 48 coils** agrees with the file to its rounding, and mpmath's `zetazero` confirms that the first zero is number 10¹³ (`results/accuracy_1e13.md`).
- **ZetaCoils was not run at this height.**

**The outcome** (`results/z1e13_test.md`). Measured minus predicted B, in standard errors:

| Prediction | Flat | Reach | Gaps |
|---|---|---|---|
| a/N0 + b/N0², from nine windows (announced) | +1.6 | +1.7 | +2.3 |
| a/N0² + b/N0³, from nine windows (announced) | −2.8 | −3.1 | +1.2 |
| a/N0 + b/N0², fitted without the lowest window | +1.5 | +1.5 | +1.7 |
| a/N0² + b/N0³, fitted without the lowest window | −1.6 | −1.9 | +1.1 |
| a/N0 + b/N0², from the eight windows below #10¹² (the curve of Figure 2) | +1.9 | +2.0 | +3.0 |
| a/N0² + b/N0³, from the eight windows below #10¹² | −3.2 | −3.6 | +1.2 |
| Two-part picture with a fixed remainder, from the eight windows | +6.0 | +3.5 | |

- **Measured:** B = 2.1681 ± 0.0013 (flat), 2.2474 ± 0.0015 (reach), 1.8403 ± 0.0011 (gaps). The shortfall for flat length is 0.0255 ± 0.0015.
- **Same verdict as the first test.** For the coil sizes the 1/N0 form passes and the 1/N0² form misses by about three standard errors. Both times the measurement lay between the two, nearer the 1/N0 form.
- **Not decisive without the lowest window:** then the two forms are about equally far from the measurement.
- **The two tests are not independent:** the predictions of the second were fitted with the window of the first.
- **The gaps again go the other way,** this time announced: the 1/N0² form passes and the 1/N0 form is 2.3 off.
- **The remainder shrank again.** For flat length it is 0.0204 ± 0.0028 at #10¹³ on rebuilt coils, against 0.0327 ± 0.0013 in the eight windows below #10¹² (5.8 standard errors; 6.0 on the true values). For reach the drop is 3.4 standard errors.
- **The fitted single power keeps rising:** 0.75, 0.84, 0.90 for flat length with eight, nine and ten windows; 0.97, 1.17, 1.27 for the gaps. So no single power is the answer.
- **Next predictions, for zero #10¹⁴:** 0.0253 ± 0.0010 against 0.0191 ± 0.0006 for the flat-length shortfall (note, section 11, with the plan).

## The test near zero #10¹² (2026-11-24)

Draft 2 of the note gave three predictions for the shortfall at zero #10¹², made from the eight windows up to #10¹⁰. A window of 2,000,000 coils was then scanned there. The details are in the note, section 10.

**The scan.**
- **ZetaCoils fails at this height.** Its rounding noise in Z is about 10⁻³ there, and at the rare pairs of zeros that lie very close together it counts zeros that are not there. In 300,000 coils its count check failed in seven chunks.
- **The window comes from `analysis/precise_scan.py`,** which keeps the phases of the Riemann–Siegel sum exact. It agrees with mpmath to 10⁻¹⁰, and with ZetaCoils on every coil of the window at #10¹⁰ (`results/precise_scan_1e12.md`, `results/precise_scan_check_1e10.md`).
- **The plan was 300,000 coils.** The window was extended to 2,000,000 before the statistics of the planned sample were computed. Both are reported.

**The outcome** (`results/z1e12_test.md` for the planned sample, `results/z1e12x_test.md` for the whole window). Measured minus predicted B, in standard errors:

| Prediction (from eight windows) | Flat, 300,000 coils | Flat, 2,000,000 coils | Reach, 300,000 coils | Reach, 2,000,000 coils |
|---|---|---|---|---|
| a/N0 + b/N0² | −0.2 | +1.0 | −0.3 | +1.1 |
| a/N0² + b/N0³ | −2.2 | −3.2 | −2.5 | −3.7 |
| Two-part picture with a fixed remainder | +1.4 | +3.9 | +0.3 | +2.1 |

- **Measured:** B = 2.1642 ± 0.0016 (flat) and 2.2430 ± 0.0016 (reach) on the whole window. The shortfall for flat length is 0.0293 ± 0.0017.
- **The 1/N0 form passed. The other two did not.**
- **The remainder shrinks.** For flat length it is 0.0250 ± 0.0029 at #10¹², against 0.0327 ± 0.0013 in the eight lower windows (3.6 standard errors on rebuilt coils, 3.9 on the true values). For reach the drop is about 2 standard errors.
- **Why the eight windows looked level:** a 1/N0 law for the whole shortfall minus the 1/N0² slow-wave part is nearly constant between N0 = 10 and 20 (`results/slow_wave_cut.md`, last tables).
- **The gaps go the other way.** For them a/N0² + b/N0³ predicted the ninth window (+0.3 standard errors) and a/N0 + b/N0² is 2.1 off. This comparison was not announced beforehand.
- **A caution:** fitted without the lowest window, the 1/N0² form misses by 2.3 (flat) and 2.7 (reach) standard errors, not 3.2 and 3.7.

## Correction: the random-matrix (CUE) limit

While preparing the note I found that the CUE limit used below was biased low.
- **What was wrong.** The limit was a plain average of B over matrix sizes N ≥ 12. But CUE's B approaches its limit like 1/N², and at N = 12 it is still about 0.005 short. So the average sat below the true limit by about twice its own quoted error.
- **What was done.** Three high-precision runs were added (N = 48, 64, 96, about 3 million coils each). The limit is now the intercept of the fit B = B∞ + b/N² over N ≥ 12 (`analysis/cuelimit.py`, `results/cue_limit.md`). It agrees with the fit that adds a 1/N⁴ term and with the plain average over N ≥ 48.
- **The gap statistic is unaffected:** it reaches its limit by N = 6.

| CUE limit | old (average over N ≥ 12) | current |
|---|---|---|
| Flat length | 2.1917 ± 0.0010 | 2.1935 ± 0.0007 |
| Reach | 2.2734 ± 0.0010 | 2.2770 ± 0.0007 |
| Gap | 1.8471 ± 0.0008 | 1.8473 ± 0.0005 |

## Current headline numbers

All from `scripts\analyze.ps1`; details and tables are in `docs/note.md`. "Eight windows" are the ones below zero #10¹², from which the predictions were made.

| Quantity | Flat length | Reach | Gap (control) |
|---|---|---|---|
| Zeta B, lowest window to #10¹⁴ | 2.1290 → 2.1724 | 2.2059 → 2.2525 | 1.8190 → 1.8425 |
| Shortfall below the CUE limit | 0.0646 → 0.0211 | 0.0711 → 0.0244 | 0.0283 → 0.0048 |
| Free power α (1σ range), eight windows | 0.75 (0.66–0.83) | 0.68 (0.59–0.76) | 0.97 (0.82–1.12) |
| Free power α (1σ range), nine windows | 0.84 (0.78–0.90) | 0.79 (0.73–0.84) | 1.17 (1.06–1.27) |
| Free power α (1σ range), ten windows | 0.90 (0.85–0.95) | 0.85 (0.81–0.90) | 1.27 (1.18–1.37) |
| Free power α (1σ range), eleven windows | 0.95 (0.91–1.00) | 0.91 (0.87–0.95) | 1.35 (1.27–1.45) |
| Pure 1/N0, eleven windows: χ² / dof | 14.13 / 10 | 21.45 / 10 | 38.21 / 10 |
| Pure 1/N0², eleven windows: χ² / dof | 319.90 / 10 | 396.90 / 10 | 55.46 / 10 |
| a/N0 + b/N0²: χ² / dof, eight to eleven windows | 2.44 / 6, 3.47 / 7, 6.08 / 8, 11.89 / 9 | 2.66 / 6, 3.82 / 7, 6.73 / 8, 14.39 / 9 | 6.87 / 6, 11.23 / 7, 16.34 / 8, 23.54 / 9 |
| a/N0² + b/N0³: χ² / dof, eight to eleven windows | 6.87 / 6, 17.04 / 7, 23.08 / 8, 23.74 / 9 | 8.61 / 6, 22.13 / 7, 29.64 / 8, 30.43 / 9 | 3.80 / 6, 3.88 / 7, 5.12 / 8, 8.48 / 9 |
| Zeta's limit left free with pure 1/N0, against CUE, eleven windows | 0.6σ below | 1.6σ below | 5.0σ above |

The section just below was written on 2026-11-23 and refers to the eight windows.

**What changed in the conclusions:**
- **α moved slightly down** for coil sizes (0.77 → 0.75 for flat length, 0.72 → 0.68 for reach).
- **A pure 1/N0 law fits less well than reported below** (it was 2.4σ and 3.0σ from the CUE limit; it is now 2.8σ and 3.8σ). A 1/N0 law with a correction still fits well.
- **Everything else stands:** pure 1/N0² is ruled out, 1/N0² with a large correction is not, the copula carries the whole shortfall, the gaps show a shortfall of their own, and the hybrid model gives no definite prediction.

**Other things found while writing the note:**
- **The lowest zeros are less accurate than the rest** (`results/spotcheck_low.txt`): the error is 7.5×10⁻³ at zero #3 and falls below 10⁻⁶ from about zero #100,000. Only the start of the lowest window is affected.
- **A possible next measurement.** At zero #10¹² the two two-term forms predict shortfalls that differ by 0.0079 (flat length), about twice the error of a 300,000-coil window. The earlier caveat below, that a further test by brute force is out of reach, was too pessimistic.
- **The "BBLM prediction" column of `phase2_compare_*.md` was replaced** by the measured CUE curve read off at N_eff, because a leading-order 1/N² formula does not apply at sizes of 2 to 5.

## Where the deviation comes from (2026-11-24)

Four experiments on the origin of the shortfall. **They are section 9 of `docs/note.md` from draft 2 on, and the note has the final numbers.** This section is the working record. It was revised on the morning of 2026-11-24, when two things were corrected (see "What changed" at the end).

**The tools.** Two ideas are used throughout:
- **Rebuilt coils.** Z is determined by its zeros, so a coil's size can be rebuilt from the K zeros on each side of it plus a uniform background (`analysis/zeros_only.py`). With K = 64 or more this reproduces the true B to about 0.002 for every window and for CUE.
- **Waves.** Write the unfolded zeros as n + uₙ. The displacement uₙ is a sum of waves. For zeta the explicit formula gives one wave per prime power, at k·log p / N₀ cycles per zero. So filtering uₙ by frequency selects ranges of primes.

### 1. How many nearby zeros carry the shortfall? (`results/zeros_only.md`)

The same rebuilding was applied to zeta and to CUE for K = 1 to 100.
- **The shortfall is short-range.** Averaged over the windows, 48% of it is present with K = 1 (four zeros), 83% to 91% with K = 2 to 8, and all of it from K = 12 on.
- **The prime waves are visible but average out.** As K grows, zeta's rebuilt B wobbles by 0.004 to 0.014 between K = 12 and 100, while CUE's moves by 0.003. A plausible reason is the sharp edge of the window cutting through the long waves of the smallest primes.

### 2. Which wavelengths carry it? (`results/spectral_filter.md`)

Waves slower than ν_c cycles per zero were removed from zeta and from CUE with the same filter.
- **The filter removes what the explicit formula says.** The slow part of zeta's displacement correlates with the prime sum at 0.98–0.99 for ν < 0.1 (0.89 in one window where the prime-3 wave sits on the cut) and 0.92–0.97 for ν < 0.2.
- **Zeta has no wave slower than the prime 2's.** Zeta's B is unchanged by any cut below log 2 / N₀, in every window. CUE has waves at every frequency, and its coil-size B falls as they are removed (by 0.007 at ν_c = 0.03 and 0.030 at 0.06).
- **Most of the shortfall is in waves slower than 0.2 cycles per zero.** After removing them from both, the average difference is 0.0094 (from 0.0516). With cuts at 0.25 and 0.3 it is 0.0036 and 0.0030. So about 80% of the shortfall is carried by wavelengths longer than 5 spacings, and more than 90% by wavelengths longer than 4. These averages include a correction for the coarse cut on the CUE side (see "What changed").
- **Individual prime lines matter.** The difference at a given cut jumps from window to window by far more than the statistical error, depending on which prime's wave lies just above or below the cut.

### 3. A model that failed (`results/prime_transplant.md`)

CUE with its slow waves replaced by the primes' waves, with a random phase per prime (`analysis/prime_transplant.py`).
- **Its B depends on where the split is put.** For flat length it is about 0.02 above zeta with the split at 0.15, within about 0.015 of zeta at 0.2, 0.04 below at 0.25 and 0.08 below at 0.3.
- **The control shows why.** Gluing CUE's fast waves to another CUE matrix's slow waves raises B from 2.196 to 2.215–2.236. The slow and fast waves are not independent, and the model assumes they are.
- **So this is a negative result,** like the hybrid model of section 6 below, for a subtler reason. A match at one split is tuning.

### 4. The slow waves zeta cannot have (`results/slow_wave_cut.md`)

This one needs no model. For each window, the waves slower than the prime-2 wave were removed from CUE only (zeta has none; the same cut leaves zeta unchanged, which is the built-in check).

| Window | N₀ | Shortfall (flat) | Part due to CUE's slow waves | Share | Remainder |
|---|---|---|---|---|---|
| zeros 1–500k | 9.96 | 0.0657 | 0.0313 ± 0.0013 | 48% | 0.0343 ± 0.0034 |
| zeros 500k–1M | 11.19 | 0.0608 | 0.0278 ± 0.0012 | 46% | 0.0330 ± 0.0035 |
| from #10⁷ | 13.63 | 0.0518 | 0.0196 ± 0.0013 | 38% | 0.0323 ± 0.0031 |
| from #3×10⁷ | 14.61 | 0.0543 | 0.0175 ± 0.0012 | 32% | 0.0368 ± 0.0037 |
| from #10⁸ | 15.74 | 0.0472 | 0.0151 ± 0.0010 | 32% | 0.0321 ± 0.0031 |
| from #3×10⁸ | 16.76 | 0.0424 | 0.0131 ± 0.0010 | 31% | 0.0293 ± 0.0042 |
| from #10⁹ | 17.90 | 0.0408 | 0.0113 ± 0.0009 | 28% | 0.0295 ± 0.0044 |
| from #10¹⁰ | 20.08 | 0.0412 | 0.0081 ± 0.0010 | 20% | 0.0330 ± 0.0073 |

- **One identified mechanism explains about half the shortfall at the bottom and a fifth at the top.** Random matrices have slow waves; zeta has none below the prime 2's. This part is fixed by random-matrix simulation alone, with nothing fitted to zeta. It scales with the square of the cut, so it falls like 1/N₀² (3.66/N₀² for flat length, 4.78/N₀² for reach, with N₀ at the top of the window).
- **The remainder does not move.** For flat length it is 0.0327 ± 0.0013 (a constant fits with probability 0.91). Fitting remainder ∝ N₀^(−β) gives β = 0.14 ± 0.20: no detectable decay, and a 1/N₀ decay is excluded at about 4σ. For reach it is 0.0324 ± 0.0014, with β = −0.35 ± 0.22.
- **So over N₀ = 10 to 20, the measured height dependence of the shortfall comes from the explained part.** On the true values of B: B plus the slow-wave part of its window is 2.1624 ± 0.0015 in every window (χ² = 3.7 for 7), which is 0.0312 ± 0.0016 below the CUE limit.
- **This agrees with a fit already in the note.** Section 6 of the note reports that B = L − c/N₀² fits with L = 2.1607 ± 0.0024 and c = 3.19. Draft 1 read that as "ruled out, because the limit lands 13σ below CUE". The decomposition gives the same form independently, with a derived coefficient (3.40 in the same convention).
- **The gaps behave differently.** Their shortfall has almost no slow-wave part (5% or less), and its remainder does decay with height (β = 0.97 ± 0.27).

**How to read it, carefully:**
- **What is established:** the split into the two parts, the size and 1/N₀² scaling of the first, and the absence of any trend in the second between N₀ = 10 and 20.
- **What is not:** that the remainder never closes. If zeta's B tends to the CUE value, as universality would suggest, the remainder must eventually shrink. Our range is short, and a slow decay (β up to about 0.5) is not excluded.
- **What the remainder is:** unknown. It lives in the waves between the prime-2 wave and about 0.25 cycles per zero (experiment 2), where zeta has a few discrete prime waves and CUE has a continuum.
- **Predictions at zero #10¹² for the flat-length shortfall:** 0.0377 ± 0.0016 from this two-part picture, against 0.0314 ± 0.0015 and 0.0235 ± 0.0009 from the two fitted forms. A 300,000-coil scan there (error about 0.0036) would separate the first from the third clearly and from the second only weakly.
- **The ingredient is known.** Berry (1988) and Berry–Keating (1999) say the zeros follow random matrices only up to about N₀/log 2 spacings, the wavelength of the prime-2 wave. What is new is the size of the effect on B.

### What changed between the first numbers (night of 23–24 November) and draft 2

The first pass gave shares of 51% → 19% and a remainder of 0.0323 ± 0.0013. Three things were redone before the numbers went into the note:
- **One setting for all windows.** In the first pass only the lowest window had its cut placed at the top of the window; the others used the mean height, which put the cut above the prime-2 wave in part of the second window. All eight now use the top.
- **Errors for the slow-wave part.** They are now paired differences (plain and cut CUE are the same matrices), and they are carried into the level 2.1624 ± 0.0015.
- **The cut on the CUE side.** A matrix of size 256 has waves only at k/256, so a cut moves in steps of 0.004 cycles per zero, and the first pass was misplaced by up to 4% (two windows even shared the same value). `slow_wave_cut.py` now measures CUE for every number of removed waves from 6 to 16 and interpolates. The remainder became steadier: χ² for a constant went from 3.5 to 2.7 (flat) and from 9.7 to 5.2 (reach).
- **The same issue in experiment 2** was handled more lightly: the averages quoted there move CUE's B to the exact cut by interpolation (`results/spectral_filter.md`). Without that step the averages after cuts at 0.2, 0.25 and 0.3 would read 0.0060, 0.0098 and 0.0069 and not fall steadily. A rerun with cuts placed exactly on the CUE steps is still to do.

---

# Working record: Phase 2 results (2026-11-23, written before the correction above)

## Data and precision

- **New scans** (`scripts/run_phase2.ps1`, ZetaCoils on 20 threads, 36 minutes in all): 100k coils from #10¹⁰, 300k from #10⁹, 300k from #3×10⁸, 500k from #3×10⁷, plus 900k and 800k more coils continuing the existing #10⁸ and #10⁷ runs. Every run passed the scanner's count check (`data/runs.log`).
- **Joined windows:** the #10⁷ and #10⁸ windows are now 1,000,000 consecutive coils each (old zip + new CSV; `stats.py` checks there is no gap).
- **Precision** (`results/phase2_spotcheck.txt`, 11 coils per new file against mpmath's `zetazero`):
  - up to #10⁹, the largest difference is 3.9×10⁻⁷ to 9.5×10⁻⁷, which is the CSV's 6-decimal rounding;
  - at #10¹⁰ it is 2.4×10⁻⁶, a little above rounding, but still 7.6×10⁻⁶ of the local zero spacing. The zero numbering is right everywhere.

## 1. B at every height

Block-bootstrap standard errors, blocks of 1,000 coils. Sources: `phase2_flat.json`, `phase2_3d.json`, `phase2_reach.json`.

| Window | coils | N0 = ln(t/2π) | B (flat length) | B (3D length) | B (reach) |
|---|---|---|---|---|---|
| zeros 1–500k | 500k | 9.94 | 2.1290 ± 0.0022 | 2.1252 ± 0.0023 | 2.2059 ± 0.0024 |
| zeros 500k–1M | 500k | 11.19 | 2.1356 ± 0.0024 | 2.1317 ± 0.0024 | 2.2114 ± 0.0026 |
| from #10⁷ | 1M | 13.63 | 2.1430 ± 0.0020 | 2.1399 ± 0.0020 | 2.2195 ± 0.0021 |
| from #3×10⁷ | 500k | 14.61 | 2.1426 ± 0.0029 | 2.1395 ± 0.0029 | 2.2201 ± 0.0031 |
| from #10⁸ | 1M | 15.74 | 2.1471 ± 0.0020 | 2.1443 ± 0.0020 | 2.2247 ± 0.0021 |
| from #3×10⁸ | 300k | 16.76 | 2.1517 ± 0.0036 | 2.1487 ± 0.0036 | 2.2316 ± 0.0040 |
| from #10⁹ | 300k | 17.90 | 2.1555 ± 0.0036 | 2.1531 ± 0.0036 | 2.2299 ± 0.0039 |
| from #10¹⁰ | 100k | 20.08 | 2.1531 ± 0.0062 | 2.1507 ± 0.0062 | 2.2269 ± 0.0069 |

- B keeps rising with height for all three size measures, and stays well below the CUE limit (2.1917 flat, 2.2734 reach) at every height.
- The old #10⁸ value (2.1515 ± 0.0064 from 100k coils) was a little high. With 1M coils it is 2.1471 ± 0.0020.
- Flat and 3D length still agree closely. Reach is higher with the same trend.

## 2. How fast zeta approaches the CUE value (the α refit)

The deficit is d = B_∞(CUE) − B. Fits by `analysis/fit_alpha.py` (outputs `phase2_alpha_flat.md`, `phase2_alpha_reach.md`). The CUE limit's uncertainty is treated as one shared offset for all windows.

| Fit, all 8 windows | flat length | reach |
|---|---|---|
| d = c/N0^α, α free | **α = 0.77** (1σ: 0.68–0.87), χ² 2.5 / 6 dof | **α = 0.72** (0.63–0.81), χ² 2.6 / 6 |
| fixed α = 1 | χ² 8.4 / 7 (p = 0.30), 2.4σ from the best α | χ² 11.8 / 7 (p = 0.11), 3.0σ from the best α |
| fixed α = 2 | χ² 144 / 7 (p ~ 10⁻²⁷) | χ² 163 / 7 (p ~ 10⁻³¹) |
| d = a/N0 + b/N0² | a = 0.81 ± 0.07, b = −1.9 ± 0.8, χ² 2.45 / 6 | a = 0.93 ± 0.07, b = −2.5 ± 0.8, χ² 2.6 / 6 |
| d = a/N0² + b/N0³ | a = 18.6 ± 1.0, b = −125 ± 11, χ² 6.2 / 6 | a = 20.8 ± 1.1, b = −142 ± 11, χ² 7.2 / 6 |
| zeta limit left free, α = 1 | 2.180 ± 0.005 (2.4σ below CUE) | 2.258 ± 0.005 (3.0σ below CUE) |
| zeta limit left free, α = 2 | 2.161 ± 0.002 (12σ below CUE) | 2.238 ± 0.003 (13σ below CUE) |

Without the lowest window (zeros 1–500k, whose heights spread over N0 ≈ 1–11): α = 0.76 (0.62–0.89) flat and 0.73 (0.59–0.86) reach. Fixed α = 1 then gives χ² 5.6/6 (p = 0.47) and 6.5/6 (p = 0.37).

`compare.py`'s quick log-space fit agrees: α = 0.77 ± 0.10 (`phase2_compare_flat.md`). The preliminary result was α = 0.71 ± 0.23, so the new data cut the error by more than half and moved the centre only slightly.

**Answers to the Phase 2 questions:**
- **Is α = 2 still excluded?**
  - **As a pure power, yes, decisively.** Even letting zeta's limit float freely, α = 2 would need that limit 12–13σ below CUE's. Deficit × N0² keeps growing over the range (6.2 → 15.6 for flat length).
  - **But 1/N0² as the leading term, with a large negative 1/N0³ correction, is not excluded.** It fits acceptably: χ² 6.2/6 for flat (p ≈ 0.4) and 7.2/6 for reach. It is only mildly disfavoured against 1/N0 plus a correction: Δχ² ≈ 4 with all windows, and 0.3 (flat) or 1.8 (reach) without the lowest window. The needed correction is large (b/a ≈ −6.7), which is unnatural but not impossible. See section 5 for why this matters.
- **Is α = 1 still a good fit?** It depends on what is meant:
  - **As the leading behaviour, yes.** An exact 1/N0 term plus a modest 1/N0² correction fits as well as the best single power law (χ² 2.45 vs 2.51, same number of parameters). Over N0 = 10–20 the data can't tell "α ≈ 0.77" from "1/N0 with a correction".
  - **As a pure single power, it is in mild tension:** 2.4σ (flat) and 3σ (reach) with all windows, 1.7σ and 2σ without the lowest window.
- **Plain summary:** over these heights the gap to the random-matrix value closes about as fast as 1/log T (best single power 0.72–0.77). But heights up to #10¹⁰ can't tell a genuine 1/log T law from a 1/(log T)² law with a large next-order correction.

## 3. The whole deficit sits in the neighbour correlations

`analysis/copula_compare.py` (outputs `phase2_copula_flat.md`, `phase2_copula_reach.md`).

The Gaussian-copula prediction depends on the lag-1 and lag-2 correlations ρ₁, ρ₂ of log size only through
**r = corr(X₀ − X₋₁, X₀ − X₁) = (1 − 2ρ₁ + ρ₂) / (2(1 − ρ₁))**,
the correlation of the two drops from a coil to its neighbours. A higher r makes "bigger than both neighbours" more likely, so B goes down.

- **In CUE, ρ₁ and ρ₂ keep growing with N** (ρ₁ = 0.16 at N = 12, 0.44 at N = 80), **but r stays at about 0.39** and B stays flat. So comparing ρ₁ directly between zeta and CUE would mislead; r is the quantity to compare.
- **In zeta, r is higher than CUE's and falls slowly toward it:** 0.431 at N0 = 9.9 to 0.412 at N0 = 20.1 for flat length (0.399 to 0.378 for reach, against CUE's ≈ 0.355).
- **The copula prediction alone accounts for the zeta–CUE gap:**
  - **Flat length:** the gap in copula B (CUE copula limit 2.1843 minus zeta's copula B) is 93–112% of the gap in measured B at every height.
  - **Reach:** 88–115%.
  - **The remainder from log size not being exactly Gaussian** (B − B_cop) is about 0.005–0.014 for zeta and 0.007 for CUE: similar, and not the source of the deficit.
- **The copula part approaches CUE closer to 1/N0 than B does** (`phase2_alpha_cop_flat.md`, `phase2_alpha_cop_reach.md`). Free α:
  - flat 0.88 (0.84–0.92) and reach 0.88 (0.84–0.92) with all windows,
  - 0.92 (0.86–0.99) and 0.91 (0.85–0.98) without the lowest window, where fixed α = 1 fits well (p = 0.66 and 0.60).

  A 1/N0 + 1/N0² form fits in every case. Pure α = 2 is excluded by more than 14σ.

**What this means:** zeta's lower B comes from the drops to the left and right neighbour being more strongly correlated than in CUE, by an amount that shrinks roughly like 1/log T. That is a sharper target than B itself, because the copula B has smaller errors (a third to two thirds of B's). **This is a description, not yet an explanation.** The next step (Phase 3b) is to check whether the hybrid Euler–Hadamard model reproduces zeta's r(N0) as well as its B.

## 4. Matching CUE size

- **The CUE size N with the same B as zeta** rises from 4.8 to 6.1 across the windows (`phase2_compare_flat.md`), that is from about 0.48·N0 down to 0.30·N0. So no fixed-ratio "effective N" describes B.
- **BBLM's N_eff** is 2.3–4.6 here, still below the matching N.
- **Unchanged conclusion:** BBLM's N_eff was derived for spacing statistics, and B also depends on amplitudes.

## 5. Control: B for the zero gaps themselves

To test whether the slow approach comes from amplitudes, I computed B with the **gap** between consecutive zeros as the size. That is a pure spacing statistic.
- **Commands:** `stats.py --size gap`, and `cue.py`, which now also reports gaps.
- **Outputs:** `phase2_gap.json`, `phase2_compare_gap.md`, `phase2_alpha_gap.md`, `phase2_copula_gap.md`.
- **Reproducibility:** the CUE rerun reproduced the old flat and reach numbers exactly on this PC.

**CUE:** gap-B reaches its limit **1.8471 ± 0.0008** by N = 6 and stays flat up to N = 80.

| Window | N0 | gap-B (zeta) | deficit vs CUE | flat-length deficit (section 2) |
|---|---|---|---|---|
| zeros 1–500k | 9.94 | 1.8190 ± 0.0016 | 0.0280 | 0.0627 |
| zeros 500k–1M | 11.19 | 1.8212 ± 0.0018 | 0.0259 | 0.0560 |
| from #10⁷ | 13.63 | 1.8245 ± 0.0015 | 0.0226 | 0.0487 |
| from #3×10⁷ | 14.61 | 1.8250 ± 0.0020 | 0.0220 | 0.0491 |
| from #10⁸ | 15.74 | 1.8277 ± 0.0016 | 0.0193 | 0.0445 |
| from #3×10⁸ | 16.76 | 1.8307 ± 0.0026 | 0.0163 | 0.0400 |
| from #10⁹ | 17.90 | 1.8351 ± 0.0025 | 0.0119 | 0.0362 |
| from #10¹⁰ | 20.08 | 1.8376 ± 0.0047 | 0.0094 | 0.0386 |

- **It matches published work:** the first million gaps give a turning-point fraction of 0.7092, which is Tarnopolski's 0.709 (`docs/literature.md`).
- **Zeta's gaps have their own deficit,** with B below 2 because neighbouring gaps are anti-correlated. It is below every CUE value from N = 5 up, so no CUE size matches it.
- **Its decay looks much like the coil sizes':**
  - free α = 0.98 (1σ 0.83–1.14),
  - pure 1/N0² excluded (χ² 42/7),
  - 1/N0 + 1/N0² fits (χ² 6.9/6),
  - **1/N0² + 1/N0³ fits best** (χ² 3.9/6; b/a ≈ −6.4, about the same ratio as for coil sizes).
- **The copula carries this deficit too** (87–123% of it).
- **The BBLM prediction can't be tested properly here.** CUE's gap-B is already flat by N = 6, so its 1/N² coefficient is poorly determined (the N = 4–10 fit has χ² 25.7/4). The "BBLM prediction" column in `phase2_compare_gap.md` should not be trusted for gaps.

**What this changes:**
- **The slow approach is not specific to amplitudes.** The gaps alone show a deficit of the same kind. The Phase 1b remark that "B approaches an order slower than spacing statistics, so amplitudes are responsible" is **withdrawn**: it compared B with the theory for the nearest-neighbour spacing distribution, not with a measured spacing analogue of B.
- **What is left for amplitudes:** the coil-size deficit is 2.2 to 4 times the gap deficit, and that ratio grows with height. The coil deficit also decays a little more slowly (free α 0.77 vs 0.98; the 1σ ranges barely overlap). That is weak evidence that amplitudes add a slower component on top of what the spacings already do.

## 6. Phase 3b: the hybrid Euler–Hadamard model

**The model** (Gonek, Hughes, Keating, *Duke Math. J.* 136 (2007)): ζ(½+it) ≈ P_X · Z_X.
- **P_X** is the Euler product over primes up to X.
- **Z_X** is a smoothed product over zeros. Following their Section 4, the zeros are replaced by the eigenangles of a Haar unitary matrix, and the primes get independent random phases (their "splitting" assumption).

**Implementation:** `analysis/hybrid.py`.
- **Exact periodised form** (derivation in the docstring): the CUE characteristic polynomial with its Fourier modes below frequency log X tapered away, plus the primes up to X supplying those frequencies.
- **Checked numerically** against the direct sum: `python analysis/hybrid.py --check`.
- **Settings tried:**
  - matrix size N = round(N0) (their N = [log T]) or N = 48 (close to the large-N limit),
  - weight u smooth (support [1, e], allowed by their remark) or sharp (their Theorem 1 as stated).
- **The model's zeros are exactly the CUE eigenangles;** the primes change amplitudes only.

**Results** (`hybrid_scan.json`, `hybrid_report_flat.md`, `hybrid_report_reach.md`; 200k coils per point). Flat-length B, N = round(N0), smooth weight:

| N0 | X = 1 (no primes) | X = 3 | X = 10 | X = 30 | X = 100 | zeta |
|---|---|---|---|---|---|---|
| 10 | 2.176 | 2.183 | 2.095 | 2.034 | 2.026 | 2.129 |
| 15 | 2.185 | 2.185 | 2.156 | 2.106 | 2.057 | 2.144 |
| 20 | 2.188 | 2.183 | 2.173 | 2.146 | 2.108 | 2.153 |

(Errors ±0.003–0.006; zeta interpolated to these N0.)

- **Check:** with no primes (X = 1) the model gives the CUE values, as it should.
- **B falls steadily as X grows,** in every setting.
  - N = 48 behaves the same way.
  - The sharp weight at N0 = 15 gives 2.201, 2.148, 2.132, 2.105, 2.092 for X = 1, 3, 10, 30, 100.
  - **So the model has no X-independent prediction for B.** For moments, Gonek–Hughes–Keating show the X-dependence cancels; for this local statistic it doesn't. Within their range X ≲ (log T)², the model's B runs from the CUE value down to well below zeta's.
- **Zeta's B lies inside that range,** so for each height some X* matches it.
  - With N = round(N0) and the smooth weight, X* = 6, 11, 13, 14, 23 for N0 = 10–20.
  - That puts the model's zero product at M* = N0/(e^γ log X*) ≈ 3.0–3.8 zeros, about a coil and its neighbours.
  - **But this is not robust:** with the sharp weight at N0 = 15 the match is at X* ≈ 4 (M* ≈ 6). The matching X depends on a modelling choice, so it carries no physical meaning yet.
- **Even where B matches, the correlations don't.** The model's ρ₁ and ρ₂ are much lower than zeta's (N0 = 15, X = 10: +0.108/−0.048, against zeta's +0.184/+0.050 at N0 = 15.7). Only the combination r that sets B comes out close.
- **The gaps can't be reproduced by construction.** The model's zeros are CUE, so it gives CUE gap-B (1.847). Zeta's own gap deficit (section 5, 24–45% of the coil deficit) lies outside the model.

**What this means:**
- **The hybrid model, with primes independent of zeros, is not a predictive model for B.** My interpretation of why: the primes up to X carry frequencies up to log X, i.e. wavelengths of 2π/log X. Once log X is a sizeable fraction of N0, that is only a few zero spacings. On that scale, treating primes as independent of zeros cuts the real link between a coil's size and its nearby zeros, and B is exactly a statistic on that scale.
- **Hypothesis 3 is neither confirmed nor ruled out.** ("Prime corrections explain the deficit.") This model can't perform the test.
- **What could:** a model in which the zeros themselves carry arithmetic correlations (Bogomolny–Keating), since zeta's gaps already deviate from CUE; or lower-order terms from the L-functions ratios conjecture. Both are much harder, and are beyond this project's current scope.

**Reproduce:**

```
python analysis/hybrid.py --N0 10 12.5 15 17.5 20 --X 1 3 10 30 100 --nmode match --coils 200000 --json results/hybrid_scan.json
python analysis/hybrid.py --N0 10 12.5 15 17.5 20 --X 1 3 10 30 100 --nmode fixed --nfixed 48 --coils 200000 --json results/hybrid_scan.json
python analysis/hybrid.py --N0 15 --X 1 3 10 30 100 --nmode match --weight sharp --coils 200000 --json results/hybrid_scan.json
python analysis/hybrid_report.py --scan results/hybrid_scan.json --zeta results/phase2_flat.json --size flat --out results/hybrid_report_flat
python analysis/hybrid_report.py --scan results/hybrid_scan.json --zeta results/phase2_reach.json --size reach --out results/hybrid_report_reach
```

## Caveats

- **Same limit assumed:** we assume zeta's limit equals the CUE limit (standard random-matrix universality, not proven for this statistic). A pure α = 1 power law and "same limit as CUE" are in mild (2.4–3σ) tension. With a next-order 1/N0² term, both fit. Heights up to N0 = 20 can't separate these. Each extra unit of N0 needs zeros about e ≈ 2.7 times higher, so a decisive test by brute force is out of reach.
- **The highest window is the weakest:** only 100k coils (±0.006), and spot-checked precision there is 2.4×10⁻⁶ rather than at rounding level. It doesn't drive the fits: without it, α moves by 0.01–0.02 and the copula α not at all (the "Without the highest window" blocks in the `phase2_alpha_*.md` files).
- **Flat, 3D and reach use the same coils,** so their agreement is not independent confirmation.
- **The best-fit χ² values are on the low side** (about 2.5 for 6 dof), which may mean the block-bootstrap errors are slightly generous. That would make the α ranges slightly conservative. It doesn't change the conclusions.
- **The CUE copula limit's error is estimated from the spread across N,** because `cue.json` stores no errors for ρ₁ and ρ₂. CUE's copula B also creeps up slightly, from 2.180 at N = 12 to about 2.186 at large N. A shift of that size in the limit would move the copula-α numbers somewhat.
- **The lowest window** (zeros 1–500k) spans N0 ≈ 1–11, so a single N0 = 9.94 is an approximation. Fits are reported with and without it.
- **Literature (Phase 1b, `docs/literature.md`):** no prior study of B was found.
  - Hall and others study Mₙ = max |ζ| between zeros (our reach) through moments, not ordering.
  - Tarnopolski (2019) gives the turning-point fraction for zero spacings (0.709). Our data reproduce it exactly (0.7092, `analysis/turning_points.py`); for gaps, B = 1.820.
  - **Context for α:** CUE spacing corrections are 1/N² (Bornemann–Forrester–Mays), and BBLM map zeta's spacing distribution onto that. The gap control (section 5) shows that a spacing analogue of B nonetheless behaves much like the coil-size B over these heights. So that comparison does **not** single out amplitudes.
  - **Not yet done:** a MathSciNet search.

![B, flat length, Phase 2](phase2_compare_flat.png)

## Reproduce Phase 2

```
powershell -ExecutionPolicy Bypass -File scripts\run_phase2.ps1
```

This runs the scans (skipped if their CSVs exist in `data\`), then writes every Phase 2 file in `results\`:
- the spot-checks,
- `stats.py` for each size,
- `compare.py`,
- `fit_alpha.py`, for B and for the copula B,
- `copula_compare.py`.

While the CSVs are in `data\`, the scans are skipped and only the analysis reruns.

---

# Preliminary results (2026-11-23, before Phase 2)

**Status at the time:** first pass on existing data. Kept for comparison. Superseded by the Phase 2 section above.

## Data

ZetaCoils runs from the sibling repo `../ZetaFunction/data/`:
- coils 1–500,000 and 500,001–1,000,000,
- 200,000 coils from zero #10⁷,
- 100,000 coils from zero #10⁸.

The CUE side is `analysis/cue.py`: 400,000 coils per matrix size N, for N = 2–80.

## 1. B for zeta, three ways of measuring coil size

Block-bootstrap standard errors, blocks of 1,000 coils.

| Window | N0 = ln(t/2π) | B (flat length) | B (3D length) | B (reach) |
|---|---|---|---|---|
| zeros 1–500k | 9.94 | 2.1290 ± 0.0022 | 2.1252 ± 0.0023 | 2.2059 ± 0.0024 |
| zeros 500k–1M | 11.19 | 2.1356 ± 0.0023 | 2.1317 ± 0.0023 | 2.2114 ± 0.0024 |
| from #10⁷ | 13.60 | 2.1384 ± 0.0041 | 2.1348 ± 0.0040 | 2.2182 ± 0.0047 |
| from #10⁸ | 15.73 | 2.1515 ± 0.0064 | 2.1486 ± 0.0064 | 2.2290 ± 0.0074 |

- B rises with height for every size measure.
- Flat and 3D length agree closely, because depth adds almost nothing to the length.
- Reach gives higher B but the same trend.

## 2. Most of B comes from neighbour correlations

The Gaussian-copula formula predicts B from only the lag-1 and lag-2 correlations of log size:

| Window | ρ₁ | ρ₂ | B (measured) | B (copula prediction) | Share of excess over 2 explained |
|---|---|---|---|---|---|
| zeros 1–500k | +0.086 | −0.040 | 2.129 | 2.115 | 89% |
| zeros 500k–1M | +0.113 | −0.015 | 2.136 | 2.122 | 90% |
| #10⁷ | +0.155 | +0.024 | 2.138 | 2.131 | 95% |
| #10⁸ | +0.185 | +0.053 | 2.152 | 2.136 | 90% |

So B is mostly a repackaging of how alike neighbouring coils are. The other ~10% comes from log size not being exactly Gaussian. That is an honest limit on how "new" B is.

## 3. Comparison with random matrices (CUE)

- **CUE limit for flat length:** B_∞ = 2.1917 ± 0.0010, the mean over N ≥ 12. B is flat from about N = 12 to 80.
- **CUE limit for reach:** 2.2734 ± 0.0010.
- **CUE approach to the limit:** B_CUE(N) ≈ B_∞ − 1.5/N² for N = 4–10 (χ²/dof 0.6/4).
- N = 2 and 3 are degenerate (B = 1 and 2 exactly), so the CUE curve is only meaningful from N = 4.

**Zeta sits well below the CUE limit, and the gap shrinks slowly:**

| Window | N0 | deficit B_∞ − B (flat) | deficit × N0 | CUE size N with the same B |
|---|---|---|---|---|
| zeros 1–500k | 9.94 | 0.063 | 0.62 | 4.8 |
| zeros 500k–1M | 11.19 | 0.056 | 0.63 | 5.0 |
| #10⁷ | 13.60 | 0.053 | 0.72 | 5.2 |
| #10⁸ | 15.73 | 0.040 | 0.63 | 5.8 |

**Approach rate:** fitting deficit = c/N0^α gives α = 0.71 ± 0.23 for flat length and α = 0.75 ± 0.24 for reach.
- α = 1 fits well: χ² = 2.8 (flat) and 1.4 (reach), on 3 dof.
- α = 2 is strongly disfavoured: χ² = 25.9 and 22.6, on 3 dof.

So zeta's B approaches the random-matrix value roughly like **1/ln(t/2π)**, while CUE's own finite-size effect falls off like 1/N².

**The BBLM effective size doesn't describe this statistic.** At our heights N_eff = N0/√(12Λ) is 2.3–3.6, where CUE gives B ≤ about 2.10 (and exactly 2 at N = 3). Zeta's B instead matches CUE at N ≈ 4.8–5.8, roughly 0.4·N0, and that ratio is not constant. This isn't a contradiction of BBLM, whose N_eff was derived for spacing statistics, but B evidently depends on more than spacings: amplitudes enter too.

## 4. Possible explanation to test next

Coil sizes follow the prime tide (correlation about 0.95 in earlier work). Arithmetic corrections from the primes typically enter at order 1/log T, which would explain α ≈ 1. The hybrid Euler–Hadamard model (prime product × CUE part) is the natural test: does it reproduce both the deficit and its 1/N0 decay?

## Caveats (preliminary)

- **Only 4 zeta windows,** and the two 1M halves overlap in height (N0 9.9 vs 11.2). The fit of α leans on them.
- **We assume zeta's limit equals the CUE limit.** That is standard (random-matrix universality) but not proven for this statistic.
- **Not confirmed above #10⁸.** More heights (10⁹, 10¹⁰) would test α directly.
- **CUE coils** use the characteristic polynomial on the unit circle, with flat length and reach only. There is no 3D analogue, but depth barely matters for zeta.
- **The literature check is a first pass** (docs/literature.md).

![B, flat length](compare_flat.png)
