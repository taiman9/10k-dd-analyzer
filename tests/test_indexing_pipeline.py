"""Offline checks for the indexing pipeline's bookkeeping.

Parsing, chunking and Pinecone are replaced with fakes.  What is checked is
the contract the rest of the project relies on:

  - the processed-chunk file holds exactly the chunks that were upserted
  - the namespace is cleared before the upsert, so no stale vectors survive
  - a failure never leaves an index that looks complete but is not
  - a namespace whose vector count differs from the chunk count is flagged
  - the command exits non-zero unless every filing was indexed completely
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pytest

from src import config
from src.agents import document_agent
from src.indexing import run_pipeline


def _chunks(n: int) -> list[dict]:
    return [
        {
            "text": f"chunk text number {i} " * 20,
            "headings": [f"Heading {i}"],
            "source_page": i + 1,
            "source_document": "fake-20991231",
            "label": "text",
        }
        for i in range(n)
    ]


@pytest.fixture
def fake_pipeline(tmp_path, monkeypatch):
    calls: list[tuple] = []
    state = {"index_count": None}

    monkeypatch.setattr(config, "PARSED_DIR", tmp_path)
    monkeypatch.setattr(run_pipeline, "parse_pdf", lambda path, write_outputs=False: object())
    monkeypatch.setattr(run_pipeline, "chunk_document", lambda doc, source_document: _chunks(5))
    monkeypatch.setattr(run_pipeline, "post_process", lambda chunks, min_chars: chunks)

    def fake_clear(namespace):
        calls.append(("clear", namespace, (tmp_path / "fake-20991231_processed.json").exists()))

    def fake_upsert(chunks, namespace=""):
        calls.append(("upsert", namespace, [c["text"] for c in chunks]))
        return len(chunks)

    def fake_wait(namespace, expected, timeout_seconds=90.0):
        return expected if state["index_count"] is None else state["index_count"]

    monkeypatch.setattr(run_pipeline, "clear_namespace", fake_clear)
    monkeypatch.setattr(run_pipeline, "upsert_chunks", fake_upsert)
    monkeypatch.setattr(run_pipeline, "wait_for_vector_count", fake_wait)

    pdf = tmp_path / "fake-20991231.pdf"
    pdf.write_bytes(b"%PDF-1.4")
    return pdf, calls, state


def test_processed_file_matches_upserted_chunks(fake_pipeline) -> None:
    pdf, calls, _ = fake_pipeline
    rec = run_pipeline.run_for_filing(pdf)

    assert rec["status"] == "success", rec
    persisted = json.loads(Path(rec["processed_path"]).read_text(encoding="utf-8"))
    upserted_texts = next(c[2] for c in calls if c[0] == "upsert")
    assert [c["text"] for c in persisted] == upserted_texts
    assert rec["index_vector_count"] == 5


def test_namespace_cleared_before_persist_and_upsert(fake_pipeline) -> None:
    pdf, calls, _ = fake_pipeline
    run_pipeline.run_for_filing(pdf)

    order = [c[0] for c in calls]
    assert order == ["clear", "upsert"], order
    clear_call = calls[0]
    assert clear_call[1] == "fake-20991231"
    assert clear_call[2] is False, "chunk file must not be replaced until the clear succeeds"


def test_failed_clear_leaves_old_chunk_file(fake_pipeline, monkeypatch) -> None:
    """The old vectors are still there, so the file must still describe them."""
    pdf, calls, _ = fake_pipeline
    chunk_file = run_pipeline.processed_chunks_path(pdf.stem)
    chunk_file.write_text('["old"]', encoding="utf-8")

    def failing_clear(namespace):
        raise ConnectionError("pinecone unreachable")

    monkeypatch.setattr(run_pipeline, "clear_namespace", failing_clear)
    rec = run_pipeline.run_for_filing(pdf)

    assert (rec["status"], rec["failed_step"]) == ("failed", "clear_namespace")
    assert chunk_file.read_text(encoding="utf-8") == '["old"]'
    assert calls == [], "nothing may be upserted after a failed clear"


def test_failed_upsert_is_refused_by_the_document_agent(fake_pipeline, monkeypatch) -> None:
    """Two of five chunks uploaded: the run is logged as failed and cannot be analyzed."""
    pdf, _, _ = fake_pipeline

    def failing_upsert(chunks, namespace=""):
        raise ConnectionError("dropped after the first batch")

    monkeypatch.setattr(run_pipeline, "upsert_chunks", failing_upsert)
    rec = run_pipeline.run_for_filing(pdf)
    assert (rec["status"], rec["failed_step"]) == ("failed", "upsert")

    monkeypatch.setattr(document_agent, "namespace_vector_count", lambda namespace: 2)
    with pytest.raises(RuntimeError, match="holds 2 vectors .* lists 5 chunks"):
        document_agent._check_index(pdf.stem)


def test_index_count_mismatch_is_flagged(fake_pipeline) -> None:
    pdf, _, state = fake_pipeline
    state["index_count"] = 7  # e.g. stale vectors the clear did not remove
    rec = run_pipeline.run_for_filing(pdf)

    assert rec["status"] == "mismatch"
    assert rec["index_vector_count"] == 7


@pytest.mark.parametrize("all_filings", [False, True])
@pytest.mark.parametrize(("index_count", "exit_code"), [(None, 0), (3, 1)])
def test_command_exit_code(
    fake_pipeline, monkeypatch, tmp_path, all_filings, index_count, exit_code
) -> None:
    pdf, _, state = fake_pipeline
    state["index_count"] = index_count
    run_log = tmp_path / "run.jsonl"
    monkeypatch.setattr(config, "FILINGS_DIR", tmp_path)
    monkeypatch.setattr(config, "validate_config", lambda: [])
    monkeypatch.setattr(run_pipeline, "_create_run_log_file", lambda: run_log)
    monkeypatch.setattr(sys, "argv", ["run_pipeline"] + ([] if all_filings else [str(pdf)]))

    assert run_pipeline.main() == exit_code
    logged = [json.loads(line) for line in run_log.read_text(encoding="utf-8").splitlines()]
    assert [r["status"] for r in logged] == ["success" if exit_code == 0 else "mismatch"]
