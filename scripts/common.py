"""Shared utilities, paths, schemas, and constants for research-relationship-agent."""

from __future__ import annotations

import json
import re
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = WORKSPACE_ROOT / "config.yaml"
RESEARCH_DIR = WORKSPACE_ROOT / "research"
DISCOVERY_DIR = WORKSPACE_ROOT / "discovery"
DOSSIERS_DIR = WORKSPACE_ROOT / "dossiers"
GRAPH_DIR = WORKSPACE_ROOT / "graph"
ELIGIBILITY_DIR = WORKSPACE_ROOT / "eligibility"
REPORTS_DIR = WORKSPACE_ROOT / "reports"
PRIVATE_DIR = WORKSPACE_ROOT / "private"

ELIGIBILITY_STATES = (
    "VERIFIED_ELIGIBLE",
    "POTENTIALLY_ELIGIBLE",
    "UNVERIFIED",
    "VERIFIED_INELIGIBLE",
)

OUTREACH_STATES = (
    "DISCOVERED",
    "RESEARCHED",
    "ELIGIBILITY_PENDING",
    "QUALIFIED",
    "DRAFT_READY",
    "APPROVED",
    "CONTACTED",
    "RESPONDED",
    "DECLINED",
    "ENDORSED",
    "CLOSED",
)

RELATIONSHIP_TYPES = (
    "FOUNDATION",
    "EQUIVALENCE",
    "EXTENSION",
    "CONTRAST",
    "LIMITATION",
    "COUNTEREXAMPLE",
    "APPLICATION",
    "OPEN_QUESTION",
)

EXISTING_RELATIONSHIP_LEVELS = (
    "PERSONALLY_KNOWN",
    "PREVIOUSLY_CORRESPONDED",
    "GENUINE_MUTUAL_INTRO",
    "SHARED_COMMUNITY",
    "NO_EXISTING_RELATIONSHIP",
)

NODE_TYPES = (
    "Researcher",
    "Paper",
    "Theorem",
    "Definition",
    "Algorithm",
    "ResearchQuestion",
    "ExperimentalFinding",
    "Institution",
    "ResearchGroup",
    "ManuscriptSection",
)

EDGE_TYPES = (
    "AUTHORED",
    "CITES",
    "SUPPORTS",
    "REPRODUCES",
    "EXTENDS",
    "CONTRADICTS",
    "LIMITS",
    "IMPLEMENTS",
    "EVALUATES",
    "RELATED_TO",
    "OPEN_QUESTION",
    "KNOWN_CONTACT",
)

RANKING_WEIGHTS = {
    "research_relevance": 30,
    "connection_specificity": 25,
    "reciprocal_value": 20,
    "existing_relationship": 15,
    "recency": 10,
}

DAILY_BUDGET = {
    "max_new_profiles_screened": 15,
    "max_deep_investigations": 5,
    "max_papers_read": 5,
    "max_qualified_recommendations": 3,
    "max_primary_recommendations": 1,
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def slugify(text: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip().lower()).strip("_")
    return cleaned or "unnamed"


def read_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    records: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            stripped = line.strip()
            if stripped:
                records.append(json.loads(stripped))
    return records


def append_jsonl(path: Path, record: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def write_jsonl(path: Path, records: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")


def subtract_months(d: date, months: int) -> date:
    """Subtract calendar months from date d, clamping day to month length."""
    year = d.year
    month = d.month - months
    while month <= 0:
        month += 12
        year -= 1
    # Determine max day in target month
    if month in (1, 3, 5, 7, 8, 10, 12):
        max_day = 31
    elif month in (4, 6, 9, 11):
        max_day = 30
    else:
        is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
        max_day = 29 if is_leap else 28
    return date(year, month, min(d.day, max_day))


def compute_arxiv_eligibility_window(as_of: date) -> tuple[date, date]:
    """Return (window_start_exclusive, window_end_exclusive) for arXiv endorsement.

    A submission qualifies if window_start < submission_date < window_end.
    On 2026-12-06: strictly later than 2021-12-06 and strictly earlier than 2026-09-06.
    """
    window_start = subtract_months(as_of, 5 * 12)
    window_end = subtract_months(as_of, 3)
    return window_start, window_end
