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

OpenAI ChatGPT contributed to proof development, computations, code and writing. The draft awaits independent mathematical review. No priority claim is made.
