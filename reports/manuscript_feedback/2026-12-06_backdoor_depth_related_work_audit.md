# Manuscript Feedback & Suggested Related-Work Corrections

- **Date:** 2026-12-06
- **Trigger:** Analysis of *SAT Backdoors: Depth Beats Size* (Dreier, Ordyniak & Szeider, `arXiv:2202.08326`, JCSS 2024) and *Recursive Backdoors for SAT* (Mählmann, Siebertz & Vigny, MFCS 2021, `arXiv:2102.04707`).
- **Status:** `APPLIED_WITH_HUMAN_APPROVAL` (2026-12-06) — Approved by Leo Guinan; applied to `dynamics-of-tractability/paper/` (`references.bib`, `01_intro_related.tex`, `02_framework_clocks.tex`, `04_ct001a_economics.tex`), PDF and arXiv tarball rebuilt and integrity tests passed (`2/2`). Frozen evidence manifests remain untouched.

## Suggested Corrections

### 1. Related Work (`sections/01_intro_related.tex`, `sec:related`, line 25)
- **Current state:** Cites `williams2003backdoors` (2003) and `gaspers2012backdoors` (2012) for strong and weak backdoor *size*, without noting the subsequent generalization to *backdoor depth*.
- **Proposed addition:** Add one sentence citing Mählmann, Siebertz & Vigny (2021) and Dreier, Ordyniak & Szeider (2022/2024, `arXiv:2202.08326`, JCSS 2024) noting that *backdoor depth* strictly generalizes backdoor size via component decomposition (allowing $O(1)$ depth even when backdoor size is $\Omega(n)$), and state explicitly that our empirical positive controls operationalize flat strong-backdoor size $|B|$ as a baseline while leaving acquisition-inclusive benchmarking of backdoor-depth approximation to future work.

### 2. Proposition 4 Caveat (`sections/02_framework_clocks.tex`, `prop:4`, line 66)
- **Current state:** *"This lower bound applies solely to strong Horn-backdoors and establishes no lower bound for 2-SAT backdoors, treewidth, or unrestricted SAT."*
- **Proposed tightening:** Append *"or Horn backdoor depth (since $r$ disconnected positive pairs have backdoor depth 1)"*.

### 3. `CT-001A` `HCT-A5` Qualification (`sections/04_ct001a_economics.tex`, line 8)
- **Current state:** *"In contrast, superlogarithmic ($r = 17 \to 22$) and linear ($r = 12 \to 51$) disjoint-pair regimes exceed the fixed resource target $\lambda_{\mathrm{target}} = 1.0$ with no alternative certified strategy."*
- **Proposed tightening:** Qualify as *"with no alternative certified strategy within our tested strategy set $\mathcal{U}_{\mathrm{impl}}$ (strong Horn/2-SAT backdoor size and primal treewidth)"*, acknowledging that component-decomposing backdoor depth may still certify tractability if the injected pairs decouple.

### 4. Bibliography Additions (`paper/references.bib`)
- Add `mahlmann2021recursive` (Mählmann, Siebertz & Vigny, MFCS 2021, `arXiv:2102.04707`).
- Add `dreier2024depth` (Dreier, Ordyniak & Szeider, JCSS 142:103520, 2024; `arXiv:2202.08326`).
