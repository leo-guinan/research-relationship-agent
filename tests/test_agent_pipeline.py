"""Unit and governance tests for research-relationship-agent."""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from build_dossier import validate_researcher_dossier
from common import WORKSPACE_ROOT, compute_arxiv_eligibility_window
from discover_candidates import register_candidate
from map_research_connections import add_edge, add_evidence, upsert_node
from prepare_outreach import count_words, record_outreach_entry, validate_outreach_draft
from rank_candidates import score_candidate
from track_research_value import record_research_value, summarize_research_value
from verify_eligibility import determine_eligibility_state, evaluate_submissions


def test_rolling_arxiv_window_2026_12_06() -> None:
    start, end = compute_arxiv_eligibility_window(date(2026, 12, 6))
    assert start == date(2021, 12, 6)
    assert end == date(2026, 9, 6)


def test_evaluate_submissions_strict_boundaries() -> None:
    subs = [
        {"arxiv_id": "2112.00001", "initial_submission_date": "2021-12-06", "categories": ["cs.CC"]},
        {"arxiv_id": "2202.08326", "initial_submission_date": "2022-02-17", "categories": ["cs.CC", "cs.LO"]},
        {"arxiv_id": "2305.00001", "initial_submission_date": "2023-05-01", "categories": ["cs.CC"]},
        {"arxiv_id": "2401.00001", "initial_submission_date": "2024-01-10", "categories": ["cs.CC"]},
        {"arxiv_id": "2609.00001", "initial_submission_date": "2026-09-06", "categories": ["cs.CC"]},
        {"arxiv_id": "2402.00001", "initial_submission_date": "2024-02-15", "categories": ["cs.AI"]},
    ]
    res = evaluate_submissions(subs, target_domain="cs.CC", as_of=date(2026, 12, 6))
    assert res["qualifying_count"] == 3
    assert res["meets_bibliographic_threshold"] is True
    assert [s["arxiv_id"] for s in res["qualifying_submissions"]] == [
        "2202.08326",
        "2305.00001",
        "2401.00001",
    ]


def test_eligibility_state_machine() -> None:
    assert determine_eligibility_state(True, True, True) == "VERIFIED_ELIGIBLE"
    assert determine_eligibility_state(True, True, False) == "VERIFIED_INELIGIBLE"
    assert determine_eligibility_state(True, False, None) == "POTENTIALLY_ELIGIBLE"
    assert determine_eligibility_state(False, False, None) == "UNVERIFIED"


def test_ranking_bounds_and_gate_separation() -> None:
    s = score_candidate(
        research_relevance=28,
        connection_specificity=24,
        reciprocal_value=17,
        existing_relationship=0,
        recency=9,
        eligibility_status="POTENTIALLY_ELIGIBLE",
    )
    assert s["total_score"] == 78
    assert s["eligible_for_direct_endorsement_outreach"] is False

    with pytest.raises(ValueError):
        score_candidate(
            research_relevance=35,
            connection_specificity=20,
            reciprocal_value=15,
            existing_relationship=0,
            recency=5,
            eligibility_status="VERIFIED_ELIGIBLE",
        )


def test_outreach_draft_validation_and_gate(tmp_path: Path) -> None:
    valid_draft = (
        "Dear Professor Example, I am Leo Guinan, an independent researcher at Idea Nexus Ventures. "
        "I recently read your paper on SAT backdoor depth and how branching into disconnected components "
        "yields certified tractability even when strong backdoor size is large. In my manuscript, "
        "The Dynamics of Tractability, I study observer-relative conditional tractability using a "
        "size-based strong backdoor exponent alongside acquisition-inclusive benchmarks against in-process "
        "CaDiCaL, where our Python structural wrappers lose to native incremental CDCL on short horizons. "
        "The manuscript does not resolve P versus NP and makes no asymptotic claims about unrestricted SAT. "
        "Because your depth parameter exposes a concrete limitation of our size-only invalidation criterion, "
        "I would welcome any brief criticism if it is of interest, and I am writing transparently to ask "
        "whether you would consider endorsing my submission to arXiv cs.CC. A readable PDF is available at "
        "https://example.org/paper.pdf. Please feel entirely free to decline with no obligation whatsoever. "
        "Thank you for your time and scholarship. Sincerely, Leo Guinan."
    )
    wc = count_words(valid_draft)
    assert 120 <= wc <= 220
    assert validate_outreach_draft(valid_draft) == []

    ledger = tmp_path / "outreach_ledger.jsonl"
    with pytest.raises(ValueError):
        record_outreach_entry(
            candidate_id="example",
            eligibility_status="POTENTIALLY_ELIGIBLE",
            dossier_id="dossiers/researchers/example.md",
            state="APPROVED",
            ledger_path=ledger,
        )


def test_graph_requires_evidence(tmp_path: Path) -> None:
    nodes = tmp_path / "nodes.jsonl"
    edges = tmp_path / "edges.jsonl"
    ev = tmp_path / "evidence.jsonl"
    upsert_node("paper:2202.08326", "Paper", "SAT Backdoors: Depth Beats Size", nodes_path=nodes)
    add_evidence("ev:1", "arXiv:2202.08326", "Section 3", "Backdoor depth definition", evidence_path=ev)
    edge = add_edge(
        "paper:2202.08326",
        "sec:framework",
        "LIMITS",
        evidence_id="ev:1",
        relationship_type="LIMITATION",
        edges_path=edges,
    )
    assert edge["edge_type"] == "LIMITS"

    with pytest.raises(ValueError):
        add_edge("paper:2202.08326", "sec:framework", "LIMITS", evidence_id="", edges_path=edges)


def test_daily_screening_budget(tmp_path: Path) -> None:
    idx = tmp_path / "candidate_index.json"
    for i in range(15):
        register_candidate(f"Researcher {i}", "test", "seed", index_path=idx, enforce_budget=True)
    with pytest.raises(RuntimeError):
        register_candidate("Researcher 15", "test", "seed", index_path=idx, enforce_budget=True)


def test_private_excluded_in_gitignore() -> None:
    gitignore = (WORKSPACE_ROOT / ".gitignore").read_text(encoding="utf-8")
    assert "private/" in gitignore


def test_dossier_validation_rejects_incomplete() -> None:
    errors = validate_researcher_dossier({"full_name": "Test Person"})
    assert len(errors) > 5


def test_research_value_ledger(tmp_path: Path) -> None:
    ledger = tmp_path / "research_value_ledger.jsonl"
    record_research_value(
        entry_id="rv:1",
        category="LIMITATION",
        title="Flat backdoor size vs component backdoor depth",
        summary="Disconnected components retain constant depth while size grows linearly.",
        source_artifact="dossiers/connections/conn_2202_08326_backdoor_depth_vs_lambda.md",
        ledger_path=ledger,
    )
    summary = summarize_research_value(ledger)
    assert summary["total_entries"] == 1
    assert summary["by_category"]["LIMITATION"] == 1

    with pytest.raises(ValueError):
        record_research_value(
            entry_id="rv:bad",
            category="INVALID_CAT",
            title="Bad",
            summary="Bad",
            source_artifact="none",
            ledger_path=ledger,
        )
