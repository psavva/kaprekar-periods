# Period probabilities for random Kaprekar inputs in even bases

**Research direction, hypotheses and experimental design by Panayiotis Savva (@psavva).** [Contribution record and AI disclosure](CONTRIBUTIONS.md)

**Research draft for discussion.** This project asks how often a long random digit string reaches a shorter cycle than usual after repeated sorting and subtraction. Leading zeros are retained throughout.

[Read the paper](paper/Kaprekar-paper.pdf) · [LaTeX source](paper/Kaprekar-paper.tex) · [All 32 coefficient estimates](experiments/Even-base-coefficients.csv)

## Proposed result

For fixed even base B ≥ 6, the typical period is the least positive k such that 2ᵏ is congruent to ±1 modulo B − 1. The draft derives an asymptotic probability for each divisor of that period using a Gaussian random walk. The leading probability of a shorter period is proportional to 1/n in exactly three bases, where n is the digit count.

| Base | Typical period | Leading shorter period | Estimated leading probability |
| --- | ---: | ---: | ---: |
| 8 | 3 | 1 | 0.419976/n |
| 10 | 3 | 1 | 0.499827/n |
| 16 | 4 | 2 | 0.500318/n |

These estimates apply as n grows for each fixed base. In hexadecimal the fixed-point probability itself is of order 1/n². No exact identity between the decimal and hexadecimal constants is claimed.

## Direct simulation

A separate test samples 4.27 × 10¹⁰ uniform random strings and iterates the Kaprekar map itself, without using the lemma or the Gaussian law. The predicted exponents and coefficients agree to within 0.4% in bases 6, 8, 10 and 16, and to within 2% in bases 12 and 14. The leading term applies only from about n = 2000 in decimal and n = 5000 in bases 14 and 16. Below those widths shorter periods are much more frequent: +42% in decimal at n = 1000. All of the excess comes from inputs where the lemma's dynamics break down. Section 6 of the paper gives the details.

## Dynamics on the breakdown event

Section 7 of the paper describes what happens on those inputs. After one step the histogram is symmetric, apart from z extra copies of the largest digit. The next step is then given exactly by the overlaps of the digit blocks with a copy shifted by z. When some pair count is at most z, this overlap clips it up toward z at its neighbours' expense. Counts clipped to the same value become equal, which is why fixed points are so much more common there. The probability of breakdown decays like exp(−n I_B), with I_B computed exactly by convex programming: 1/I_B ≈ 618 digits in decimal and 1758 in hexadecimal. The fitted decay rates agree to within 0.6% in bases 6, 8 and 10. In decimal, the extra fixed points decay about 60-fold for each further thousand digits, matching the computed route at rate 0.004114.

## Verify the results

Use Python 3.12 on Linux. From the repository root run

~~~sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
cd experiments
export OPENBLAS_NUM_THREADS=1
python validate.py > /tmp/kaprekar-verified.txt && diff validated.txt /tmp/kaprekar-verified.txt
python stress.py > /tmp/kaprekar-stress.txt && diff stress.txt /tmp/kaprekar-stress.txt
~~~

Both commands should produce empty diffs. The first checks 8,000 nearly balanced histograms by direct subtraction. The second reports the base, sample count, number outside the sufficient condition and failures outside it. Both use fixed seeds. Run without Python optimization so assertions stay active.

To check the direct-simulation kernels against subtraction of expanded strings, run the following from experiments. A C compiler is required.

~~~sh
cc -O2 -shared -fPIC -o libkstep.so kstep.c
python check_direct.py > /tmp/kaprekar-kernels.txt && diff check_direct.txt /tmp/kaprekar-kernels.txt
~~~

To recompute the direct simulation, run the following from experiments. `sweep.py` draws about 4 × 10¹⁰ samples with 16 worker processes and took roughly 45 minutes on an 18-core machine. It skips rows already in direct.csv, so delete that file first to start again. `table.py` and `fit.py` summarise the results. `mechanism.py BASE N SAMPLES` gives the decomposition behind mechanism.txt, which used `10 1000 128000000`, `10 2000 640000000`, `16 1000 128000000`, `16 3000 1280000000`, `14 2000 1280000000` and `14 5000 1280000000`. The seeds are fixed. Counts from direct.py reproduce exactly on the same platform with the pinned NumPy. Multinomial sampling uses floating-point functions, so counts on other platforms may differ by sampling noise.

~~~sh
python sweep.py
python table.py > direct-summary.csv
python fit.py
~~~

For the breakdown analysis, run the following from experiments. `ldp.py` computes I_B, `ldp_hit.py` searches for the cheapest route to a shorter period (the search is not convex, so its results are upper bounds), and `fluid.py` holds the overlap formula, which `check_direct.py` tests. The scans in mechanism-scan.txt and mechanism-scan2.txt come from `mechanism.py` at the widths listed there.

~~~sh
python ldp.py > ldp.txt
python ldp_hit.py 10 300
~~~

To recompute the coefficients, run the following from experiments in a working copy. These commands overwrite generated files, use up to seven worker processes and may require several GB of memory.

~~~sh
export OPENBLAS_NUM_THREADS=1
python run.py
python extra.py
python refine.py > refined.txt
python independent.py > independent.txt
python small.py > small.txt
python summary.py
~~~

The first two scripts generate scrambled Sobol replicates. The refinement targets hexadecimal period dividing two. The independent check samples the Gaussian walk directly. The small-base calculation uses ball arithmetic. The summary combines the replicate files, refined estimate and small-base outputs. Numerical standard errors describe variation between scrambles. Last digits may vary across environments.

To rebuild the manuscript, run the following from the root with a full TeX Live installation.

~~~sh
cd paper
latexmk -pdf Kaprekar-paper.tex
~~~

## Review priorities

Please open an issue for a counterexample, a relevant prior result or a numerical discrepancy. Include base, width and digit counts for examples. The key proof checks are the unit lattice at odd widths and the error estimate across the folds of the Gaussian integral. See Kay and Downes-Ward [on even bases](https://arxiv.org/abs/2408.12257) for the underlying cycle classification.

OpenAI ChatGPT contributed to proof development, computations, code and writing. Anthropic Claude Code (Claude Opus 5.5) contributed the direct simulation. The draft awaits independent mathematical review. No priority claim is made.
