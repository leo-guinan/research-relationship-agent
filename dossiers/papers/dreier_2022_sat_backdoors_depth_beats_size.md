# Paper Dossier: SAT Backdoors: Depth Beats Size

- **Paper ID:** `dreier2022depth`
- **arXiv ID:** `2202.08326` | <https://arxiv.org/abs/2202.08326>
- **Initial arXiv Submission Date:** `2022-02-16`
- **Primary arXiv Category:** `cs.DS` (Data Structures and Algorithms)
- **Journal Publication:** *Journal of Computer and System Sciences* (JCSS), Vol. 142, Article 103520 (2024)
- **Authors:** Jan Dreier, Sebastian Ordyniak, Stefan Szeider
- **Prior Lineage:** Builds directly on Nikolas Mählmann, Sebastian Siebertz, and Alexandre Vigny, *Recursive Backdoors for SAT* (MFCS 2021, `arXiv:2102.04707`) and Williams, Gomes, and Selman (2003) / Gaspers and Szeider (2012).
- **Analysis Scope & Limits:** Analyzed from the official arXiv abstract, JCSS publication record, and technical literature summaries. Full PDF proof details of the separator-obstruction constants and exact $f(k)$ dependence were not downloaded directly in this session and are flagged as remaining uncertainties.

## Core Contributions

1. **Backdoor Depth vs. Backdoor Size:** Replaces flat strong backdoor cardinality $|B|$ with *backdoor depth* (recursive component-tree depth): when a partial assignment decomposes the remaining CNF into disconnected connected components, distinct backdoor variables can be branched on *in parallel* across independent components.
2. **Strict Parameter Hierarchy:** Bounded backdoor size implies bounded backdoor depth ($\mathrm{depth}_{\mathcal{C}}(F) \le \mathrm{size}_{\mathcal{C}}(F)$), but **not** vice versa—families of CNF formulas exist with constant backdoor depth ($O(1)$) and arbitrarily large (e.g., $\Omega(n)$) backdoor size.
3. **FPT Approximation & Linear-Time SAT Solving:** Introduces generalized obstruction structures (extending obstruction trees with *separator obstructions*) and a game-theoretic framework to obtain FPT approximation algorithms for computing backdoor depth into **Horn** and **Krom (2-SAT)** base classes, yielding linear-time SAT decision algorithms for fixed backdoor depth $k$.
4. **Follow-up Generalization:** Extended to Constraint Satisfaction Problems in *CSP Beyond Tractable Constraint Languages* (CP 2022 / Constraints 2023, same authors).
