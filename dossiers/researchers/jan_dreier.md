# Researcher Dossier: Jan Dreier

- **Last Updated:** 2026-12-06T19:03:00+00:00
- **Verified Current Affiliation:** Postdoctoral Researcher, Algorithms and Complexity Group, Institute of Logic and Computation, TU Wien (formerly PhD at RWTH Aachen University)
- **Public Scholarly Profile:** <https://ac.tuwien.ac.at/team/jan-niclas-dreier/> | ORCID: `0000-0002-2662-5303`
- **Public Professional Contact:** `jan.dreier@tuwien.ac.at` / `dreier@ac.tuwien.ac.at`
- **Endorsement Eligibility Status (`cs.CC`):** `VERIFIED_ELIGIBLE` (Confirmed directly via `https://arxiv.org/auth/show-endorsers/2202.08326` on `2026-12-06T19:02:58+00:00`: registered author of `2202.08326`; authorized to endorse for `cs.SI, cs.DM, cs.LO, math.CO, cs.DS, math.LO, cs.CR, cs.CC`)
- **Existing Relationship Status:** `NO_EXISTING_RELATIONSHIP`
- **Full-Text Analysis Scope:** Based on arXiv abstract, JCSS 2024 publication metadata, DBLP/STOC/FOCS records, and secondary technical summaries of `arXiv:2202.08326`; full PDF proof internals were not directly downloaded in this session.

## Identity Disambiguation Evidence

- TU Wien Algorithms and Complexity Group team page lists Jan Niclas Dreier (`jan.dreier@tuwien.ac.at`), ORCID `0000-0002-2662-5303`.
- First author (alphabetical) of `arXiv:2202.08326` (*SAT Backdoors: Depth Beats Size*, JCSS 2024) and co-author of major 2023–2025 STOC/FOCS papers on structural graph theory and first-order model checking.

## Relevant Publications

- **SAT Backdoors: Depth Beats Size** (2022-02-16; JCSS 142, 103520, 2024) — `arXiv:2202.08326` [cs.DS] | <https://arxiv.org/abs/2202.08326>
- **CSP Beyond Tractable Constraint Languages** (CP 2022 / Constraints 2023, with Ordyniak & Szeider)
- **Merge-Width and First-Order Model Checking** (STOC 2025, with Szymon Toruńczyk)
- **First-Order Model Checking on Monadically Stable Graph Classes** (FOCS 2024, with Eleftheriadis, Mählmann, McCarty, Pilipczuk, Toruńczyk)
- **First-order model checking on structurally sparse graph classes** (STOC 2023, with Mählmann & Siebertz)
- **Treelike decompositions for transductions of sparse graphs** (2022-01) — `arXiv:2201.11082`

## Exact Research Contributions Relevant to Our Manuscript

- Co-authored `arXiv:2202.08326` establishing FPT approximation of Horn and Krom backdoor depth via generalized obstruction trees (incorporating separator obstructions) and a game-theoretic framework.
- Deeply connected to the Mählmann–Siebertz–Vigny (2021) lineage that introduced recursive backdoor depth, and active in structural decomposition parameters (merge-width, treelike decompositions).

## Unresolved Questions Identified in Their Work

- How structural decomposition parameters (backdoor depth, treelike decompositions, merge-width) translate into certifiable, low-overhead algorithms when discovery/decomposition cost is accounted for alongside solving cost.

## Potential Implications for *The Dynamics of Tractability*

- Clarifies the boundary between flat backdoor size (`|B|`) and tree-like/component-decomposing depth parameters in our formal framework (Propositions 1, 2, 4).
- Connects our structural-decomposition controls (currently only primal treewidth DP) to modern structural width/depth hierarchies.

## Potential Criticisms of Our Framework

- May view our empirical focus on flat strong Horn/2-SAT backdoors and primal treewidth as studying older, weaker parameters compared to modern depth/decomposition parameters.
- Recent research trajectory (2023–2025) has shifted heavily toward structural graph theory and first-order model checking on monadically stable/dependent graph classes rather than applied SAT solving or computational resource economics.

## Candidate Outreach Rationale

**Qualified third candidate (pending official arXiv eligibility verification).** While Dreier's contribution to `arXiv:2202.08326` is directly relevant to our mathematical connection on backdoor depth vs. size, his 2023–2025 work has pivoted primarily toward logic/structural graph theory (FOCS/STOC model checking), making Szeider (and secondarily Ordyniak) a tighter reciprocal fit for our SAT certification and acquisition-inclusive empirical benchmarks.
