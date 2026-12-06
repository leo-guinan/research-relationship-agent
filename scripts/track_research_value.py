#!/usr/bin/env python3
"""Track scientific and network value generated independently of outreach outcomes."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
from typing import Any

from common import REPORTS_DIR, append_jsonl, read_jsonl, utc_now_iso

RESEARCH_VALUE_LEDGER_PATH = REPORTS_DIR / "research_value_ledger.jsonl"

VALUE_CATEGORIES = (
    "STRUCTURAL_COORDINATE",
    "LIMITATION",
    "MANUSCRIPT_CORRECTION",
    "REDISCOVERY",
    "COUNTEREXAMPLE",
    "OPEN_QUESTION",
    "ELIGIBLE_CONTACT",
)


def record_research_value(
    *,
    entry_id: str,
    category: str,
    title: str,
    summary: str,
    source_artifact: str,
    batch_id: str = "initial_batch_2026_12_06",
    manuscript_impact: str = "",
    status: str = "RECORDED",
    ledger_path: Path = RESEARCH_VALUE_LEDGER_PATH,
) -> dict[str, Any]:
    """Append a research-value entry (deduplicated by entry_id)."""
    if category not in VALUE_CATEGORIES:
        raise ValueError(f"Invalid category '{category}'. Allowed: {VALUE_CATEGORIES}")

    existing = read_jsonl(ledger_path)
    for rec in existing:
        if rec["entry_id"] == entry_id:
            return rec

    entry = {
        "entry_id": entry_id,
        "batch_id": batch_id,
        "category": category,
        "title": title,
        "summary": summary,
        "source_artifact": source_artifact,
        "manuscript_impact": manuscript_impact,
        "status": status,
        "recorded_at": utc_now_iso(),
    }
    append_jsonl(ledger_path, entry)
    return entry


def summarize_research_value(ledger_path: Path = RESEARCH_VALUE_LEDGER_PATH) -> dict[str, Any]:
    rows = read_jsonl(ledger_path)
    counts = Counter(r["category"] for r in rows)
    return {
        "total_entries": len(rows),
        "by_category": dict(sorted(counts.items())),
        "entries": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect the Research-Value Ledger.")
    parser.parse_args()
    summary = summarize_research_value()
    print(f"Research-Value Ledger: {summary['total_entries']} entries")
    for cat, count in summary["by_category"].items():
        print(f"  - {cat}: {count}")
    for entry in summary["entries"]:
        print(f"  [{entry['category']}] {entry['title']} ({entry['status']})")


if __name__ == "__main__":
    main()
