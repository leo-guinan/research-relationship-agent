# Research Relationship Discovery Agent

**Project:** *The Dynamics of Tractability: Observer-Relative Complexity, Structural Clocks, and Historical Computation*  
**Principal Investigator:** Leo Guinan (Idea Nexus Ventures)  
**Target arXiv Endorsement Category:** `cs.CC` (Computational Complexity)

## Mission

This workspace houses a scholarly research-intelligence and academic relationship discovery pipeline designed to:

1. **Immediate objective:** Identify an appropriate, verified-eligible `cs.CC` arXiv endorser whose active research intersects substantively with *The Dynamics of Tractability*.
2. **Continuing objective:** Construct an evidence-backed, verifiable scholarly relationship graph connecting Leo's research to established and emerging literature in parameterized complexity, SAT backdoors, treewidth, knowledge compilation, incremental CDCL, I/O complexity, logical clocks, algorithm selection, and computational metareasoning.

This is a **scholarly research assistant**, not an autonomous mass-outreach or marketing tool. All external communications require Leo's explicit approval, and `private/` is excluded from public source control.

## Workspace Layout

```text
research-relationship-agent/
├── README.md                  # This file
├── AGENT.md                   # Complete operational specification and guardrails
├── config.yaml                # Rolling eligibility rules, ranking weights, daily budgets, source paths
├── .gitignore                 # Excludes private/ from source control
├── research/                  # Authoritative local manuscript & claim indices (read-only mirror of frozen sources)
├── discovery/                 # Candidate index, publication index, search audit log
├── dossiers/                  # Evidence-backed researcher, paper, and mathematical connection dossiers
├── graph/                     # Typed scholarly relationship graph (nodes, edges, evidence JSONL)
├── eligibility/               # Timestamped arXiv endorsement eligibility verification records
├── reports/                   # Daily research briefs, literature updates, manuscript feedback
├── scripts/                   # Modular Python CLI pipeline
├── tests/                     # Unit and integrity tests
└── private/                   # EXCLUDED FROM GIT: outreach ledger, approved drafts, endorsement codes
```

## Quick Start

Run tests from the workspace root using the project's virtual environment:

```bash
../.venv/bin/pytest tests/
```

Key CLI entrypoints (all support `--help`):

- `scripts/discover_candidates.py` — Register and screen candidate profiles from seeds or API responses
- `scripts/resolve_author_identity.py` — Disambiguate author identities across arXiv, DBLP, ORCID, OpenAlex
- `scripts/verify_eligibility.py` — Compute rolling `cs.CC` window and record eligibility verification states
- `scripts/build_dossier.py` — Assemble/validate structured researcher and paper dossiers
- `scripts/map_research_connections.py` — Record typed intellectual connections and update `graph/*.jsonl`
- `scripts/rank_candidates.py` — Score candidates on the transparent 100-point rubric (eligibility as separate gate)
- `scripts/prepare_outreach.py` — Generate and validate 120–220 word individualized drafts in `private/`
- `scripts/generate_daily_brief.py` — Compile the daily research brief from verified records

## Governance & Security

- **Frozen source policy:** Never modify files in `../dynamics-of-tractability/`, `../ct001_tractability_chamber/`, or `../ct001a_robustness_audit/`.
- **Endorsement security:** Never place arXiv endorsement codes, private endorsement URLs, or private correspondence outside `private/`.
- **Human-in-the-loop:** No message is ever sent automatically; outreach drafts remain in `DRAFT_READY` until Leo explicitly approves them.
