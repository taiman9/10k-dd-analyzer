"""End-to-end test of the compiled LangGraph pipeline, offline.

The Pinecone index check, retrieval and the model call are faked, so the whole
graph (document_agent -> retrieval_agent -> analysis_agent loop -> build_report)
runs without API calls or credentials.
"""

from __future__ import annotations

import pytest

from src import config
from src.agents import analysis_agent, document_agent, retrieval_agent
from src.agents.document_agent import load_dimensions
from src.graph.build import build_graph
from tests import fakes


def _mock_query_index(
    query: str, top_k: int | None = None, section_types=None, namespace: str = ""
):
    if top_k is None:
        top_k = 5
    return [
        {
            "id": f"{namespace}_chunk_{i}",
            "text": "mock evidence text",
            "score": 0.85,
            "headings": ["Item 7"],
            "source_document": namespace,
            "source_page": i + 1,
        }
        for i in range(min(3, top_k))
    ]


def _mock_call_model(system_prompt, user_prompt, output_schema, dimension_id):
    return analysis_agent.ModelReply(
        text=(
            '{"verdict": "LOW", "reasoning": "mock", "flags": [], '
            '"evidence": [{"evidence_id": "E1", "source_passage": "mock evidence text"}]}'
        ),
        stop_reason="end_turn",
        model="mock-model",
        usage={"input_tokens": 10, "output_tokens": 5},
    )


def _failing_call_model(system_prompt, user_prompt, output_schema, dimension_id):
    raise RuntimeError("503 model overloaded")


@pytest.fixture
def mocked(monkeypatch):
    """Install the fakes; `mocked(fail=True)` makes every model call fail."""

    def install(fail: bool = False) -> None:
        monkeypatch.setattr(retrieval_agent, "query_index", _mock_query_index)
        monkeypatch.setattr(
            analysis_agent, "_call_model", _failing_call_model if fail else _mock_call_model
        )
        monkeypatch.setattr(document_agent, "_check_index", lambda namespace: 352)
        monkeypatch.setattr(document_agent, "_check_settings", lambda: None)
        monkeypatch.setattr(config, "LLM_RETRY_BASE_SECONDS", 0.0)

    return install


def _run_graph() -> dict:
    state = fakes.state(with_dimensions=False)
    return build_graph().invoke(state, config={"recursion_limit": 50})


def test_graph_runs_all_dimensions_and_builds_report(mocked) -> None:
    mocked()
    final_state = _run_graph()

    dim_count = len(final_state["dimensions"])
    assert dim_count > 0, "No dimensions loaded"
    assert final_state["current_dim_index"] == dim_count, "Loop should consume every dimension"
    assert len(final_state["verdicts"]) == dim_count, "Should produce one verdict per dimension"
    assert len(final_state["retrieval_attempts"]) == dim_count
    assert len(final_state["confidence_scores"]) == dim_count

    report = final_state["report"]
    assert report["dimension_count"] == dim_count
    # Every report names the rubric version it was judged against.
    assert report["rubric_version"] == config.RUBRIC_VERSION
    assert set(report["ratings"].keys()) == {d["dimension_id"] for d in final_state["dimensions"]}
    assert all(rating in {"LOW", "MEDIUM", "HIGH"} for rating in report["ratings"].values())

    # The report says which index and configuration produced it.
    assert report["namespace"] == "shop-20251231"
    assert report["indexed_chunk_count"] == 352
    assert report["model"] == config.LLM_MODEL
    assert len(report["rubric_hash"]) == 12
    assert report["usage_total"] == {"input_tokens": 10 * dim_count, "output_tokens": 5 * dim_count}
    # Each verdict records the chunks it was shown, in prompt order.
    for v in final_state["verdicts"]:
        assert v["retrieved_chunk_ids"][0].startswith("shop-20251231_chunk_")

    # A healthy run carries no degraded dimensions and is marked trustworthy.
    assert report["degraded_dimensions"] == {}, report["degraded_dimensions"]
    assert report["trustworthy"] is True


def test_degraded_run_is_reported_as_untrustworthy(mocked) -> None:
    """Every dimension fails at the model call.

    Without flag reporting this produces four MEDIUM verdicts that look exactly
    like real analysis — the failure mode the report must make visible.
    """
    mocked(fail=True)
    final_state = _run_graph()

    report = final_state["report"]
    dim_count = len(final_state["dimensions"])

    # Ratings alone are indistinguishable from a healthy run...
    assert all(r == "MEDIUM" for r in report["ratings"].values())
    # ...so the report must say so explicitly.
    assert report["trustworthy"] is False, "A fully failed run must not be marked trustworthy"
    assert len(report["degraded_dimensions"]) == dim_count, report["degraded_dimensions"]
    assert all("analysis_error" in f for f in report["degraded_dimensions"].values())


def test_failed_search_makes_only_its_dimension_untrustworthy(mocked, monkeypatch) -> None:
    """One query of one dimension fails; the model still answers from the rest."""
    dimension = load_dimensions()[1]
    bad_query = dimension["retrieval_queries"][0]

    def flaky_query_index(query, top_k=None, section_types=None, namespace=""):
        if query == bad_query:
            raise ConnectionError("pinecone unreachable")
        return _mock_query_index(query, top_k, section_types, namespace)

    mocked()
    monkeypatch.setattr(retrieval_agent, "query_index", flaky_query_index)
    final_state = _run_graph()

    report = final_state["report"]
    assert report["degraded_dimensions"] == {dimension["dimension_id"]: ["retrieval_error"]}
    assert report["trustworthy"] is False
    assert any("pinecone unreachable" in w for w in report["warnings"])
