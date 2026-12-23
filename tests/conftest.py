"""Fixtures shared by every test module.

Test data builders are plain functions in tests/fakes.py.
"""

from __future__ import annotations

import pytest

from src import config


@pytest.fixture
def live_index() -> None:
    """Skip unless the credentials a live search needs are set.

    Checked before any Pinecone or embedding call, so a machine without keys
    reports a skip with the reason rather than a connection error.
    """
    missing = []
    if not config.PINECONE_API_KEY:
        missing.append("PINECONE_API_KEY")
    if config.EMBEDDING_PROVIDER == "google" and not config.GOOGLE_API_KEY:
        missing.append("GOOGLE_API_KEY")
    if missing:
        pytest.skip(f"missing: {missing}")
