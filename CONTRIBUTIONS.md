# Research contributions and AI disclosure

**Panayiotis Savva (GitHub @psavva)** initiated and directed this investigation. His contributions include conceptualization, experimental design and the choice of conjectures to pursue. The following record attributes the ideas to him within this project. Establishing historical priority in the literature is a separate question.

## Research questions and designs proposed by Panayiotis Savva

1. Measure the distribution of eventual periods with 100,000 random inputs per width, then extend the study to 1,000, 10,000 and 100,000 digits to investigate the dominance of three-cycles.
2. Vary the base, isolate bases of the form 2^k + 1 and seek a formula linking base, digit length and period. Investigate Fourier analysis, Chebyshev polynomials and phase space.
3. Start with one copy of each decimal digit in both orders. Repeat each digit 2, 3, 10, 100, 1,000 and 1,000,000 times and consider cyclic shifts such as 5678901234.
4. Test all 90 ordered single-digit substitutions and extend the perturbations to two through five simultaneous changes and larger counts. Seek a fixed-point probability and a threshold for repetitions.
5. Seek an exact explanation for the observed substitution coefficient near 0.22493. Remove the balanced-start assumption, ask why the random decimal coefficient is close to one half and investigate a geometric interpretation.
6. Extend the coefficient question to every even base from 6 to 36 and ask whether decimal and hexadecimal share a deeper geometric duality.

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

The author should reconcile this log with any available session exports before journal submission. Add only settings supported by those records. Record later changes by date, model and affected file. Please keep private chat histories and account metadata out of the public repository.
