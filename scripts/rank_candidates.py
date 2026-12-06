#!/usr/bin/env python3
"""Rank research candidates using the transparent 100-point rubric.

Eligibility is strictly a separate gate and never a score multiplier.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from common import (
    DISCOVERY_DIR,
    ELIGIBILITY_STATES,
    RANKING_WEIGHTS,
    read_json,
    write_json,
)

CANDIDATE_INDEX_PATH = DISCOVERY_DIR / "candidate_index.json"


def score_candidate(
    *,
    research_relevance: float,
    connection_specificity: float,
    reciprocal_value: float,
    existing_relationship: float,
    recency: float,
    eligibility_status: str,
) -> dict[str, Any]:
    """Validate bounds and compute transparent 100-point score + separate outreach gate."""
    if eligibility_status not in ELIGIBILITY_STATES:
        raise ValueError(f"Invalid eligibility_status '{eligibility_status}'")

    components = {
        "research_relevance": research_relevance,
        "connection_specificity": connection_specificity,
        "reciprocal_value": reciprocal_value,
        "existing_relationship": existing_relationship,
        "recency": recency,
    }
    for key, max_val in RANKING_WEIGHTS.items():
        val = components[key]
        if not (0 <= val <= max_val):
            raise ValueError(f"{key} score {val} out of valid range [0, {max_val}]")

    total = round(sum(components.values()), 2)
    return {
        "components": components,
        "total_score": total,
        "max_score": 100,
        "eligibility_status": eligibility_status,
        "eligible_for_direct_endorsement_outreach": eligibility_status == "VERIFIED_ELIGIBLE",
    }


def rank_all_candidates(index_path: Path = CANDIDATE_INDEX_PATH) -> list[dict[str, Any]]:
    """Return candidates sorted by total_score descending, preserving eligibility gate."""
    idx = read_json(index_path, default={"candidates": {}})
    ranked: list[dict[str, Any]] = []
    for cid, rec in idx.get("candidates", {}).items():
        ranking = rec.get("ranking")
        if ranking:
            ranked.append(
                {
                    "candidate_id": cid,
                    "full_name": rec["full_name"],
                    "affiliation": rec.get("affiliation", ""),
                    "eligibility_status": rec.get("eligibility_status", "UNVERIFIED"),
                    "eligible_for_direct_endorsement_outreach": rec.get("eligibility_status")
                    == "VERIFIED_ELIGIBLE",
                    "total_score": ranking["total_score"],
                    "components": ranking["components"],
                }
            )
    ranked.sort(key=lambda r: (r["eligible_for_direct_endorsement_outreach"], r["total_score"]), reverse=True)
    return ranked


def save_candidate_score(
    candidate_id: str,
    score_dict: dict[str, Any],
    index_path: Path = CANDIDATE_INDEX_PATH,
) -> None:
    idx = read_json(index_path, default={"candidates": {}})
    if candidate_id not in idx.get("candidates", {}):
        raise KeyError(f"Candidate '{candidate_id}' not found")
    idx["candidates"][candidate_id]["ranking"] = score_dict
    write_json(index_path, idx)


def main() -> None:
    parser = argparse.ArgumentParser(description="Display ranked candidates.")
    parser.parse_args()
    ranked = rank_all_candidates()
    if not ranked:
        print("No scored candidates found.")
        return
    for i, item in enumerate(ranked, 1):
        gate = "GATE:OPEN" if item["eligible_for_direct_endorsement_outreach"] else "GATE:HOLD"
        print(
            f"{i}. {item['full_name']} — {item['total_score']}/100 "
            f"[{item['eligibility_status']} | {gate}]"
        )


if __name__ == "__main__":
    main()
