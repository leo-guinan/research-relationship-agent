# Researcher Dossier: Sebastian Ordyniak

- **Last Updated:** 2026-12-06T18:55:00+00:00
- **Verified Current Affiliation:** Associate Professor / Dr., School of Computer Science, University of Leeds, UK
- **Public Scholarly Profile:** <https://eps.leeds.ac.uk/computing/staff/8786/dr-sebastian-ordyniak> | DBLP: <https://dblp.org/pid/88/3220.html> | ORCID: `0000-0003-1935-651X`
- **Public Professional Contact:** `S.Ordyniak@leeds.ac.uk`
- **Endorsement Eligibility Status (`cs.CC`):** `POTENTIALLY_ELIGIBLE` (≥3 qualifying `cs.*` arXiv papers in `2021-12-06`..`2026-09-06`; official authenticated `arxiv.org/auth/show-endorsers/2202.08326` check pending Leo's arXiv login)
- **Existing Relationship Status:** `NO_EXISTING_RELATIONSHIP`
- **Full-Text Analysis Scope:** Based on arXiv abstract, JCSS 2024 publication metadata, DBLP records, and secondary technical summaries of `arXiv:2202.08326`; full PDF proof internals were not directly downloaded in this session and are noted as limits of analysis.

## Identity Disambiguation Evidence

- University of Leeds School of Computer Science staff profile (`S.Ordyniak@leeds.ac.uk`), ORCID `0000-0003-1935-651X`, DBLP PID `88/3220`.
- Co-author of `arXiv:2202.08326` (*SAT Backdoors: Depth Beats Size*) with Jan Dreier and Stefan Szeider, and multiple 2022–2025 parameterized complexity arXiv preprints in `cs.DS` and `cs.AI`.

## Relevant Publications

- **SAT Backdoors: Depth Beats Size** (2022-02-16; JCSS 142, 103520, 2024) — `arXiv:2202.08326` [cs.DS] | <https://arxiv.org/abs/2202.08326>
- **CSP Beyond Tractable Constraint Languages** (CP 2022 / Constraints 2023, with Dreier & Szeider)
- **Parameterized Approximability for Modular Linear Equations** (2025-09, ESA 2025) — `arXiv:2509.04976` [cs.DS]
- **Explaining Decisions in ML Models: a Parameterized Complexity Analysis (Part I)** (2025-11, with Paesani, Rychlicki, Szeider) — `arXiv:2511.03545` [cs.AI]
- **Algorithms and Complexity of Difference Logic** (2024-02) — `arXiv:2402.03273` [cs.DS]
- **Parameterized Complexity Classification for Interval Constraints** (2023-05) — `arXiv:2305.13889` [cs.DS]
- **An Algorithmic Framework for Locally Constrained Homomorphisms** (2022-01) — `arXiv:2201.11731` [cs.DS]

## Exact Research Contributions Relevant to Our Manuscript

- Co-developed the FPT approximation framework for computing Horn and Krom backdoor depth (`arXiv:2202.08326`) and its generalization to Constraint Satisfaction Problems (*CSP Beyond Tractable Constraint Languages*).
- Extensive track record in parameterized complexity of SAT, CSP, and structural decompositions (backdoors, treewidth, difference logic, ML explainability).

## Unresolved Questions Identified in Their Work

- How backdoor-depth and CSP structural parameters behave under evolving/incremental query sequences when acquisition cost is charged end-to-end.
- Whether parameterized structural certificates can be maintained incrementally under small formula perturbations without recomputing separator obstructions from scratch.

## Potential Implications for *The Dynamics of Tractability*

- Directly informs how our formal framework (Definitions 3–7, Propositions 1, 2, 4) should distinguish flat backdoor-size bounds from hierarchical backdoor-depth bounds, and how `CT-001A`'s Scheduling CSP / Graph 3-Coloring external encodings (0% strong Horn/2-SAT backdoor certification) might behave under CSP backdoor-depth parameters.

## Potential Criticisms of Our Framework

- Our external combinatorial encodings (`CT-001A`, Section 7.4) include Scheduling CSP and Graph 3-Coloring tested only against Horn/2-SAT strong backdoor size—missing both backdoor depth and CSP-native tractable constraint languages.
- Our `CT-001A` `HCT-A5` claim of "no alternative certified strategy" holds only for our implemented two-mechanism strategy set, not for the broader parameterized SAT literature.

## Candidate Outreach Rationale

**Strong secondary candidate (pending official arXiv eligibility verification).** Ordyniak is a highly active parameterized-complexity researcher spanning SAT backdoor depth, CSP backdoors, and structural algorithms, with 6+ `cs.DS`/`cs.AI` arXiv preprints in the rolling window. If Stefan Szeider is unavailable or ineligible for `cs.CC`, Ordyniak is an exceptionally strong alternative once `VERIFIED_ELIGIBLE` is confirmed via Leo's arXiv account.
