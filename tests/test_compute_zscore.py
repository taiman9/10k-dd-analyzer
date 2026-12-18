"""Tests for the D1 label script, on invented figures and without network calls.

A wrong label is worse than a missing one, so most of these check that the
script stops: it must not borrow figures from another filing, guess a missing
input, or rate figures that disagree with each other.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import httpx
import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src import config
from src.evaluation import compute_zscore as zs

ACCESSION = "0001234567-24-000001"
LATER = "0001234567-25-000001"
M = 1_000_000
PRETAX = zs._PRETAX_TAGS[0]
NCI_EQUITY = zs._EQUITY_WITH_NCI

# In millions.  Z″ = 6.56(.2) + 3.26(.1) + 6.72(.1) + 1.05(.4/.6) = 3.01
BASE = {
    "AssetsCurrent": 500,
    "LiabilitiesCurrent": 300,
    "Assets": 1000,
    "RetainedEarningsAccumulatedDeficit": 100,
    "StockholdersEquity": 400,
    "Liabilities": 600,
    "LiabilitiesAndStockholdersEquity": 1000,
    "OperatingIncomeLoss": 100,
}
YEARLY = {
    "OperatingIncomeLoss",
    "InterestExpense",
    "IncomeTaxExpenseBenefit",
    "ProfitLoss",
    "NetIncomeLoss",
    *zs._PRETAX_TAGS,
}


def _fact(tag: str, value: float, accession: str = ACCESSION, **overrides) -> dict:
    fact = {
        "end": "2023-12-31",
        "val": int(value * M),
        "accn": accession,
        "form": "10-K",
        "filed": "2024-02-15",
    }
    if tag in YEARLY:
        fact["start"] = "2023-01-01"
    return {**fact, **overrides}


def _facts(values: dict[str, float]) -> dict:
    tags = {t: {"units": {"USD": [_fact(t, v)]}} for t, v in values.items()}
    return {"entityName": "Sample Corp", "facts": {"us-gaap": tags}}


def _add(facts: dict, tag: str, fact: dict) -> None:
    tags = facts["facts"]["us-gaap"]
    tags.setdefault(tag, {"units": {"USD": []}})["units"]["USD"].append(fact)


def _without(*tags: str) -> dict[str, float]:
    return {t: v for t, v in BASE.items() if t not in tags}


def _compute(facts: dict) -> zs.ZScore:
    return zs.compute("sample-20231231", facts, 1234567, ACCESSION)


# ---------------------------------------------------------------------------
# The score and its bands
# ---------------------------------------------------------------------------


def test_score_from_directly_tagged_inputs() -> None:
    result = _compute(_facts(BASE))
    assert result.problems == []
    assert result.z == pytest.approx(6.56 * 0.2 + 3.26 * 0.1 + 6.72 * 0.1 + 1.05 * 400 / 600)
    assert result.rating == "LOW"
    assert (result.fiscal_year_start, result.fiscal_year_end) == ("2023-01-01", "2023-12-31")


@pytest.mark.parametrize(
    ("z", "rating"),
    [(1.0999, "HIGH"), (1.10, "MEDIUM"), (2.60, "MEDIUM"), (2.6001, "LOW"), (-5.0, "HIGH")],
)
def test_band_edges(z: float, rating: str) -> None:
    assert zs.rating_for(z) == rating


def test_bands_match_the_rubric_the_agent_is_given() -> None:
    path = config.DATA_DIR / "dimensions" / "v1" / "d1_financial_health.json"
    rubric = json.loads(path.read_text(encoding="utf-8"))["rubric"]
    assert f"< {zs.DISTRESS_BELOW:.2f}" in rubric["HIGH"]["threshold"]
    assert f"> {zs.SAFE_ABOVE:.2f}" in rubric["LOW"]["threshold"]


# ---------------------------------------------------------------------------
# Which facts count
# ---------------------------------------------------------------------------


def test_figures_from_a_later_filing_are_ignored() -> None:
    """Carvana tagged 2022 operating income only in its FY2024 10-K."""
    facts = _facts(
        _without("OperatingIncomeLoss")
        | {PRETAX: 70, "InterestExpense": 30, "IncomeTaxExpenseBenefit": 10, "ProfitLoss": 60}
    )
    _add(facts, "OperatingIncomeLoss", _fact("OperatingIncomeLoss", 999, accession=LATER))
    _add(facts, "Assets", _fact("Assets", 5000, accession=LATER))

    result = _compute(facts)
    assert result.inputs["ebit"].value == 100 * M
    assert result.inputs["assets"].value == 1000 * M


def test_prior_year_and_quarterly_figures_are_ignored() -> None:
    facts = _facts(BASE)
    _add(facts, "Assets", _fact("Assets", 800, end="2022-12-31"))
    _add(
        facts,
        "OperatingIncomeLoss",
        _fact("OperatingIncomeLoss", 80, start="2022-01-01", end="2022-12-31"),
    )
    _add(facts, "OperatingIncomeLoss", _fact("OperatingIncomeLoss", 20, start="2023-10-01"))

    result = _compute(facts)
    assert result.inputs["assets"].value == 1000 * M
    assert result.inputs["ebit"].value == 100 * M


def test_conflicting_values_stop_the_label() -> None:
    facts = _facts(BASE)
    _add(facts, "AssetsCurrent", _fact("AssetsCurrent", 510))
    result = _compute(facts)
    assert result.rating is None
    assert "several values" in result.problems[0]


def test_filing_without_us_gaap_data_stops_the_label() -> None:
    result = _compute({"entityName": "IFRS Co", "facts": {"ifrs-full": {}}})
    assert result.rating is None
    assert "IFRS" in result.problems[0]


# ---------------------------------------------------------------------------
# Fallbacks
# ---------------------------------------------------------------------------


def test_equity_includes_noncontrolling_interests() -> None:
    facts = _facts(BASE | {"StockholdersEquity": 350, NCI_EQUITY: 400, "MinorityInterest": 50})
    result = _compute(facts)
    assert result.inputs["equity"].value == 400 * M
    assert result.rating is not None


def test_noncontrolling_interests_without_a_total_stop_the_label() -> None:
    result = _compute(_facts(_without("Liabilities") | {"MinorityInterest": 50}))
    assert result.rating is None
    assert any("noncontrolling" in p for p in result.problems)


def test_liabilities_derived_when_not_tagged() -> None:
    result = _compute(_facts(_without("Liabilities")))
    assert result.inputs["liabilities"].value == 600 * M
    assert "−" in result.inputs["liabilities"].source
    # The identity it was derived from must not be listed as evidence for it.
    assert not any("liabilities + equity" in c for c in result.checks)


@pytest.mark.parametrize("interest", [30, -30])
def test_ebit_fallback_adds_interest_back_by_size(interest: int) -> None:
    result = _compute(
        _facts(
            _without("OperatingIncomeLoss")
            | {
                PRETAX: -70,
                "InterestExpense": interest,
                "IncomeTaxExpenseBenefit": 1,
                "ProfitLoss": -71,
            }
        )
    )
    assert result.inputs["ebit"].value == -40 * M
    assert result.rating is not None


def test_ebit_without_an_interest_tag_is_left_to_a_person() -> None:
    result = _compute(_facts(_without("OperatingIncomeLoss") | {PRETAX: 70}))
    assert result.rating is None
    assert any("no interest expense tag" in p for p in result.problems)


def test_wrong_pretax_figure_is_caught() -> None:
    result = _compute(
        _facts(
            _without("OperatingIncomeLoss")
            | {PRETAX: 70, "InterestExpense": 30, "IncomeTaxExpenseBenefit": 10, "ProfitLoss": 20}
        )
    )
    assert result.rating is None
    assert any("Figures do not agree" in p for p in result.problems)


# ---------------------------------------------------------------------------
# Missing or inconsistent figures
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "tag", ["AssetsCurrent", "LiabilitiesCurrent", "RetainedEarningsAccumulatedDeficit"]
)
def test_missing_input_gives_no_rating(tag: str) -> None:
    result = _compute(_facts(_without(tag)))
    assert result.z is None and result.rating is None
    assert any(tag in p for p in result.problems)


def test_balance_sheet_mismatch_gives_no_rating() -> None:
    result = _compute(_facts(BASE | {"Liabilities": 500}))
    assert result.rating is None
    assert any("Figures do not agree" in p for p in result.problems)


def test_rounding_difference_is_accepted() -> None:
    assert _compute(_facts(BASE | {"Liabilities": 601})).rating is not None


# ---------------------------------------------------------------------------
# SEC request
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("value", ["", "Your Name you@example.com", "no contact given"])
def test_no_request_without_a_contact(monkeypatch, value: str) -> None:
    monkeypatch.setattr(config, "SEC_USER_AGENT", value)
    monkeypatch.setattr(zs.httpx, "get", lambda *a, **k: pytest.fail("request was sent"))
    with pytest.raises(RuntimeError, match="SEC_USER_AGENT is not set"):
        zs.fetch_company_facts(1)


def test_temporary_failures_are_retried(monkeypatch) -> None:
    replies = [httpx.ConnectError("down"), httpx.Response(503), httpx.Response(200, json={"a": 1})]
    sent: list[dict] = []

    def get(url, headers, timeout):
        sent.append(headers)
        reply = replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        reply.request = httpx.Request("GET", url)
        return reply

    monkeypatch.setattr(config, "SEC_USER_AGENT", "Test Person test@example.org")
    monkeypatch.setattr(zs.httpx, "get", get)
    monkeypatch.setattr(zs.time, "sleep", lambda s: None)
    assert zs.fetch_company_facts(1) == {"a": 1}
    assert sent == [{"User-Agent": "Test Person test@example.org"}] * 3


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------


def test_worksheet_shows_sources_and_is_not_overwritten(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr(zs, "OUTPUT_DIR", tmp_path)
    monkeypatch.setattr(config, "SEC_USER_AGENT", "Test Person test@example.org")
    result = _compute(_facts(BASE))
    path = zs.write_outputs(result)
    text = path.read_text(encoding="utf-8")
    assert "**Rating:** LOW" in text and "`AssetsCurrent`" in text
    record = path.with_suffix(".json").read_text(encoding="utf-8")
    assert json.loads(record)["rating"] == "LOW"
    assert "test@example.org" not in text + record

    path.write_text("my entries", encoding="utf-8")
    with pytest.raises(FileExistsError):
        zs.write_outputs(result)
    assert path.read_text(encoding="utf-8") == "my entries"


def test_worksheet_without_a_rating_says_why() -> None:
    text = zs.render_worksheet(_compute(_facts(_without("AssetsCurrent"))))
    assert "**No rating.**" in text and "AssetsCurrent" in text
    assert "**Rating:**" not in text


def test_label_script_has_no_model_path() -> None:
    source = Path(zs.__file__).read_text(encoding="utf-8").lower()
    for forbidden in ("genai", "anthropic", "openai", "langchain", "src.agents", "model_readings"):
        assert forbidden not in source, f"the label script references {forbidden}"
