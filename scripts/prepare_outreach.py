#!/usr/bin/env python3
"""Prepare and validate individualized outreach drafts and private ledger entries.

Never sends messages automatically. All outreach artifacts live in private/.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Any

from common import (
    OUTREACH_STATES,
    PRIVATE_DIR,
    append_jsonl,
    read_jsonl,
    slugify,
    utc_now_iso,
)

LEDGER_PATH = PRIVATE_DIR / "outreach_ledger.jsonl"

FORBIDDEN_PHRASES = (
    "groundbreaking discovery",
    "revolutionary breakthrough",
    "solves p vs np",
    "resolves p versus np",
    "proves p != np",
    "urgent",
    "as soon as possible",
    "guarantee",
    "compensate",
    "payment",
)


def count_words(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def validate_outreach_draft(
    draft_text: str,
    *,
    require_p_vs_np_disclaimer: bool = True,
    min_words: int = 120,
    max_words: int = 220,
) -> list[str]:
    """Validate draft length, tone, truthfulness, and required disclosures."""
    errors: list[str] = []
    wc = count_words(draft_text)
    if wc < min_words or wc > max_words:
        errors.append(f"Word count {wc} outside target range [{min_words}, {max_words}].")

    lower = draft_text.lower()
    for phrase in FORBIDDEN_PHRASES:
        if phrase in lower:
            errors.append(f"Forbidden phrase detected: '{phrase}'.")

    if "endors" not in lower:
        errors.append("Draft must transparently explain the arXiv endorsement request.")
    if "no obligation" not in lower and "decline" not in lower:
        errors.append("Draft must make clear the recipient may decline without obligation.")
    if require_p_vs_np_disclaimer and "p versus np" not in lower and "p vs np" not in lower and "p vs. np" not in lower:
        errors.append("Draft should explicitly state that the manuscript does not resolve P versus NP.")

    return errors


def record_outreach_entry(
    candidate_id: str,
    eligibility_status: str,
    dossier_id: str,
    state: str,
    draft_path: str = "",
    human_approval_status: str = "PENDING",
    notes: str = "",
    ledger_path: Path = LEDGER_PATH,
) -> dict[str, Any]:
    """Append an outreach state transition to private/outreach_ledger.jsonl."""
    if state not in OUTREACH_STATES:
        raise ValueError(f"Invalid outreach state '{state}'. Allowed: {OUTREACH_STATES}")
    if state in ("APPROVED", "CONTACTED") and eligibility_status != "VERIFIED_ELIGIBLE":
        raise ValueError(
            f"Cannot transition to {state}: candidate eligibility is '{eligibility_status}' (must be VERIFIED_ELIGIBLE)."
        )

    entry = {
        "candidate_id": slugify(candidate_id),
        "eligibility_verification": eligibility_status,
        "dossier_id": dossier_id,
        "state": state,
        "draft_path": draft_path,
        "human_approval_status": human_approval_status,
        "timestamp": utc_now_iso(),
        "response_status": "NONE",
        "research_feedback": "",
        "endorsement_outcome": "NONE",
        "contact_restrictions": "",
        "notes": notes,
    }
    append_jsonl(ledger_path, entry)
    return entry


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect private outreach ledger or validate a draft.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate", help="Validate a draft text file")
    p_val.add_argument("--file", required=True)

    sub.add_parser("status", help="Show private outreach ledger entries")

    args = parser.parse_args()
    if args.cmd == "validate":
        text = Path(args.file).read_text(encoding="utf-8")
        errs = validate_outreach_draft(text)
        wc = count_words(text)
        if errs:
            print(f"INVALID ({wc} words):")
            for e in errs:
                print(f"  - {e}")
            raise SystemExit(1)
        print(f"VALID ({wc} words).")
    elif args.cmd == "status":
        rows = read_jsonl(LEDGER_PATH)
        print(f"Outreach ledger entries: {len(rows)}")
        for r in rows:
            print(
                f"- {r['candidate_id']}: state={r['state']} "
                f"eligibility={r['eligibility_verification']} approval={r['human_approval_status']}"
            )


if __name__ == "__main__":
    main()
