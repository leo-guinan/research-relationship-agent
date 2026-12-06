# Researcher Dossier: Stefan Szeider

- **Last Updated:** 2026-12-06T18:55:00+00:00
- **Verified Current Affiliation:** Univ.-Prof. Dr., Head of the Algorithms and Complexity Group, Faculty of Informatics, TU Wien (Vienna University of Technology)
- **Public Scholarly Profile:** <https://ac.tuwien.ac.at/team/stefan-szeider/> | DBLP: <https://dblp.org/pid/s/StefanSzeider.html> | ORCID: `0000-0001-8994-1656`
- **Public Professional Contact:** `sz@ac.tuwien.ac.at` / `stefan.szeider@tuwien.ac.at`
- **Endorsement Eligibility Status (`cs.CC`):** `POTENTIALLY_ELIGIBLE` (≥3 qualifying `cs.*` arXiv papers in `2021-12-06`..`2026-09-06`; official authenticated `arxiv.org/auth/show-endorsers/2202.08326` check pending Leo's arXiv login)
- **Existing Relationship Status:** `NO_EXISTING_RELATIONSHIP`
- **Full-Text Analysis Scope:** Based on arXiv abstract, JCSS 2024 publication metadata, and secondary technical summaries of `arXiv:2202.08326`; full PDF proof internals of separator obstructions were not directly downloaded in this session and are marked as limits of analysis where relevant.

## Identity Disambiguation Evidence

- TU Wien Algorithms and Complexity Group faculty profile lists Prof. Stefan Szeider (`sz@ac.tuwien.ac.at`), ORCID `0000-0001-8994-1656`.
- Co-author of both foundational citations already in our manuscript bibliography (`gaspers2012backdoors`, `samer2010algorithms`) and of `arXiv:2202.08326` (*SAT Backdoors: Depth Beats Size*, JCSS 2024).

## Relevant Publications

- **SAT Backdoors: Depth Beats Size** (2022-02-16; JCSS 142, 103520, 2024) — `arXiv:2202.08326` | <https://arxiv.org/abs/2202.08326>
- **Backdoors to Satisfaction** (2012, with Serge Gaspers) — LNCS 7370, pp. 287–317 (already cited in *The Dynamics of Tractability* as `gaspers2012backdoors`)
- **Algorithms for Propositional Model Counting** (2010, with Marko Samer) — J. Discrete Algorithms 8(1):50–64 (already cited in *The Dynamics of Tractability* as `samer2010algorithms`)
- **CSP Beyond Tractable Constraint Languages** (CP 2022 / Constraints 2023, with Jan Dreier & Sebastian Ordyniak)
- **Extracting Problem Structure with LLMs for Optimized SAT Local Search** (2025-01, with André Schidler) — `arXiv:2501.14630` [cs.AI]
- **Explaining Decisions in ML Models: a Parameterized Complexity Analysis (Part I)** (2025-11, with Ordyniak, Paesani, Rychlicki) — `arXiv:2511.03545` [cs.AI]
- **Streaming LRAT Certificates into Lean Theorems** (2026-07) — `arXiv:2607.00815` [cs.LO]
- **PBLean: Pseudo-Boolean Proof Certificates for Lean 4** (2026-02) — `arXiv:2602.08692` [cs.LO]

## Exact Research Contributions Relevant to Our Manuscript

- Co-authored the two primary structural-tractability foundations our manuscript uses as positive controls: strong Horn/2-SAT backdoors (`gaspers2012backdoors`, Prop. 1a) and primal-graph treewidth DP (`samer2010algorithms`, Prop. 1b).
- In `arXiv:2202.08326` (JCSS 2024), extended Mählmann–Siebertz–Vigny (2021) recursive backdoor depth to **Horn** and **Krom (2-SAT)** base classes via FPT approximation algorithms using obstruction trees with separator obstructions and a game-theoretic characterization, yielding linear-time SAT solving for bounded backdoor depth.
- Recent 2025–2026 work bridges SAT/CSP certification, proof checking (LRAT/Lean), and structural SAT exploitation—directly intersecting our certified-bound and proof-verified experimental methodology.

## Unresolved Questions Identified in Their Work

- Practical acquisition-inclusive tradeoffs: FPT approximation constants for computing backdoor depth vs. direct incremental CDCL (`CaDiCaL` IPASIR) on recurring/evolving SAT families.
- Dynamic maintenance and invalidation of backdoor-depth component trees under incremental clause additions/deletions.

## Potential Implications for *The Dynamics of Tractability*

- **Direct limitation on Proposition 4 and `CT-001A` `HCT-A5`:** Our disjoint-pair strong Horn-backdoor lower bound (`|B_Horn| >= r`) breaks size-based certification (`lambda = |B|/log2 N > 1.0`), yet formulas with `Omega(n)` disjoint non-Horn pairs can still have constant backdoor depth `O(1)` when components decouple.
- Our Related Work (`sec:related`) currently cites `gaspers2012backdoors` (2012) and `samer2010algorithms` (2010) without discussing the 2021–2024 shift from backdoor size to backdoor depth.

## Potential Criticisms of Our Framework

- Focusing our certified enumeration exponent `lambda = |B|/log2 N` strictly on flat strong-backdoor size omits stronger, established component-decomposing parameters (backdoor depth, backdoor trees).
- Testing Python structural wrappers against C++ `CaDiCaL 3.1.0` conflates algorithmic overhead with implementation-language asymmetry (already disclosed in Limitation 4, `sec:limitations`).

## Candidate Outreach Rationale

**Primary candidate (pending official arXiv eligibility verification).** Stefan Szeider is the senior co-author of *both* structural-tractability foundations already cited in our manuscript (`gaspers2012backdoors`, `samer2010algorithms`) *and* `arXiv:2202.08326` (*Depth Beats Size*), and his recent 2025–2026 research actively combines SAT structure, certification, and formal verification. Our manuscript offers concrete reciprocal value: an audited, SHA-256-sealed acquisition-inclusive benchmark comparing Horn/2-SAT backdoor & treewidth certification against exact-version in-process IPASIR `CaDiCaL 3.1.0` (including honest negative results), plus a concrete question on whether backdoor-depth certification recovers tractability after our Proposition 4 size-based invalidation. **Hold direct endorsement outreach until Leo verifies `VERIFIED_ELIGIBLE` on arXiv.**
