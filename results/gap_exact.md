# The gap version of B for random matrices, calculated

A gap between consecutive eigenangles is big if it is larger than both neighbouring gaps; p is the probability of that and B = 1/p − 1. Here B is calculated from the determinantal formulas for Haar unitary matrices (see `analysis/gap_exact.py`), for each matrix size N of the simulation and for the limit of large N (the sine process). The simulated values are those of `results/cue.json`.

## Result

- **Large-N limit, calculated:** p = 0.351245, **B = 1.8470** (more digits: 1.8470176).
- **Large-N limit, from the simulation** (the value used in the note): 1.8473 ± 0.0005. Simulated minus calculated is +0.0003, which is +0.6 standard errors.
- **What the difference does to zeta's gap shortfalls:** with the calculated limit every one of them would be 0.0003 smaller. The note keeps the simulated limit, because the predictions tested in its sections 10 and 11 were made with it.
- **All 18 simulated sizes against the calculated values:** χ² = 13.6 for 18 values.

## Size by size

| N | calculated p | calculated B | simulated B | simulated minus calculated | in standard errors |
|---|---|---|---|---|---|
| 4 | 0.348064 | 1.8730 | 1.8785 ± 0.0024 | +0.0055 | +2.3 |
| 5 | 0.350243 | 1.8552 | 1.8523 ± 0.0022 | -0.0028 | -1.3 |
| 6 | 0.350822 | 1.8504 | 1.8484 ± 0.0027 | -0.0020 | -0.8 |
| 7 | 0.351034 | 1.8487 | 1.8512 ± 0.0028 | +0.0025 | +0.9 |
| 8 | 0.351127 | 1.8480 | 1.8455 ± 0.0030 | -0.0025 | -0.8 |
| 10 | 0.351199 | 1.8474 | 1.8471 ± 0.0022 | -0.0003 | -0.1 |
| 12 | 0.351223 | 1.8472 | 1.8478 ± 0.0021 | +0.0006 | +0.3 |
| 14 | 0.351233 | 1.8471 | 1.8476 ± 0.0019 | +0.0005 | +0.3 |
| 16 | 0.351238 | 1.8471 | 1.8479 ± 0.0023 | +0.0008 | +0.4 |
| 20 | 0.351242 | 1.8470 | 1.8478 ± 0.0025 | +0.0008 | +0.3 |
| 24 | 0.351243 | 1.8470 | 1.8448 ± 0.0021 | -0.0022 | -1.1 |
| 32 | 0.351244 | 1.8470 | 1.8475 ± 0.0031 | +0.0005 | +0.1 |
| 40 | 0.351245 | 1.8470 | 1.8468 ± 0.0024 | -0.0002 | -0.1 |
| 48 | 0.351245 | 1.8470 | 1.8464 ± 0.0011 | -0.0006 | -0.6 |
| 60 | 0.351245 | 1.8470 | 1.8482 ± 0.0024 | +0.0012 | +0.5 |
| 64 | 0.351245 | 1.8470 | 1.8480 ± 0.0010 | +0.0010 | +1.0 |
| 80 | 0.351245 | 1.8470 | 1.8447 ± 0.0028 | -0.0023 | -0.8 |
| 96 | 0.351245 | 1.8470 | 1.8477 ± 0.0008 | +0.0006 | +0.8 |
| limit | 0.351245 | 1.8470 | 1.8473 ± 0.0005 (fit over N ≥ 12) | +0.0003 | +0.6 |

## Checks of the calculation

- **Probabilities add up to 1.** For three consecutive gaps, the chances that the first, the middle or the last is the largest sum to 1 within 1.8e-15 for every N.
- **Symmetry.** "First largest" and "last largest" agree within 3.3e-16.
- **N = 4 a second way.** Integrating the eigenangle density directly, with scipy's adaptive rule, gives p = 0.348064324. The determinantal calculation gives 0.348064324. The difference is 7.3e-12.
- **More nodes.** Repeating everything with a finer discretisation changes B by at most 3.6e-14.
- **Small sizes by hand.** N = 2 gives p = 1/2 and N = 3 gives p = 1/3 exactly, for any size measure (note, section 3); the calculation starts at N = 4.

## What it means

- **The middle gap of three is the largest more often than one time in three:** p = 0.3512 against 1/3. The first and the last are each the largest with probability 0.3244.
- **The gap statistic converges fast, from above.** The calculated B is 0.0260 above its limit at N = 4, 0.0034 at N = 6, 0.0010 at N = 8 and 0.00017 at N = 12.
- **The simulation is confirmed** for this statistic, size by size, and so is the limit taken from it.

