# ZetaCoils

Scans a range of zeta zeros on the critical line and writes one CSV row per coil (zero k to zero k+1). The math is the same as in the author's "zeta corkscrew" drawing page (a separate project, not published here), so the numbers match.

## Run

Requires the .NET 8 SDK.

```
dotnet run -c Release -- --from 1 --count 100000 --out coils.csv
```

| Option | Meaning | Default |
|---|---|---|
| `--from N` | first coil (zero N → N+1) | 1 |
| `--count N` | number of coils | 10000 |
| `--out PATH` | CSV file | coils.csv |
| `--samples N` | points per coil for lengths and reach | 64 |
| `--chunk N` | zeros per parallel chunk | 4000 |
| `--threads N` | worker threads | all cores |
| `--top N` | rows in the near-miss summaries | 15 |

It prints a summary: count checks, big-coil counts, the distribution of smaller coils between big coils (next to the random-sequence baseline), the Gram failure rate, and the coils closest to the cardioid threshold.

## CSV columns

| Column | Meaning |
|---|---|
| coil_start_zero, coil_end_zero | zero numbers |
| start_t, end_t, gap | zero heights and the gap between them |
| unfolded_gap | gap × ln(t/2π)/2π (average 1 at every height) |
| turn_pi | how far θ(t) turns during the coil, in units of π |
| flat_length, length_3d | coil length head-on, and in 3D with t as length |
| reach | largest \|ζ(½+it)\| on the coil |
| crest_t | height t where that largest value occurs |
| type | big = 3D length longer than both neighbors |
| smaller_to_next_big | on big coils: smaller coils before the next big one |
| b_over_a_with_next | limaçon ratio from this coil and the next: (R₁−R₂)/(R₁+R₂) |
| inner_loop_b_over_a | this coil as the inner loop, its larger neighbor as the outer loop |
| gram_turn | ok, two (both zeros in one half-turn of θ), or skip (a half-turn with no zero) |

## Method and limits

Riemann–Siegel Z(t) with the C₀ correction. Zeros are numbered from a good Gram point below each chunk and checked against a good Gram point above it; chunks that fail are rescanned 4× finer with both anchors moved 40 Gram points further out, and any that still fail are reported (exit code 3). The anchors are moved because a good Gram point is itself off by two zeros in rare spots (the first is near zero #13,999,525), which fails the check without any zero being missed. A 40× finer scan runs wherever |Z| dips toward zero without crossing, to catch close pairs. Heights are good to about 3 decimals above t ≈ 1,000; the first few dozen zeros can be off by up to 0.01. Speed scales with √t per evaluation: about 25 s for the first 200,000 coils on 2 cores, faster with more cores.
