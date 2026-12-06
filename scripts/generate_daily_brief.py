#!/usr/bin/env python3
"""Generate the structured 10-section daily research brief."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
from typing import Any

from common import REPORTS_DIR, utc_now_iso
from map_research_connections import graph_summary
from rank_candidates import rank_all_candidates


def render_daily_brief(
    *,
    brief_date: str,
    recommended_contact: str,
    eligibility_summary: str,
    relevant_paper_summary: str,
    manuscript_connection: str,
    potential_criticism: str,
    proposed_message: str,
    other_candidates: list[str],
    new_literature: list[str],
    network_changes: str,
    remaining_uncertainties: list[str],
) -> str:
    other_md = "\n".join(f"- {c}" for c in other_candidates) or "- None."
    lit_md = "\n".join(f"- {l}" for l in new_literature) or "- None."
    unc_md = "\n".join(f"- {u}" for u in remaining_uncertainties) or "- None."

    return f"""# Daily Research Brief — {brief_date}

*Generated: {utc_now_iso()} | Project: The Dynamics of Tractability (`cs.CC`)*

## 1. Recommended Next Contact

{recommended_contact}

## 2. Verified Eligibility Status

{eligibility_summary}

## 3. Relevant Paper and Specific Contribution

{relevant_paper_summary}

## 4. Connection to *The Dynamics of Tractability*

{manuscript_connection}

## 5. Potential Criticism or Limitation

{potential_criticism}

## 6. Proposed Individualized Message (Draft — Not Sent)

{proposed_message}

## 7. Other Qualified / Evaluated Candidates

{other_md}

## 8. Newly Identified Literature

{lit_md}

## 9. Research Network Changes

{network_changes}

## 10. Remaining Uncertainties

{unc_md}
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Show quick status for daily brief generation.")
    parser.add_argument("--date", default=date.today().isoformat())
    args = parser.parse_args()
    stats = graph_summary()
    ranked = rank_all_candidates()
    print(f"Date: {args.date}")
    print(f"Ranked candidates: {len(ranked)}")
    print(f"Graph: {stats}")
    brief_path = REPORTS_DIR / "daily" / f"{args.date}.md"
    print(f"Brief path: {brief_path} (exists={brief_path.exists()})")


if __name__ == "__main__":
    main()
