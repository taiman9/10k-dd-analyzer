"""Tests for the Document Agent.

It must load every dimension config in order with its guidance fields, start
the pipeline state from zero, and stop the run before any dimension when the
settings are incomplete or the filing's index does not match its chunk file.
"""

from __future__ import annotations

import json

import pytest

from src import config
from src.agents import document_agent
from src.agents.document_agent import load_dimensions, run
from tests import fakes

REQUIRED_KEYS = {
    "dimension_id",
    "name",
    "retrieval_queries",
    "prompt_template",
    "target_sections",
    "rubric",
}

# All dimensions in this repo carry these optional guidance fields.
GUIDANCE_KEYS = {"mandatory_10k_items", "evidence_schema", "rubric_sources"}


@pytest.fixture
def index_stub(monkeypatch, tmp_path):
    """Stand in for the API keys, the Pinecone stats call and the processed-chunk file.

    Call it with the vector count Pinecone should report and the number of
    chunks the processed-chunk file lists; `chunks_on_file=None` means the
    filing has no processed-chunk file.
    """

    def install(count: int, chunks_on_file: int | None = None, namespace="shop-20251231"):
        if chunks_on_file is not None:
            chunk_file = tmp_path / f"{namespace}_processed.json"
            chunk_file.write_text(json.dumps([{}] * chunks_on_file), encoding="utf-8")
        monkeypatch.setattr(document_agent, "namespace_vector_count", lambda namespace: count)
        monkeypatch.setattr(config, "PARSED_DIR", tmp_path)
        monkeypatch.setattr(document_agent, "_check_settings", lambda: None)

    return install


def _empty_state(company_name: str = fakes.SHOPIFY, filing_path: str = fakes.SHOPIFY_FILING):
    return fakes.state(company_name, filing_path, with_dimensions=False)


def test_load_dimensions_preserves_required_and_guidance_fields() -> None:
    dimensions = load_dimensions()
    assert len(dimensions) > 0, "No dimensions loaded"
    for dim in dimensions:
        missing = (REQUIRED_KEYS | GUIDANCE_KEYS).difference(dim.keys())
        assert not missing, f"{dim.get('dimension_id')} missing keys: {sorted(missing)}"


def test_document_agent_initializes_state(index_stub) -> None:
    index_stub(352, chunks_on_file=352)
    state = run(_empty_state())

    assert state["current_dim_index"] == 0, "Document Agent should start at dimension 0"
    assert len(state["dimensions"]) > 0, "Document Agent should populate dimensions"
    assert state["verdicts"] == [], "Document Agent should reset verdicts"
    assert state["retrieval_attempts"] == [], "Document Agent should reset retrieval_attempts"
    assert state["confidence_scores"] == [], "Document Agent should reset confidence_scores"
    assert state.get("_retrieved_chunks") == []
    assert state.get("_retrieval_score") == 0.0
    assert state.get("_retrieval_attempts") == 1
    assert state.get("_warnings") == []
    assert state["namespace"] == "shop-20251231", "Namespace is the filing stem"
    assert state["indexed_chunk_count"] == 352


@pytest.mark.parametrize(
    ("model", "missing"),
    [
        ("gemini-3.8-flash", "GOOGLE_API_KEY"),
        ("claude-sonnet-5-5", "ANTHROPIC_API_KEY"),
        ("gemini-3.8-flash", "PINECONE_API_KEY"),
    ],
)
def test_missing_key_stops_the_run_before_any_network_call(monkeypatch, model, missing) -> None:
    def no_network(namespace):
        raise AssertionError("Pinecone must not be called before the settings check")

    monkeypatch.setattr(document_agent, "namespace_vector_count", no_network)
    monkeypatch.setattr(config, "EMBEDDING_PROVIDER", "local")
    monkeypatch.setattr(config, "LLM_MODEL", model)
    for key in ("GOOGLE_API_KEY", "ANTHROPIC_API_KEY", "PINECONE_API_KEY"):
        monkeypatch.setattr(config, key, "" if key == missing else "set")

    with pytest.raises(RuntimeError, match=f"{missing} is not set"):
        run(_empty_state())


def test_unindexed_filing_fails_before_any_dimension(index_stub) -> None:
    """An empty namespace must stop the run, not yield one zero-results verdict per dimension."""
    index_stub(0)
    with pytest.raises(RuntimeError, match="none-20991231"):
        run(_empty_state("Nobody", "data/filings/none-20991231.pdf"))


@pytest.mark.parametrize(
    ("count", "chunks_on_file", "message"),
    [
        (100, 352, "holds 100 vectors .* lists 352 chunks"),  # upload stopped partway
        (352, 340, "holds 352 vectors .* lists 340 chunks"),  # stale vectors left behind
        (352, None, "No processed-chunk file"),  # nothing to check the index against
    ],
)
def test_incomplete_index_stops_the_run(index_stub, count, chunks_on_file, message) -> None:
    index_stub(count, chunks_on_file=chunks_on_file)
    with pytest.raises(RuntimeError, match=message) as error:
        run(_empty_state())
    assert "src.indexing.run_pipeline data/filings/shop-20251231.pdf" in str(error.value)
