#!/usr/bin/env python3
"""Build and validate evidence-backed researcher and paper dossiers."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from common import (
    DOSSIERS_DIR,
    ELIGIBILITY_STATES,
    EXISTING_RELATIONSHIP_LEVELS,
    slugify,
    utc_now_iso,
)

REQUIRED_RESEARCHER_FIELDS = (
    "full_name",
    "affiliation",
    "public_profile",
    "public_contact",
    "disambiguation_evidence",
    "relevant_publications",
    "eligibility_status",
    "existing_relationship",
    "relevant_contributions",
    "unresolved_questions",
    "implications_for_us",
    "potential_criticisms",
    "outreach_rationale",
    "full_text_analysis_scope",
)


def validate_researcher_dossier(data: dict[str, Any]) -> list[str]:
    """Return a list of validation errors (empty if valid)."""
    errors: list[str] = []
    for field in REQUIRED_RESEARCHER_FIELDS:
        if not data.get(field):
            errors.append(f"Missing required field: {field}")
    if data.get("eligibility_status") not in ELIGIBILITY_STATES:
        errors.append(f"Invalid eligibility_status: {data.get('eligibility_status')}")
    if data.get("existing_relationship") not in EXISTING_RELATIONSHIP_LEVELS:
        errors.append(f"Invalid existing_relationship: {data.get('existing_relationship')}")
    return errors


def render_researcher_dossier(data: dict[str, Any]) -> str:
    """Render a validated researcher dossier dict as structured Markdown."""
    errors = validate_researcher_dossier(data)
    if errors:
        raise ValueError("Dossier validation failed: " + "; ".join(errors))

    pubs_md = "\n".join(
        f"- **{p['title']}** ({p.get('date', p.get('year', 'n.d.'))}) — "
        f"`{p.get('arxiv_id', 'no-arXiv')}` | {p.get('url', '')}"
        for p in data["relevant_publications"]
    )
    disambig_md = "\n".join(f"- {item}" for item in data["disambiguation_evidence"])
    contrib_md = "\n".join(f"- {item}" for item in data["relevant_contributions"])
    open_q_md = "\n".join(f"- {item}" for item in data["unresolved_questions"])
    impl_md = "\n".join(f"- {item}" for item in data["implications_for_us"])
    crit_md = "\n".join(f"- {item}" for item in data["potential_criticisms"])

    return f"""# Researcher Dossier: {data['full_name']}

- **Last Updated:** {utc_now_iso()}
- **Verified Current Affiliation:** {data['affiliation']}
- **Public Scholarly Profile:** {data['public_profile']}
- **Public Professional Contact:** {data['public_contact']}
- **Endorsement Eligibility Status (`cs.CC`):** `{data['eligibility_status']}`
- **Existing Relationship Status:** `{data['existing_relationship']}`
- **Full-Text Analysis Scope:** {data['full_text_analysis_scope']}

## Identity Disambiguation Evidence

{disambig_md}

## Relevant Publications

{pubs_md}

## Exact Research Contributions Relevant to Our Manuscript

{contrib_md}

## Unresolved Questions Identified in Their Work

{open_q_md}

## Potential Implications for *The Dynamics of Tractability*

{impl_md}

## Potential Criticisms of Our Framework

{crit_md}

## Candidate Outreach Rationale

{data['outreach_rationale']}
"""


def write_researcher_dossier(
    data: dict[str, Any],
    output_dir: Path | None = None,
) -> Path:
    target_dir = output_dir or (DOSSIERS_DIR / "researchers")
    target_dir.mkdir(parents=True, exist_ok=True)
    path = target_dir / f"{slugify(data['full_name'])}.md"
    path.write_text(render_researcher_dossier(data), encoding="utf-8")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="List existing researcher and paper dossiers.")
    parser.add_argument("--kind", choices=["researchers", "papers", "connections"], default="researchers")
    args = parser.parse_args()
    folder = DOSSIERS_DIR / args.kind
    files = sorted(folder.glob("*.md")) if folder.exists() else []
    print(f"Dossiers in {args.kind}/ ({len(files)}):")
    for f in files:
        print(f"- {f.name}")


if __name__ == "__main__":
    main()
