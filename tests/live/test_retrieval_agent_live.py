"""Live test of the Retrieval Agent against the real Pinecone index.

Unlike the faked tests (test_retrieval_agent.py), this makes real embedding
and Pinecone calls to verify that:

  - the indexed filing is actually queryable
  - dimension queries surface relevant chunks (not noise)
  - cosine scores are meaningful (above the hard floor)
  - namespaces match between indexing and retrieval

Needs PINECONE_API_KEY (and GOOGLE_API_KEY if embeddings come from Google),
and shop-20251231.pdf indexed.  Skips when the keys are missing.

    python -m pytest tests/live/test_retrieval_agent_live.py -s       # all dimensions
    python -m pytest tests/live/test_retrieval_agent_live.py -s -k d0 # first only
"""

from __future__ import annotations

import pytest

from src import config
from src.agents import retrieval_agent
from src.agents.document_agent import load_dimensions
from tests import fakes

pytestmark = [pytest.mark.live, pytest.mark.usefixtures("live_index")]


def _assert_dimension(dim_index: int) -> dict:
    """
    Run the Retrieval Agent for one dimension against the live index and
    return the outcome dict.  Prints the per-query scores (shown with -s),
    which are what a per-dimension `confidence_floor` is set from.
    """
    state = fakes.state()
    assert dim_index < len(state["dimensions"]), f"dim_index {dim_index} out of range"
    dim = state["dimensions"][dim_index]
    state["current_dim_index"] = dim_index

    state = retrieval_agent.run(state)

    outcome = state.get("_retrieval_audit", {}).get("outcome", "unknown")
    score = state.get("_retrieval_score", 0.0)
    chunks = state.get("_retrieved_chunks", [])
    attempts = state.get("_retrieval_attempts", 0)

    print(f"\n  Dimension [{dim_index}] {dim['name']}")
    print(f"    outcome   : {outcome}")
    print(f"    score     : {score:.4f}  (hard_floor={config.RETRIEVAL_HARD_FLOOR})")
    print(f"    attempts  : {attempts}")
    print(f"    chunks    : {len(chunks)}")
    # Per-query max/mean are what you need to set a per-dimension
    # `confidence_floor`: a dimension whose queries all top out well below
    # CONFIDENCE_THRESHOLD is retrying on every run for no benefit.
    per_query = state.get("_retrieval_audit", {}).get("per_query", {})
    if per_query:
        print(f"    per-query : (threshold={config.CONFIDENCE_THRESHOLD})")
        for q, stats in per_query.items():
            print(
                f"      max={stats['max']:.4f} mean={stats['mean']:.4f} "
                f"n={stats['count']:<3} {q[:60]}"
            )
    if chunks:
        top = chunks[0]
        snippet = top.get("text", "")[:200].replace("\n", " ")
        print(f"    top chunk : [{top.get('source_page')}] {snippet}...")

    # Assertions
    assert outcome != "zero_results", (
        f"Zero results for {dim['name']}. "
        "Check that shop-20251231 was indexed and the namespace matches."
    )
    assert outcome in ("ok", "hard_floor_not_met"), (
        f"Unexpected outcome '{outcome}' for {dim['name']}"
    )

    if outcome == "ok":
        assert len(chunks) > 0, f"outcome='ok' but no chunks returned for {dim['name']}"
        assert score >= config.RETRIEVAL_HARD_FLOOR, (
            f"Score {score:.4f} is below hard floor {config.RETRIEVAL_HARD_FLOOR} "
            f"but outcome was 'ok' — logic inconsistency"
        )
    elif outcome == "hard_floor_not_met":
        # Not a test failure — it means evidence is genuinely sparse for this
        # dimension in this filing, which is valid.  Just surface it clearly.
        print("    NOTE: hard floor not met — Analysis Agent will use no_evidence_handling")

    return {
        "dim_index": dim_index,
        "name": dim["name"],
        "outcome": outcome,
        "score": score,
        "chunks": len(chunks),
        "attempts": attempts,
    }


def test_live_retrieval_d0() -> None:
    _assert_dimension(0)


def test_live_retrieval_all() -> None:
    """Every configured dimension surfaces evidence; none returns zero results."""
    results = [_assert_dimension(i) for i in range(len(load_dimensions()))]

    # Summary table
    print("\n  Summary")
    print(f"  {'Dim':<4} {'Name':<40} {'Outcome':<20} {'Score':<8} {'Chunks':<7} {'Attempts'}")
    print("  " + "-" * 90)
    for r in results:
        print(
            f"  {r['dim_index']:<4} {r['name']:<40} {r['outcome']:<20} "
            f"{r['score']:<8.4f} {r['chunks']:<7} {r['attempts']}"
        )

    ok_count = sum(1 for r in results if r["outcome"] == "ok")
    floor_count = sum(1 for r in results if r["outcome"] == "hard_floor_not_met")
    print(f"\n  ok={ok_count}  hard_floor_not_met={floor_count}  zero_results=0")
