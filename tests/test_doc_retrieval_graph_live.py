"""Live test of the document_agent -> retrieval_agent handoff through LangGraph.

Runs only the document->retrieval part of the graph (no analysis_agent, no
model call) against the real Pinecone index, and checks that:

  - document_agent initialises state (dimensions loaded, indices reset)
  - the graph edge hands that state to retrieval_agent
  - retrieval_agent surfaces real chunks for dimension 0 from the live index

Needs the Pinecone and model API keys, and shop-20251231 indexed.  Skips when
the Pinecone keys are missing.

    python -m pytest tests/live/test_doc_retrieval_graph_live.py -s
"""

from __future__ import annotations

import pytest
from langgraph.graph import END, START, StateGraph
from langgraph.graph.state import CompiledStateGraph

from src import config
from src.agents import document_agent, retrieval_agent
from src.state import DDState
from tests import fakes

pytestmark = [pytest.mark.live, pytest.mark.usefixtures("live_index")]


def _build_document_retrieval_graph() -> CompiledStateGraph:
    """Partial graph: document_agent -> retrieval_agent -> END.

    Test-only scaffolding. Stops after retrieval (no analysis_agent / no LLM
    call) so the document->retrieval handoff can be verified through LangGraph
    in isolation. Retrieval runs for the dimension at current_dim_index
    (0 after document_agent initialises state).
    """
    graph = StateGraph(DDState)

    graph.add_node("document_agent", document_agent.run)
    graph.add_node("retrieval_agent", retrieval_agent.run)

    graph.add_edge(START, "document_agent")
    graph.add_edge("document_agent", "retrieval_agent")
    graph.add_edge("retrieval_agent", END)

    return graph.compile()


def test_doc_retrieval_graph_live() -> None:
    state = fakes.state(with_dimensions=False)
    final_state = _build_document_retrieval_graph().invoke(state)

    dimensions = final_state.get("dimensions", [])
    chunks = final_state.get("_retrieved_chunks", [])
    score = final_state.get("_retrieval_score", 0.0)
    outcome = final_state.get("_retrieval_audit", {}).get("outcome", "unknown")
    attempts = final_state.get("_retrieval_attempts", 0)

    print("=== Document -> Retrieval Graph Connection (live) ===")
    print(f"  dimensions loaded   : {len(dimensions)}")
    print(f"  current_dim_index   : {final_state.get('current_dim_index')}")
    print(f"  retrieval outcome   : {outcome}")
    print(f"  retrieval score     : {score:.4f}  (hard_floor={config.RETRIEVAL_HARD_FLOOR})")
    print(f"  retrieval attempts  : {attempts}")
    print(f"  chunks retrieved    : {len(chunks)}")
    if chunks:
        top = chunks[0]
        snippet = top.get("text", "")[:160].replace("\n", " ")
        print(f"  top chunk           : [{top.get('source_page')}] {snippet}...")

    # document_agent ran: dimensions populated, loop index initialised at 0
    assert len(dimensions) > 0, "document_agent did not populate dimensions"
    assert final_state.get("current_dim_index") == 0, (
        "current_dim_index should be 0 after document_agent"
    )

    # retrieval_agent ran on the handed-off state and produced real evidence
    assert outcome != "zero_results", (
        "Retrieval returned zero_results — namespace mismatch or filing not indexed"
    )
    assert outcome == "ok", f"Unexpected retrieval outcome '{outcome}'"
    assert len(chunks) > 0, "Retrieval produced no chunks for dimension 0"
    assert score >= config.RETRIEVAL_HARD_FLOOR, (
        f"Score {score:.4f} below hard floor {config.RETRIEVAL_HARD_FLOOR}"
    )
