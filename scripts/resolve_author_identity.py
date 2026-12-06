#!/usr/bin/env python3
"""Resolve and disambiguate author identities across scholarly identifiers."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from common import DISCOVERY_DIR, read_json, slugify, utc_now_iso, write_json

CANDIDATE_INDEX_PATH = DISCOVERY_DIR / "candidate_index.json"


def update_author_identity(
    candidate_id: str,
    *,
    affiliation: str | None = None,
    homepage: str | None = None,
    public_email: str | None = None,
    orcid: str | None = None,
    dblp_url: str | None = None,
    arxiv_author_id: str | None = None,
    openalex_id: str | None = None,
    semantic_scholar_id: str | None = None,
    disambiguation_evidence: list[str] | None = None,
    index_path: Path = CANDIDATE_INDEX_PATH,
) -> dict[str, Any]:
    """Attach verified disambiguation metadata to a registered candidate."""
    index = read_json(index_path, default={"updated_at": utc_now_iso(), "candidates": {}})
    cid = slugify(candidate_id)
    if cid not in index["candidates"]:
        raise KeyError(f"Candidate '{cid}' not found in {index_path}")

    cand = index["candidates"][cid]
    if affiliation:
        cand["affiliation"] = affiliation

    ident = cand.setdefault("identity", {})
    updates = {
        "homepage": homepage,
        "public_email": public_email,
        "orcid": orcid,
        "dblp_url": dblp_url,
        "arxiv_author_id": arxiv_author_id,
        "openalex_id": openalex_id,
        "semantic_scholar_id": semantic_scholar_id,
    }
    for key, val in updates.items():
        if val is not None:
            ident[key] = val

    if disambiguation_evidence:
        existing_ev = ident.setdefault("disambiguation_evidence", [])
        for item in disambiguation_evidence:
            if item not in existing_ev:
                existing_ev.append(item)

    ident["verified_at"] = utc_now_iso()
    cand["updated_at"] = utc_now_iso()
    index["updated_at"] = utc_now_iso()
    write_json(index_path, index)
    return cand


def main() -> None:
    parser = argparse.ArgumentParser(description="Update author identity disambiguation metadata.")
    parser.add_argument("--candidate", required=True, help="Candidate ID or full name")
    parser.add_argument("--affiliation")
    parser.add_argument("--homepage")
    parser.add_argument("--public-email")
    parser.add_argument("--orcid")
    parser.add_argument("--dblp-url")
    parser.add_argument("--arxiv-author-id")
    parser.add_argument("--evidence", action="append", default=[])
    args = parser.parse_args()

    rec = update_author_identity(
        args.candidate,
        affiliation=args.affiliation,
        homepage=args.homepage,
        public_email=args.public_email,
        orcid=args.orcid,
        dblp_url=args.dblp_url,
        arxiv_author_id=args.arxiv_author_id,
        disambiguation_evidence=args.evidence or None,
    )
    print(f"Updated identity for {rec['full_name']} ({rec['candidate_id']})")


if __name__ == "__main__":
    main()
