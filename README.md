# Big coils of the Riemann zeta function

A small numerical study of a pattern in the Riemann zeta function: how often one of its "coils" is bigger than both of its neighbours.

This page explains the project in plain language. The technical write-up is [`docs/note.md`](docs/note.md), and a shorter version of it, meant for submission, is [`docs/paper.pdf`](docs/paper.pdf) (also as [`docs/paper.md`](docs/paper.md) and LaTeX, [`docs/paper.tex`](docs/paper.tex)).

**Status (December 2026):** the paper has not been published or peer-reviewed yet.

## The 30-second version

- The Riemann zeta function is one of the most studied objects in mathematics. Followed along a certain line, it draws a curve that keeps returning to the same point. Each trip out and back is a loop, which we call a **coil**.
- Coils come in different sizes. Call a coil **big** if it is larger than the coil before it and the coil after it.
- **Question:** on average, how many other coils sit between one big coil and the next?
- If coil sizes were purely random, the answer would be exactly **2**.
- For zeta it is about **2.13 to 2.17**, measured on 10.2 million coils.
- For random matrices, the standard mathematical stand-in for zeta, it is **2.19**.
- Zeta is slowly moving towards the random-matrix value as you go further along the line. How fast it gets there, and why it starts lower, is what this project measures.
- We also put the "how fast" to a test, three times: we wrote down predictions for the trillionth zero, then the ten-trillionth, then the hundred-trillionth, and only then measured there. The first two tests favoured a slow rule. The third favoured a faster one. So the speed is still an open question.

## How this came about

This started as a self-study project, the "zeta corkscrew" (a separate project, not published here). It draws the zeta function as a 3D corkscrew so you can look at it instead of only reading formulas.

Looking at the corkscrew, some coils clearly stand out from their neighbours. The corkscrew page counts how many smaller coils sit between the standout ones. For random sizes that count should average 2. It came out near 2.13, and it stayed there over a million coils.

A number that should be 2 and isn't is worth a closer look. This repository is that closer look: more data, a comparison with the accepted model, and an honest search for whether anyone had measured this before.

## Background, without the formulas

**The zeta function and its zeros.** The Riemann zeta function is tied to the prime numbers. The places where it equals zero, its "zeros", encode how the primes are spread out. The zeros studied here all lie on one line, called the critical line. The famous Riemann hypothesis says that all the interesting zeros lie on that line. This project does not address that question.

**Coils.** Walk along the critical line and watch the value of zeta. It traces a curve that passes through zero again and again. Between one zero and the next it makes one loop. That loop is a coil, and its size is how long the loop is.

**Why "2" is the number to beat.** Take any three coils in a row. If sizes were random, each of the three would be equally likely to be the largest. So one coil in three would be big, which leaves two others between big ones on average.

**What a different answer means.** The count only moves away from 2 if neighbouring coils are related.
- **Above 2:** neighbours tend to be alike, so sizes rise and fall smoothly and standout coils are rarer.
- **Below 2:** neighbours tend to alternate (large, small, large), so standouts are more common.

So this one number measures how much a coil "knows" about the coils next to it.

**Why random matrices.** For about fifty years, mathematicians and physicists have observed that zeta's zeros behave, statistically, like a certain kind of random matrix. That model has held up through decades of numerical tests, so it is the natural yardstick. We ran the same count on the model. The model is expected to match zeta only far along the line, so a difference at reachable heights is not an error in either one. It is a measurement of how zeta approaches the model.

## What we found

1. **Zeta's count is above 2 and below the model.** It rises from 2.13 near the start to 2.172 at the hundred-trillionth zero. The model gives 2.19.
2. **The gap closes slowly, and we tested how slowly.**
   - From the first eight batches of data (up to the ten-billionth zero), three different rules for the closing fitted equally well.
   - **First test.** We wrote down what each rule predicts at the trillionth zero. Then we measured 2 million coils there. One rule held: the gap closes roughly in proportion to 1 divided by the logarithm of the height. That is very slow. The other two missed by 3 to 4 times their margin of error, one on each side.
   - **Second test.** We repeated it one step further out, at the ten-trillionth zero. This time the amount of data (2 million coils) was fixed before measuring, and it was not changed. The slow rule held again, within 1.6 times its margin of error. The faster rule missed again, by 2.8 times.
   - **Third test.** We repeated it once more, at the hundred-trillionth zero, with the same fixed amount of data. This time it went the other way. The slow rule missed, by 2.5 times its margin of error. The faster rule held, within 1.3 times.
   - **What that adds up to.** All three times the measurement landed between the two rules: closer to the slow one twice, closer to the faster one the third time. So the gap closes faster than the slow rule says and more slowly than the faster rule says. Neither rule is established, and an earlier version of this page, written after two tests, leaned too far towards the slow one.
   - **What is settled.** The gap is real and it keeps shrinking. At the hundred-trillionth zero it is still 13 times its margin of error away from nothing. The third rule, in which the gap stops shrinking at some level, is ruled out.
3. **We know where the difference sits.** It comes down to how similar a coil is to its neighbour and to its next neighbour. Two numbers describe that, and they account for the whole difference between zeta and the model.
4. **It is not only about coil sizes.** The distances between zeros, with no size information at all, show the same kind of gap from the model. That gap closes faster: for the distances, the faster rule predicted the first two new measurements, and at the third the gap had closed even more than that rule said. For the distances the model's number can also be worked out exactly from known formulas. It comes to 1.8470, and our simulation had given 1.8473, give or take 0.0005. So the simulation checks out.
5. **We can explain part of it.** Each zero sits a little off from perfectly even spacing. Those nudges are made of waves, one wave for each prime number. The slowest wave belongs to the smallest prime, 2, so zeta has no waves slower than that one. The random model has waves of every length. Take the extra slow waves out of the model, and about half of the gap near the start disappears, and between a fifth and a quarter of it from the ten-billionth zero on. Nothing in that calculation is adjusted to fit zeta. The section *What "prime waves" means* below explains the waves.
6. **The rest is unexplained, and it shrinks too.** Up to the ten-billionth zero, what was left looked steady at about 0.03, and an earlier version of this page said it was not shrinking. The three measurements further out corrected that: it is about 0.025 at the trillionth zero, about 0.02 at the ten-trillionth and about 0.015 at the hundred-trillionth. Two attempts to build zeta's number from random matrices plus primes did not work.
7. **Measuring that far out needed a second tool.** At the trillionth zero the original scanner starts to miscount, at rare spots where two zeros sit almost on top of each other. A second scanner, which keeps more digits where it matters, did that measurement and the two further out. The two scanners agree on every coil at the ten-billionth zero, where both work.
8. **It seems to be new.** We found no earlier study of this count. We also asked on MathOverflow, a question site for mathematicians, and after ten days no earlier study had been named. Related work exists on the sizes of the coils and on patterns in the distances between zeros. The fact that zeta has no waves slower than the prime 2's was already known; what it does to this count was not.

![Zeta's count against height, with the random-matrix value](results/fig2_height.png)

*Each blue dot is one batch of coils; further right is further along the line. The orange line is the random-matrix value. The grey curves are the three candidate rules, drawn from the first eight batches only. The three diamonds on the right are the batches at the trillionth, the ten-trillionth and the hundred-trillionth zero, measured afterwards. The first two land closest to the solid curve. The third lands between the solid and the dashed curve, nearer the dashed one.*

![The random model with and without its slow waves, against zeta](results/fig5_slow_waves.png)

*The solid orange line is the random model. The open orange circles are the same model with the slow waves removed, the ones zeta cannot have. Zeta (blue) runs below them. The distance is steady over the first eight batches and smaller in each of the last three.*

## What "prime waves" means

"Prime waves" is our shorthand for regular back-and-forth patterns in where the zeros sit, with one pattern for each prime number.

**The idea:**
- **Start with even spacing.** If the zeros were spread perfectly evenly, each would sit exactly one step after the last.
- **They are not quite.** Each zero is nudged a little ahead of or behind its "even" position.
- **The nudges are not random.** They are a sum of smooth, regular ripples. Each ripple pushes the zeros ahead for a while, then behind for a while, then ahead again.
- **Each ripple belongs to one prime.** This comes from an exact formula that links the zeros to the primes, going back to Riemann. The prime decides how fast its ripple repeats and how strong it is.

**A way to picture it.** Think of a musical chord. The sound is a sum of pure notes, and here each prime is one note.
- **A smaller prime gives a lower, louder note.** The prime 2 is the lowest and the strongest.
- **There is no note below it.** Nothing in zeta ripples more slowly than the wave of the prime 2.

At the hundred-trillionth zero, roughly:

| Prime | One full ripple takes about | Strength (relative) |
|---|---|---|
| 2 | 42 zeros | 0.71 |
| 3 | 26 zeros | 0.58 |
| 5 | 18 zeros | 0.45 |
| 7 | 15 zeros | 0.38 |

(The length of a ripple is the height N₀ divided by the logarithm of the prime, and its strength goes like 1 divided by the square root of the prime.)

**Why it matters for the count:**
- **The random model has ripples of every length,** including ones far slower than the wave of the prime 2. In the music picture, it has a deep rumble that zeta does not have.
- **A slow ripple tilts neighbouring coils.** It makes one neighbour a bit bigger and the other a bit smaller. That makes standout coils rarer, which pushes the count up.
- **Zeta has none of those extra-slow tilts, so its count is lower.** Removing them from the model explains about half of the difference near the start, and between a fifth and a quarter of it far out.

**How sure we are:**
- **We checked it on the data.** The slow part of the measured nudges matches what the prime formula predicts very closely: about 0.98 to 0.99 on a scale where 1 is a perfect match, in all but one batch.
- **The idea itself is not ours.** That zeta has no ripple slower than the prime 2's was already known to physicists (Berry and Keating). What is new is measuring what it does to this count.

## What this says about the zeros

In one sentence: the zeros are slightly more orderly than the random model that mathematicians use for them, the extra order comes from the prime numbers, and it fades very slowly as you go further out.

**What it says:**
- **The zeros are not independent of each other.** If they were, the count would be exactly 2. It is not, so each stretch of zeros "knows" about the stretch next to it.
- **They follow the random model only approximately at any height we can reach.** The accepted picture is that the zeros behave like the random model far enough out. Our count measures how far short of that they still are, and how slowly they get there. At the hundred-trillionth zero the gap has shrunk to about a third of its starting size, and it is still clearly there.
- **Over long stretches they are steadier than the model.** The model has slow drifts, where coils gradually get bigger and then smaller over many zeros. Zeta has no drift slower than the one set by the prime 2.
- **The primes leave a visible fingerprint.** The difference from the model is not noise. Part of it sits exactly where the prime formula says it should, and we can calculate that part without adjusting anything to fit.

**What it does not say:**
- **Nothing about the Riemann hypothesis.** That asks whether all the zeros lie on one line. We only look at zeros on that line and at how they are arranged along it.
- **It does not break the random model.** The model is expected to match only in the far distance, and our measurements are consistent with zeta getting there eventually.
- **It gives no new way to find primes.**

**Why anyone would care:**
- **It is a new measuring stick.** Most tests compare zeta and the model on the spacing between zeros. This one compares them on a different feature, which coils stand out, and the two do not behave the same way: the spacing closes in on the model faster than the coil sizes do.
- **It leaves a clean open question.** Part of the gap is explained by the primes and part is not. A theorist who can calculate the unexplained part would be testing how well we understand the link between primes and zeros. We wrote down predictions for the next step out, so that can be checked too.

## What this is good for

There is no everyday practical use here, such as security or finding primes. The work is useful in four narrower ways.

**For mathematicians and physicists:**
- **A new test of the standard model for zeta's zeros.** Most checks compare the spacing between zeros. This one compares which loops stand out, and it behaves differently from spacing. Anyone proposing a better model now has one more number it must reproduce.
- **A target for theory.** Part of the gap is explained by the primes and part is not. Calculating the unexplained part is a concrete problem with an answer that can be checked.
- **The same count on other objects.** The "standout between its neighbours" count works on any sequence. It could be run on relatives of zeta (other L-functions), or on energy levels in physics that follow the same random-matrix rules.

**As tools:**
- **A scanner that works very far out.** The usual double-precision approach starts to miscount zeros around the trillionth zero. The second scanner here (`analysis/precise_scan.py`) keeps working there and checks itself. Anyone who needs loops or zeros at great heights could reuse it.
- **A warning others can use.** The note records exactly where and why the simpler scanner fails. That saves the next person from trusting bad data.

**As a way of working:**
- **Predictions written down before measuring.** Three times the expected result was recorded first, and only then measured. The third time the result went against what the first two had suggested, and it is reported the same way. That is a template for any computing experiment where it is tempting to fit the story to the result.
- **Every number traceable.** One command (`python analysis/check_note.py`) confirms that each number in the paper comes from a results file. The same habit serves any report where a figure has to be defensible.
- **A worked example of research done with an AI assistant.** It says who did what, and its checks do not depend on trusting the assistant.

**For teaching and for the author:**
- **A teaching aid.** The corkscrew picture and the "row of hills" explanation make a hard subject approachable, for a talk, a blog post or a classroom.
- **A complete small project.** A question that started as a picture on a screen, taken all the way to a 13-page paper with code that reproduces it.

## How to explain it to someone

**The 30-second version:**

> "There's a famous function in math that is tied to the prime numbers. If you follow it, it draws an endless chain of loops, like a row of hills. Call a hill a 'peak' if it's taller than the hill on each side. I asked: how many ordinary hills sit between one peak and the next?
>
> If hill sizes were pure chance, the answer would be exactly 2. For this function it's about 2.15. The best model mathematicians have for it says 2.19. And the further out you go, the closer the real thing creeps to the model.
>
> As far as we can tell, nobody had measured this before."

**If they ask "so what did you find?":**

- **It is not pure chance.** The number is above 2, which means each loop "knows" something about its neighbours.
- **It is not quite the model either.** The real thing runs a little below the model and catches up very slowly.
- **We made bets in advance.** Three times we wrote down what we expected to see much further out, and then measured there: at the trillionth loop, the ten-trillionth and the hundred-trillionth. One guess won the first two times and the other guess won the third. So how fast it catches up is still open.
- **We know part of the reason.** Each prime number adds a ripple to the pattern. The smallest prime, 2, makes the longest ripple, so nothing longer exists. The model has ripples of every length. Take the extra-long ones out of the model and part of the difference disappears.
- **The rest is still a mystery.**

Honest answers to the usual follow-ups:

- **Why 2?** Take any three hills in a row. If sizes are random, each is equally likely to be the tallest. So one in three is a peak, which leaves two between peaks.
- **Does this prove the Riemann hypothesis?** No. It has nothing to say about it.
- **Is it a big discovery?** No. It is a small, new measurement. It gives one more way to compare zeta with its random model, and it shows a difference that fades slowly as you go higher.
- **Is the difference a mistake?** We checked the zero positions against an independent program, and the random-matrix value three different ways. From the trillionth zero on we used a second scanner, checked against the first where both work and against an independent high-precision calculation. The details are in the note.
- **What is still open?** What the unexplained part of the difference is, and the exact rule by which the gap closes. Theory expects zeta to reach the model eventually, and the three measurements far out fit that. The predictions for the next step, the quadrillionth zero, are already written into the note. No measurement there is planned.

## Words used here

| Word | Meaning |
|---|---|
| Zero | A point on the line where zeta equals zero. |
| Critical line | The line along which all the zeros studied here lie. |
| Coil | The loop zeta draws between one zero and the next. |
| Big coil | A coil larger than both of its neighbours. |
| B | The average number of other coils between two big ones. This is "the count". |
| Random matrix (CUE) | The standard random model whose statistics match zeta's zeros far along the line. |
| Height | How far along the line you are. Results depend on its logarithm, written N₀ in the note. |
| Shortfall | The random-matrix value minus zeta's value of B. |
| Wave | A regular back-and-forth pattern in how far the zeros sit from even spacing. Each prime number contributes one. |

## What is in this repository

- **The write-up:** [`docs/note.md`](docs/note.md) (draft 5), with tables, figures and references. It is the full record.
- **The short version:** [`docs/paper.pdf`](docs/paper.pdf), 13 pages, for submission. Its sources are `docs/paper.md` and `docs/paper.tex`.
- **Literature notes:** `docs/literature.md`: what was searched, how each reference was checked, and what came back from the question asked on [MathOverflow](https://mathoverflow.net/q/518185).
- **The working record:** `results/summary.md`, and every result file the write-up quotes, in `results/`.
- **The two scanners:**
  - `ZetaCoils/` (C#, .NET 8) finds the zeros and measures the coils for the first eight windows. Its README lists its options and its CSV columns.
  - `analysis/precise_scan.py` does the same at the trillionth, the ten-trillionth and the hundred-trillionth zero, where double precision is no longer enough.
- **Analysis code:** `analysis/` (Python) and `scripts/` (PowerShell, written for Windows).

## Reproducing the results

You need Python 3.10 or later with the packages in `requirements.txt` (`pip install -r requirements.txt`). Rescanning also needs the .NET 8 SDK, and building the PDF needs LaTeX (`scripts\build_paper.ps1` expects MiKTeX).

**Checking the write-up against the result files** (seconds):

```
python analysis/check_note.py                  (every number in docs/note.md)
python analysis/check_note.py docs/paper.md    (every number in the paper)
python analysis/check_paper_tex.py             (the LaTeX against the Markdown)
```

**Redrawing the fits, tables and figures from `results/`** (under a minute):

```
powershell -ExecutionPolicy Bypass -File scripts\analyze.ps1 -SkipStats
```

**Rescanning** (hours). The raw coil files, about 1.7 GB, are not included.
- **The scan scripts write them into `data\`.** `scripts\run_phase2.ps1` builds ZetaCoils and scans six of the first eight windows. `scripts\precise_1e12.ps1`, `scripts\precise_1e13.ps1` and `scripts\precise_1e14.ps1` scan the three highest.
- **The rest came from earlier runs of ZetaCoils:** coils 1 to 1,000,000 in two halves, 200,000 coils from zero #10⁷ and 100,000 from zero #10⁸. The scripts look for them as zip files in `..\ZetaFunction\data`, a path set at the top of `scripts\analyze.ps1` and `analysis\zeros_only.py`.
- **Section 15 of the note** lists the command behind every result.

## Who did what

Carlos Rafael Gomez Viramontes conceived the project and directed it. The analysis code, simulations, literature search and drafting were done by Claude (Anthropic). The note's *Contributions* section has the details.
