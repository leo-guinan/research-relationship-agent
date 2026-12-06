#!/usr/bin/env python3
"""Discover and register candidate researchers and publications within daily budgets."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
from typing import Any

from common import (
    DAILY_BUDGET,
    DISCOVERY_DIR,
    append_jsonl,
    read_json,
    read_jsonl,
    slugify,
    utc_now_iso,
    write_json,
)

CANDIDATE_INDEX_PATH = DISCOVERY_DIR / "candidate_index.json"
PUBLICATION_INDEX_PATH = DISCOVERY_DIR / "publication_index.json"
SEARCH_HISTORY_PATH = DISCOVERY_DIR / "search_history.jsonl"


def load_candidate_index(path: Path = CANDIDATE_INDEX_PATH) -> dict[str, Any]:
    return read_json(path, default={"updated_at": utc_now_iso(), "candidates": {}})


def load_publication_index(path: Path = PUBLICATION_INDEX_PATH) -> dict[str, Any]:
    return read_json(path, default={"updated_at": utc_now_iso(), "publications": {}})


def count_screened_today(
    today_iso: str | None = None,
    index_path: Path = CANDIDATE_INDEX_PATH,
) -> int:
    day = today_iso or date.today().isoformat()
    index = load_candidate_index(index_path)
    return sum(
        1
        for c in index.get("candidates", {}).values()
        if str(c.get("discovered_at", "")).startswith(day)
    )


def register_candidate(
    name: str,
    cluster: str,
    seed_source: str,
    affiliation: str = "",
    existing_relationship: str = "NO_EXISTING_RELATIONSHIP",
    index_path: Path = CANDIDATE_INDEX_PATH,
    enforce_budget: bool = True,
) -> dict[str, Any]:
    """Register or update a candidate researcher in candidate_index.json."""
    index = load_candidate_index(index_path)
    candidates = index.setdefault("candidates", {})
    cid = slugify(name)

    if cid not in candidates and enforce_budget:
        screened = count_screened_today(index_path=index_path)
        if screened >= DAILY_BUDGET["max_new_profiles_screened"]:
            raise RuntimeError(
                f"Daily screening ceiling ({DAILY_BUDGET['max_new_profiles_screened']}) reached."
            )

    existing = candidates.get(cid, {})
    record = {
        "candidate_id": cid,
        "full_name": name,
        "affiliation": affiliation or existing.get("affiliation", ""),
        "cluster": cluster or existing.get("cluster", ""),
        "seed_source": seed_source or existing.get("seed_source", ""),
        "existing_relationship": existing_relationship
        or existing.get("existing_relationship", "NO_EXISTING_RELATIONSHIP"),
        "eligibility_status": existing.get("eligibility_status", "UNVERIFIED"),
        "identity": existing.get("identity", {}),
        "relevant_papers": existing.get("relevant_papers", []),
        "discovered_at": existing.get("discovered_at", utc_now_iso()),
        "updated_at": utc_now_iso(),
    }
    candidates[cid] = record
    index["updated_at"] = utc_now_iso()
    write_json(index_path, index)
    return record


def register_publication(
    paper_id: str,
    title: str,
    authors: list[str],
    year: int,
    arxiv_id: str | None = None,
    categories: list[str] | None = None,
    submission_date: str | None = None,
    venue: str = "",
    url: str = "",
    index_path: Path = PUBLICATION_INDEX_PATH,
) -> dict[str, Any]:
    """Register or update a publication in publication_index.json."""
    index = load_publication_index(index_path)
    pubs = index.setdefault("publications", {})
    record = {
        "paper_id": paper_id,
        "title": title,
        "authors": authors,
        "year": year,
        "arxiv_id": arxiv_id,
        "categories": categories or [],
        "submission_date": submission_date,
        "venue": venue,
        "url": url,
        "updated_at": utc_now_iso(),
    }
    pubs[paper_id] = record
    index["updated_at"] = utc_now_iso()
    write_json(index_path, index)
    return record


def log_search(
    source: str,
    query: str,
    result_count: int,
    notes: str = "",
    history_path: Path = SEARCH_HISTORY_PATH,
) -> dict[str, Any]:
    entry = {
        "timestamp": utc_now_iso(),
        "source": source,
        "query": query,
        "result_count": result_count,
        "notes": notes,
    }
    append_jsonl(history_path, entry)
    return entry


def main() -> None:
    parser = argparse.ArgumentParser(description="Register discovered researchers or search logs.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add-candidate", help="Register a candidate researcher")
    p_add.add_argument("--name", required=True)
    p_add.add_argument("--cluster", required=True)
    p_add.add_argument("--seed-source", required=True)
    p_add.add_argument("--affiliation", default="")

    p_list = sub.add_parser("list", help="List registered candidates")
    p_list.add_argument("--show-history", action="store_true")

    args = parser.parse_args()
    if args.cmd == "add-candidate":
        rec = register_candidate(
            name=args.name,
            cluster=args.cluster,
            seed_source=args.seed_source,
            affiliation=args.affiliation,
        )
        print(f"Registered candidate: {rec['candidate_id']} ({rec['full_name']})")
    elif args.cmd == "list":
        idx = load_candidate_index()
        for cid, rec in sorted(idx.get("candidates", {}).items()):
            print(f"- {cid}: {rec['full_name']} [{rec['eligibility_status']}] ({rec['affiliation']})")
        if args.show_history:
            print(f"\nSearch history entries: {len(read_jsonl(SEARCH_HISTORY_PATH))}")


if __name__ == "__main__":
    main()
