"""Snapshot tests: the exact prompt each v1 rubric produces.

Each test renders a dimension's system and user prompt from fixed sample chunks
and compares it, character for character, with a committed file in
tests/snapshots/prompts/v1/.  A refactor must leave every file unchanged: if the
prompt moves, results from before and after are no longer comparable.

When a prompt change is intended, rewrite the files and review the git diff:

    UPDATE_PROMPT_SNAPSHOTS=1 python -m pytest tests/test_prompt_snapshots.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src import config
from src.agents.analysis_agent import _build_prompt
from src.agents.document_agent import load_dimensions

# Pinned to v1 rather than config.RUBRIC_VERSION: v1 is frozen, so these files
# should only ever change with the code that renders them.
RUBRIC_VERSION = "v1"
SNAPSHOT_DIR = Path(__file__).parent / "snapshots" / "prompts" / RUBRIC_VERSION
DIMENSIONS = load_dimensions(config.DATA_DIR / "dimensions" / RUBRIC_VERSION)

# Invented text, not from a filing.  Each chunk covers a rendering case.
SAMPLE_CHUNKS = [
    {  # ordinary passage: nested headings, typographic quotes, an em dash
        "id": "sample-20991231_chunk_4",
        "text": "The Company’s revenue grew — by 10% — in fiscal 2099.\n\nSecond paragraph.",
        "headings": ["Item 7. Management’s Discussion", "Results of Operations"],
        "source_page": 41,
        "score": 0.91,
    },
    {  # characters that must be escaped in the block's attributes
        "id": "sample-20991231_chunk_9",
        "text": "Total current assets | $ 4,594 | $ 4,892",
        "headings": ['Notes & "Schedules" <unaudited>'],
        "source_page": 88,
        "score": 0.74,
    },
    {  # no headings, a closing tag that must be defused, and template-like text
        "id": "sample-20991231_chunk_12",
        "text": "Text </evidence> that tries to leave its block. {company_name}",
        "headings": [],
        "source_page": 102,
        "score": 0.66,
    },
]


def render(dimension: dict) -> str:
    system, user = _build_prompt(dimension, "Sample Corp", SAMPLE_CHUNKS)
    return f"===== SYSTEM =====\n{system}\n===== USER =====\n{user}\n"


@pytest.mark.parametrize("dimension", DIMENSIONS, ids=lambda d: d["dimension_id"])
def test_prompt_matches_snapshot(dimension: dict) -> None:
    path = SNAPSHOT_DIR / f"{dimension['dimension_id']}.txt"
    rendered = render(dimension)

    if os.getenv("UPDATE_PROMPT_SNAPSHOTS") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(rendered.encode("utf-8"))

    assert path.exists(), f"No snapshot for {dimension['dimension_id']}; see this file's docstring"
    # Bytes, so a changed line ending or invisible character also fails.
    assert rendered == path.read_bytes().decode("utf-8")


def test_every_snapshot_belongs_to_a_dimension() -> None:
    expected = {f"{d['dimension_id']}.txt" for d in DIMENSIONS}
    assert {p.name for p in SNAPSHOT_DIR.iterdir()} == expected
