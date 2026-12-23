"""Test data shared across test modules: dimension specs, chunks, model answers, state.

Plain functions, imported explicitly (`from tests.fakes import chunk`), so a
reader can see where each one comes from.  Fixtures live in conftest.py.
"""

from __future__ import annotations

import json

from src.agents import analysis_agent
from src.agents.document_agent import load_dimensions
from src.graph.build import _new_state
from src.state import DDState

SHOPIFY = "Shopify"
SHOPIFY_FILING = "data/filings/shop-20251231.pdf"


def dimension(**overrides) -> dict:
    """A minimal dimension spec; overrides replace individual fields."""
    dim = {
        "dimension_id": "test_dimension",
        "name": "Test Dimension",
        "retrieval_queries": ["q"],
        "alternate_queries": [],
        "rubric": {},
        "prompt_template": {
            "system": "sys",
            "user_template": "Evaluate {company_name}.\n{retrieved_chunks}",
        },
        "target_sections": [],
    }
    dim.update(overrides)
    return dim


def chunk(
    text: str = "some evidence",
    score: float = 0.8,
    chunk_id: str = "test-20991231_chunk_7",
    page: int = 12,
) -> dict:
    """A retrieved chunk as the Retrieval Agent hands it to the Analysis Agent."""
    return {
        "id": chunk_id,
        "text": text,
        "score": score,
        "headings": ["Item 7"],
        "source_page": page,
    }


def payload(verdict: str = "HIGH", evidence=(), flags=(), **extra) -> str:
    """A model answer in the output schema's JSON shape."""
    return json.dumps(
        {
            "verdict": verdict,
            "reasoning": "r",
            "evidence": list(evidence),
            "flags": list(flags),
            **extra,
        }
    )


def analyze(dim: dict, chunks=(), score: float = 0.0) -> dict:
    """Run the Analysis Agent on one dimension for a made-up company."""
    return analysis_agent.analyze_dimension(
        dimension=dim,
        company_name="TestCo",
        retrieved_chunks=list(chunks),
        retrieval_score=score,
        retrieval_attempts=1,
    )


def state(
    company_name: str = SHOPIFY, filing_path: str = SHOPIFY_FILING, *, with_dimensions: bool = True
) -> DDState:
    """A fresh pipeline state, with the shipped dimensions loaded unless told otherwise.

    The Retrieval Agent expects the dimensions the Document Agent would have
    loaded; the Document Agent itself starts from an empty list.
    """
    new = _new_state(company_name, filing_path)
    if with_dimensions:
        new["dimensions"] = load_dimensions()
    return new
