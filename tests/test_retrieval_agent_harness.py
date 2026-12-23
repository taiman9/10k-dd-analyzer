"""Tests for the Retrieval Agent with a fake Pinecone `query_index`.

Covers the paths through `run()`:

  1. retry_on_low_confidence   — primary scores low, alternates high → retry fires
  2. zero_results              — all queries return empty → early exit, no LLM call
  3. hard_floor_not_met        — all scores below RETRIEVAL_HARD_FLOOR → early exit
  4. ok_no_retry               — primary scores above threshold → single pass
  5. per_dimension_floor       — dimension overrides confidence_floor → no retry
  6. audits accumulate across dimensions, and failed searches are recorded
"""

from __future__ import annotations

import copy

import pytest

from src import config
from src.agents import retrieval_agent
from tests import fakes


@pytest.fixture
def search(monkeypatch):
    """Install a fake `retrieval_agent.query_index`; monkeypatch restores the real one."""

    def install(fake) -> None:
        monkeypatch.setattr(retrieval_agent, "query_index", fake)

    return install


def _make_mock(score: float, n_results: int = 3, alternates=frozenset(), alternate_score=None):
    """A fake `query_index` returning `n_results` hits at `score`.

    Queries in `alternates` score `alternate_score` instead, so a test can tell
    the retry's alternate queries from the primary ones.
    """

    def mock_query_index(
        query: str, top_k: int | None = None, section_types=None, namespace: str = ""
    ):
        hit = alternate_score if query in alternates else score
        if top_k is None:
            top_k = 5
        return [
            {
                "id": f"{namespace}-{query[:20]}-{i}",
                "text": f"mock text for '{query[:30]}' hit {i}",
                "score": hit - i * 0.01,
                "headings": ["Item 7"],
                "source_document": namespace,
                "source_page": i + 1,
            }
            for i in range(min(n_results, top_k))
        ]

    return mock_query_index


# ---------------------------------------------------------------------------
# Test 1: retry fires when primary confidence is low, alternates are high
# ---------------------------------------------------------------------------


def test_retry_on_low_confidence(search) -> None:
    """Primary queries produce low scores; alternate queries produce high scores.
    Expect: retry fires (attempts == 2), final chunks populated, outcome 'ok'.
    """
    state = fakes.state()
    alternates = frozenset(state["dimensions"][0].get("alternate_queries", []))
    search(_make_mock(score=0.20, alternates=alternates, alternate_score=0.90))
    state = retrieval_agent.run(state)

    assert state["_retrieval_attempts"] == 2, "Should have retried"
    # retry_score = mean of top-3 from merged pool; alternates at 0.90 dominate
    assert state["_retrieval_score"] >= 0.85, f"Score too low: {state['_retrieval_score']}"
    assert len(state["_retrieved_chunks"]) > 0, "Chunks should be populated"
    assert state["_retrieval_audit"]["outcome"] == "ok"


# ---------------------------------------------------------------------------
# Test 2: zero results → early exit, no retry attempted
# ---------------------------------------------------------------------------


def test_zero_results_early_exit(search) -> None:
    """All queries return empty lists (namespace miss).
    Expect: early exit with outcome 'zero_results', no chunks, no LLM call.
    """
    state = fakes.state()

    def empty_mock(query, top_k=None, section_types=None, namespace=""):
        return []

    search(empty_mock)
    state = retrieval_agent.run(state)

    assert state["_retrieved_chunks"] == [], "No chunks expected"
    assert state["_retrieval_score"] == 0.0
    assert state["_retrieval_attempts"] == 1, "Should not have retried"
    assert state["_retrieval_audit"]["outcome"] == "zero_results"
    assert any("zero_results" in w or "Zero results" in w for w in state.get("_warnings", []))


# ---------------------------------------------------------------------------
# Test 3: hard floor not met after retry
# ---------------------------------------------------------------------------


def test_hard_floor_not_met(search) -> None:
    """All queries (primary + alternate) return scores below RETRIEVAL_HARD_FLOOR.
    Expect: retry fires (confidence < threshold), but max_score never clears the
    hard floor → outcome 'hard_floor_not_met', chunks empty.
    """
    # Score just below the hard floor so results exist but are too weak
    weak_score = config.RETRIEVAL_HARD_FLOOR - 0.05
    assert weak_score > 0, "Weak score must be positive to produce non-empty results"

    state = fakes.state()
    search(_make_mock(score=weak_score))
    state = retrieval_agent.run(state)

    assert state["_retrieved_chunks"] == [], "Chunks should be empty (hard floor not met)"
    assert state["_retrieval_attempts"] == 2, "Retry should have fired (low confidence)"
    assert state["_retrieval_audit"]["outcome"] == "hard_floor_not_met"
    assert state["_retrieval_score"] < config.RETRIEVAL_HARD_FLOOR


# ---------------------------------------------------------------------------
# Test 4: happy path — primary scores above threshold, single pass
# ---------------------------------------------------------------------------


def test_ok_no_retry(search) -> None:
    """Primary queries return scores above CONFIDENCE_THRESHOLD.
    Expect: single pass (attempts == 1), chunks populated, outcome 'ok'.
    """
    state = fakes.state()
    search(_make_mock(score=0.85))
    state = retrieval_agent.run(state)

    assert state["_retrieval_attempts"] == 1, "Should not have retried"
    assert len(state["_retrieved_chunks"]) > 0
    assert state["_retrieval_audit"]["outcome"] == "ok"


# ---------------------------------------------------------------------------
# Test 5: per-dimension confidence_floor suppresses retry
# ---------------------------------------------------------------------------


def test_per_dimension_confidence_floor(search) -> None:
    """Dimension overrides confidence_floor=0.50. Primary queries return 0.60,
    which is below the global threshold (0.75) but above the override (0.50).
    Expect: no retry (attempts == 1).
    """
    state = fakes.state()
    dim = state["dimensions"][0]

    # Inject a lower per-dimension floor
    patched_dim = copy.deepcopy(dim)
    patched_dim["confidence_floor"] = 0.50
    state["dimensions"][0] = patched_dim

    search(_make_mock(score=0.60))
    state = retrieval_agent.run(state)

    assert state["_retrieval_attempts"] == 1, (
        "Retry should be suppressed because 0.60 > confidence_floor 0.50"
    )
    assert len(state["_retrieved_chunks"]) > 0
    assert state["_retrieval_audit"]["outcome"] == "ok"


# ---------------------------------------------------------------------------
# Test 6: audits accumulate across dimensions instead of overwriting
# ---------------------------------------------------------------------------


def test_audit_accumulates_across_dimensions(search) -> None:
    """Run every dimension through `run()` the way the graph loop does.
    Expect: `_retrieval_audits` holds one entry per dimension, while
    `_retrieval_audit` still reflects only the dimension just processed.
    """
    state = fakes.state()
    dimension_ids = [d["dimension_id"] for d in state["dimensions"]]

    search(_make_mock(score=0.85))
    for i in range(len(dimension_ids)):
        state["current_dim_index"] = i
        state = retrieval_agent.run(state)

    audits = state.get("_retrieval_audits", {})
    assert set(audits) == set(dimension_ids), (
        f"Expected an audit per dimension {dimension_ids}, got {sorted(audits)}"
    )
    assert all(a["outcome"] == "ok" for a in audits.values())
    # The single-dimension scratch field still tracks the most recent dimension.
    assert state["_retrieval_audit"] is audits[dimension_ids[-1]]


# ---------------------------------------------------------------------------
# Test 7: a failed search is reported as a failure, not as "nothing found"
# ---------------------------------------------------------------------------


def _failing_for(failing_queries, score: float = 0.85):
    """A mock whose search raises for the given queries and works for the rest."""
    working = _make_mock(score=score)

    def mock_query_index(query, top_k=None, section_types=None, namespace=""):
        if query in failing_queries:
            raise ConnectionError("pinecone unreachable")
        return working(query, top_k, section_types, namespace)

    return mock_query_index


def test_one_failed_query_is_recorded_and_warned(search) -> None:
    state = fakes.state()
    dim = state["dimensions"][0]
    bad = dim["retrieval_queries"][0]

    search(_failing_for({bad}))
    state = retrieval_agent.run(state)

    audit = state["_retrieval_audit"]
    assert len(state["_retrieved_chunks"]) > 0, "The other queries still supply evidence"
    assert audit["outcome"] == "ok"
    assert audit["failed_queries"] == [bad]
    assert audit["per_query"][bad]["error"] == "ConnectionError: pinecone unreachable"
    others = [s for q, s in audit["per_query"].items() if q != bad]
    assert others and all("error" not in s for s in others)
    assert any("pinecone unreachable" in w for w in state["_warnings"])


def test_all_queries_failing_does_not_blame_the_namespace(search) -> None:
    state = fakes.state()
    queries = state["dimensions"][0]["retrieval_queries"]

    search(_failing_for(set(queries)))
    state = retrieval_agent.run(state)

    assert state["_retrieved_chunks"] == []
    assert state["_retrieval_audit"]["outcome"] == "retrieval_error"
    assert state["_retrieval_audit"]["failed_queries"] == queries
    assert any("searches failed" in w for w in state["_warnings"])
    assert not any("Zero results" in w for w in state["_warnings"])


def test_failed_alternate_query_is_recorded(search) -> None:
    state = fakes.state()
    alternates = state["dimensions"][0]["alternate_queries"]

    search(_failing_for({alternates[0]}, score=0.50))
    state = retrieval_agent.run(state)

    assert state["_retrieval_attempts"] == 2, "Low scores should trigger the alternate queries"
    assert state["_retrieval_audit"]["failed_queries"] == [alternates[0]]
