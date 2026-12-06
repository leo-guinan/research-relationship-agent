#!/usr/bin/env python3
"""Verify arXiv cs.CC endorsement eligibility using the rolling submission window."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
from typing import Any

from common import (
    DISCOVERY_DIR,
    ELIGIBILITY_DIR,
    ELIGIBILITY_STATES,
    append_jsonl,
    compute_arxiv_eligibility_window,
    read_json,
    slugify,
    utc_now_iso,
    write_json,
)

VERIFICATION_RECORDS_PATH = ELIGIBILITY_DIR / "verification_records.jsonl"
CANDIDATE_INDEX_PATH = DISCOVERY_DIR / "candidate_index.json"


def evaluate_submissions(
    submissions: list[dict[str, Any]],
    target_domain: str = "cs.CC",
    as_of: date | None = None,
    min_qualifying_papers: int = 3,
    accept_cs_domain: bool = False,
) -> dict[str, Any]:
    """Filter arXiv submissions against the rolling eligibility window.

    Each submission dict must contain:
      - arxiv_id: str
      - initial_submission_date: YYYY-MM-DD
      - categories: list[str]
    """
    ref_date = as_of or date.today()
    win_start, win_end = compute_arxiv_eligibility_window(ref_date)

    qualifying: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []

    for sub in submissions:
        sub_date = date.fromisoformat(sub["initial_submission_date"])
        cats = sub.get("categories", [])
        in_window = win_start < sub_date < win_end
        if accept_cs_domain:
            in_domain = any(c.startswith("cs.") for c in cats)
        else:
            in_domain = target_domain in cats

        if in_window and in_domain:
            qualifying.append(sub)
        else:
            reason = []
            if not in_window:
                reason.append(f"date {sub_date} outside ({win_start}, {win_end})")
            if not in_domain:
                reason.append(f"categories {cats} missing {target_domain}")
            excluded.append({**sub, "exclusion_reason": "; ".join(reason)})

    return {
        "as_of": ref_date.isoformat(),
        "window_start_exclusive": win_start.isoformat(),
        "window_end_exclusive": win_end.isoformat(),
        "target_domain": target_domain,
        "qualifying_count": len(qualifying),
        "meets_bibliographic_threshold": len(qualifying) >= min_qualifying_papers,
        "qualifying_submissions": qualifying,
        "excluded_submissions": excluded,
    }


def determine_eligibility_state(
    meets_bibliographic_threshold: bool,
    official_interface_checked: bool,
    official_interface_authorized: bool | None = None,
) -> str:
    """Map bibliographic count + official arXiv interface check to allowed states."""
    if official_interface_checked:
        if official_interface_authorized is True:
            return "VERIFIED_ELIGIBLE"
        if official_interface_authorized is False:
            return "VERIFIED_INELIGIBLE"
    if meets_bibliographic_threshold:
        return "POTENTIALLY_ELIGIBLE"
    return "UNVERIFIED"


def record_verification(
    candidate_id: str,
    full_name: str,
    state: str,
    evaluation: dict[str, Any],
    verification_url: str,
    notes: str = "",
    records_path: Path = VERIFICATION_RECORDS_PATH,
    candidate_index_path: Path = CANDIDATE_INDEX_PATH,
) -> dict[str, Any]:
    """Append an eligibility verification record and sync candidate_index.json."""
    if state not in ELIGIBILITY_STATES:
        raise ValueError(f"Invalid eligibility state '{state}'. Allowed: {ELIGIBILITY_STATES}")

    cid = slugify(candidate_id)
    record = {
        "candidate_id": cid,
        "full_name": full_name,
        "eligibility_status": state,
        "observed_at": utc_now_iso(),
        "verification_url": verification_url,
        "as_of": evaluation["as_of"],
        "window_start_exclusive": evaluation["window_start_exclusive"],
        "window_end_exclusive": evaluation["window_end_exclusive"],
        "target_domain": evaluation["target_domain"],
        "qualifying_count": evaluation["qualifying_count"],
        "qualifying_arxiv_ids": [s["arxiv_id"] for s in evaluation["qualifying_submissions"]],
        "notes": notes,
    }
    append_jsonl(records_path, record)

    if candidate_index_path.exists():
        idx = read_json(candidate_index_path)
        if cid in idx.get("candidates", {}):
            idx["candidates"][cid]["eligibility_status"] = state
            idx["candidates"][cid]["updated_at"] = utc_now_iso()
            idx["updated_at"] = utc_now_iso()
            write_json(candidate_index_path, idx)

    return record


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute rolling arXiv cs.CC eligibility window.")
    parser.add_argument(
        "--as-of",
        default=date.today().isoformat(),
        help="Evaluation date YYYY-MM-DD (default: today)",
    )
    args = parser.parse_args()
    ref = date.fromisoformat(args.as_of)
    start, end = compute_arxiv_eligibility_window(ref)
    print(f"arXiv cs.CC rolling eligibility window as of {ref.isoformat()}:")
    print(f"  Strictly later than : {start.isoformat()}")
    print(f"  Strictly earlier than: {end.isoformat()}")
    print("  Minimum qualifying papers: 3")


if __name__ == "__main__":
    main()
