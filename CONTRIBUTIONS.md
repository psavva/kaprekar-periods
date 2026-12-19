# Research contributions and AI disclosure

**Panayiotis Savva (GitHub @psavva)** initiated and directed this investigation. His contributions include conceptualization, experimental design and the choice of conjectures to pursue. The following record attributes the ideas to him within this project. Establishing historical priority in the literature is a separate question.

## Research questions and designs proposed by Panayiotis Savva

1. Measure the distribution of eventual periods with 100,000 random inputs per width, then extend the study to 1,000, 10,000 and 100,000 digits to investigate the dominance of three-cycles.
2. Vary the base, isolate bases of the form 2^k + 1 and seek a formula linking base, digit length and period. Investigate Fourier analysis, Chebyshev polynomials and phase space.
3. Start with one copy of each decimal digit in both orders. Repeat each digit 2, 3, 10, 100, 1,000 and 1,000,000 times and consider cyclic shifts such as 5678901234.
4. Test all 90 ordered single-digit substitutions and extend the perturbations to two through five simultaneous changes and larger counts. Seek a fixed-point probability and a threshold for repetitions.
5. Seek an exact explanation for the observed substitution coefficient near 0.22493. Remove the balanced-start assumption, ask why the random decimal coefficient is close to one half and investigate a geometric interpretation.
6. Extend the coefficient question to every even base from 6 to 36 and ask whether decimal and hexadecimal share a deeper geometric duality.
7. Continue the investigation after the first draft (19 December 2026). The direct-simulation test that followed was proposed by the AI assistant; see the log below.
8. Investigate the dynamics on the breakdown event identified by that simulation (19 December 2026).

These describe the development of the questions. This repository focuses on the even-base random-input problem. It does not contain every earlier experiment. The geometric duality remains a question.

## AI use log

| Field | Record |
| --- | --- |
| Provider and interface | OpenAI, ChatGPT. Manuscript and repository assembly in Codex Work Mode. |
| Model for this assembly session | Codex based on GPT-6. Exact snapshot and deployment identifier unavailable. |
| Dates | 19 December 2026 for the manuscript, repository assembly and reruns, using Cyprus local time. The even-base and duality notes are dated 19 December 2026. Individual timestamps for the earlier exploratory turns are unverified. |
| Earlier model attribution | ChatGPT. Exact model versions and model changes across earlier turns are unverified. |
| Thinking or reasoning effort | No verified per-turn setting is available for this draft or the exploratory sessions. No level has been inferred from duration or output. |
| Other configuration | Sampling temperature, top-p, internal model routing and model random seeds unavailable. Computational seeds are separate and recorded in the Python scripts. |
| Tools | Web retrieval for literature and publication policies, Python for numerical analysis, shell tools and LaTeX for assembly. No additional agents were delegated work during manuscript assembly. |
| Mathematical and computational assistance | ChatGPT developed proposed derivations, including the histogram reduction, lattice argument, Gaussian coefficient and rank classification. It generated code, performed calculations, interpreted numerical results, drafted text and prepared repository files. |
| Review | The manuscript awaits independent human verification. AI is not an author. No human sign-off or journal endorsement is implied. |

### Later changes

| Date | Provider, interface and model | Contribution | Affected files |
| --- | --- | --- | --- |
| 19 December 2026 (Cyprus local date) | Anthropic, Claude Code CLI, Claude Opus 5.5 (model identifier claude-opus-5-5). Reasoning effort and sampling settings not recorded. | Savva asked for the research to continue and for TeX to be installed. Claude proposed the direct-simulation test of the whole theorem, wrote the exact histogram step (Python and C), the simulation, kernel check and analysis code, and ran about 4.3 × 10¹⁰ samples. It found and diagnosed the moderate-width excess, drafted Section 6, the new abstract sentence and the AI-use paragraph, and updated the README, CI and this log. No subagents were used. The manuscript still awaits independent human review. | experiments/kstep.py, kstep.c, ckstep.py, direct.py, sweep.py, show.py, fit.py, table.py, mechanism.py, check_direct.py and their outputs direct.csv, direct-summary.csv, mechanism.txt, check_direct.txt; paper/Kaprekar-paper.tex and .pdf; README.md; CONTRIBUTIONS.md; .github/workflows/checks.yml; .gitignore |
| 19 December 2026 (Cyprus local date) | Anthropic, Claude Code CLI, Claude Opus 5.5 (model identifier claude-opus-5-5). Reasoning effort and sampling settings not recorded. | Savva asked Claude to continue with the dynamics on the breakdown event. Claude derived the overlap formula for symmetric histograms and checked it against the exact step. It identified the clipping mechanism, computed the large-deviation rate of breakdown by convex programming and searched for the cheapest route to a shorter period. It ran the supporting scans, drafted Section 7 and the abstract and AI-use additions, and extended the kernel check. No subagents were used. | experiments/fluid.py, ldp.py, ldp_hit.py, check_direct.py and outputs ldp.txt, ldp_hit.txt, mechanism-scan.txt, mechanism-scan2.txt, check_direct.txt; paper/Kaprekar-paper.tex and .pdf; README.md; CONTRIBUTIONS.md |

The author should reconcile this log with any available session exports before journal submission. Add only settings supported by those records. Record later changes by date, model and affected file. Please keep private chat histories and account metadata out of the public repository.
