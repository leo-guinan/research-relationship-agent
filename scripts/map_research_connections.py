#!/usr/bin/env python3
"""Map intellectual connections and maintain the typed scholarly relationship graph."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from common import (
    EDGE_TYPES,
    GRAPH_DIR,
    NODE_TYPES,
    RELATIONSHIP_TYPES,
    append_jsonl,
    read_jsonl,
    utc_now_iso,
)

NODES_PATH = GRAPH_DIR / "nodes.jsonl"
EDGES_PATH = GRAPH_DIR / "edges.jsonl"
EVIDENCE_PATH = GRAPH_DIR / "evidence.jsonl"


def upsert_node(
    node_id: str,
    node_type: str,
    label: str,
    metadata: dict[str, Any] | None = None,
    nodes_path: Path = NODES_PATH,
) -> dict[str, Any]:
    if node_type not in NODE_TYPES:
        raise ValueError(f"Invalid node_type '{node_type}'. Allowed: {NODE_TYPES}")

    existing = read_jsonl(nodes_path)
    for rec in existing:
        if rec["node_id"] == node_id:
            return rec

    node = {
        "node_id": node_id,
        "node_type": node_type,
        "label": label,
        "metadata": metadata or {},
        "created_at": utc_now_iso(),
    }
    append_jsonl(nodes_path, node)
    return node


def add_evidence(
    evidence_id: str,
    source_paper: str,
    location: str,
    summary: str,
    url: str = "",
    full_text_verified: bool = True,
    evidence_path: Path = EVIDENCE_PATH,
) -> dict[str, Any]:
    existing = read_jsonl(evidence_path)
    for rec in existing:
        if rec["evidence_id"] == evidence_id:
            return rec

    ev = {
        "evidence_id": evidence_id,
        "source_paper": source_paper,
        "location": location,
        "summary": summary,
        "url": url,
        "full_text_verified": full_text_verified,
        "recorded_at": utc_now_iso(),
    }
    append_jsonl(evidence_path, ev)
    return ev


def add_edge(
    source_id: str,
    target_id: str,
    edge_type: str,
    evidence_id: str,
    relationship_type: str | None = None,
    confidence: str = "HIGH",
    notes: str = "",
    edges_path: Path = EDGES_PATH,
) -> dict[str, Any]:
    if edge_type not in EDGE_TYPES:
        raise ValueError(f"Invalid edge_type '{edge_type}'. Allowed: {EDGE_TYPES}")
    if relationship_type is not None and relationship_type not in RELATIONSHIP_TYPES:
        raise ValueError(f"Invalid relationship_type '{relationship_type}'. Allowed: {RELATIONSHIP_TYPES}")
    if not evidence_id:
        raise ValueError("Every substantive research edge must reference an evidence_id.")

    edge = {
        "source_id": source_id,
        "target_id": target_id,
        "edge_type": edge_type,
        "relationship_type": relationship_type,
        "evidence_id": evidence_id,
        "confidence": confidence,
        "notes": notes,
        "created_at": utc_now_iso(),
    }
    existing = read_jsonl(edges_path)
    for rec in existing:
        if (
            rec["source_id"] == source_id
            and rec["target_id"] == target_id
            and rec["edge_type"] == edge_type
            and rec["evidence_id"] == evidence_id
        ):
            return rec
    append_jsonl(edges_path, edge)
    return edge


def graph_summary(
    nodes_path: Path = NODES_PATH,
    edges_path: Path = EDGES_PATH,
    evidence_path: Path = EVIDENCE_PATH,
) -> dict[str, int]:
    return {
        "nodes": len(read_jsonl(nodes_path)),
        "edges": len(read_jsonl(edges_path)),
        "evidence": len(read_jsonl(evidence_path)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect scholarly relationship graph statistics.")
    parser.parse_args()
    stats = graph_summary()
    print(
        f"Scholarly graph: {stats['nodes']} nodes, "
        f"{stats['edges']} edges, {stats['evidence']} evidence records."
    )


if __name__ == "__main__":
    main()
