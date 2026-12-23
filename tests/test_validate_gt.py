"""Tests for labels.json and its validator.

labels.json is the evaluation's ground truth.  These tests pin that it holds
exactly the 12 signed worksheet labels, that any drift between it and the
worksheets is caught, and that no agent code can read it.
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src import config
from src.evaluation import validate_gt as v


@pytest.fixture
def copy(tmp_path: Path) -> tuple[Path, Path]:
    """A copy of the worksheets and labels.json to tamper with."""
    root = tmp_path / "ground_truth"
    shutil.copytree(config.GROUND_TRUTH_DIR, root)
    return root, root / "labels.json"


def _labels(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _write(path: Path, doc: dict) -> None:
    path.write_text(json.dumps(doc), encoding="utf-8")


def test_committed_labels_are_valid() -> None:
    assert v.validate() == []


def test_twelve_labels_one_per_company_and_dimension() -> None:
    labels = _labels(v.LABELS_PATH)["labels"]
    assert len(labels) == v.EXPECTED_COUNT == 12
    assert {(x["company"], x["dimension_id"]) for x in labels} == {
        (c, d) for c in v.COMPANIES for d in v.DIMENSIONS
    }


def test_only_d3_is_experimental() -> None:
    labels = _labels(v.LABELS_PATH)["labels"]
    assert {x["dimension_id"] for x in labels if x["experimental"]} == {
        "d3_legal_regulatory_exposure"
    }


def test_every_label_records_its_provenance() -> None:
    for x in _labels(v.LABELS_PATH)["labels"]:
        p = x["provenance"]
        assert p["reviewed_by"] and p["reviewed_on"]
        if x["dimension_id"] == "d1_financial_health":
            assert p["method"] == "xbrl_computed_human_checked" and p["drafted_by"] is None
        else:
            assert p["method"] in {"model_drafted_human_reviewed", "human_read"}


def test_edited_label_is_caught(copy) -> None:
    root, path = copy
    doc = _labels(path)
    doc["labels"][1]["rating"] = "HIGH" if doc["labels"][1]["rating"] != "HIGH" else "LOW"
    _write(path, doc)
    assert any("rating" in p for p in v.validate(path, root))


def test_edited_worksheet_is_caught(copy) -> None:
    root, path = copy
    sheet = root / "d5_worksheets" / "shopify.md"
    sheet.write_text(
        sheet.read_text(encoding="utf-8").replace("**Rating:** LOW", "**Rating:** MEDIUM")
    )
    problems = v.validate(path, root)
    assert any("changed since labels.json was built" in p for p in problems)
    assert any("rating" in p and "differs" in p for p in problems)


def test_unsigned_worksheet_is_caught(copy) -> None:
    root, path = copy
    sheet = root / "d2_worksheets" / "carvana.md"
    text = sheet.read_text(encoding="utf-8")
    start = text.index("- **Labeled by / date:**")
    end = text.index("\n", start)
    sheet.write_text(text[:start] + "- **Labeled by / date:** " + text[end:], encoding="utf-8")
    assert any("unsigned" in p for p in v.validate(path, root))


def test_missing_or_extra_label_is_caught(copy) -> None:
    root, path = copy
    doc = _labels(path)
    doc["labels"] = doc["labels"][:-1]
    _write(path, doc)
    problems = v.validate(path, root)
    assert any("expected 12 labels" in p for p in problems)
    assert any("missing label" in p for p in problems)


def test_d1_rating_must_match_its_z_band(copy) -> None:
    root, path = copy
    doc = _labels(path)
    d1 = next(x for x in doc["labels"] if x["id"] == "shopify__d1_financial_health")
    d1["evidence"]["z_double_prime"] = 0.5
    _write(path, doc)
    assert any("Z″ band" in p for p in v.validate(path, root))


def test_build_refuses_to_overwrite(copy) -> None:
    root, path = copy
    before = path.read_text(encoding="utf-8")
    with pytest.raises(FileExistsError):
        v.build(path, root=root)
    assert path.read_text(encoding="utf-8") == before


def test_provenance_parsing() -> None:
    drafted = v.parse_provenance(
        "Drafted by Claude Code (`claude-opus-5-5`), 2026-12-23. Reviewed and confirmed by: "
        "A Person, 2026-12-24 (signed by Claude Code at their instruction)",
        "d5_internal_controls",
    )
    assert drafted["method"] == "model_drafted_human_reviewed" and drafted["signed_by_proxy"]
    assert drafted["reviewed_by"] == "A Person" and drafted["reviewed_on"] == "2026-12-24"
    human = v.parse_provenance("A Person, 2026-12-18", "d2_going_concern")
    assert human["method"] == "human_read" and human["drafted_by"] is None
    for unsigned in (
        None,
        "",
        "[your name], [date]",
        "Drafted by X (`m`), 2026-01-01. Reviewed and confirmed by: [your name], [date]",
    ):
        with pytest.raises(ValueError):
            v.parse_provenance(unsigned, "d2_going_concern")


def test_majority_baselines() -> None:
    labels = [{"dimension_id": "d2_going_concern", "rating": r} for r in ("LOW", "LOW", "LOW")] + [
        {"dimension_id": "d3_legal_regulatory_exposure", "rating": r}
        for r in ("HIGH", "MEDIUM", "LOW")
    ]
    b = v.majority_baselines(labels)
    assert b["d2_going_concern"]["accuracy"] == 1.0 and b["d2_going_concern"]["majority"] == ["LOW"]
    assert b["d3_legal_regulatory_exposure"]["accuracy"] == pytest.approx(1 / 3)
    assert b["d3_legal_regulatory_exposure"]["majority"] == ["HIGH", "LOW", "MEDIUM"]


def test_no_agent_code_reads_the_labels() -> None:
    """labels.json is evaluator-only; the agent must have no path to it."""
    for folder in ("agents", "graph", "indexing"):
        for source in (PROJECT_ROOT / "src" / folder).rglob("*.py"):
            text = source.read_text(encoding="utf-8")
            for forbidden in ("labels.json", "ground_truth", "GROUND_TRUTH_DIR", "validate_gt"):
                assert forbidden not in text, f"{source} references {forbidden}"
