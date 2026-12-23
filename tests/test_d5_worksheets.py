"""Tests for the D5 worksheet extractor.

The extractor must copy filing text, never judge it.  These tests pin what it
copies — Item 9A, the auditor's ICFR report, the no-attestation evidence and
the tagged pointer sentences — and check it has no path to a model.  The last
tests run against the real filings when they are present locally (the PDFs
are git-ignored).
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src import config
from src.evaluation import d5_worksheets as d5
from src.evaluation.d3_worksheets import join_pages

HEADING = "REPORT OF INDEPENDENT REGISTERED PUBLIC ACCOUNTING FIRM"

TOC = "TABLE OF CONTENTS\nItem 1A. Risk Factors 12\nItem 9A. Controls and Procedures 88\nItem 9B. Other Information 90"
RISK = "Item 1A. Risk Factors\nIf we fail to remediate a material weakness, investors may lose confidence.\nItem 1B. Unresolved Staff Comments\nNone."
ICFR_REPORT = "\n".join(
    [
        HEADING,
        "Opinion on Internal Control Over Financial Reporting",
        "In our opinion, because of the effect of the material weakness described below, Acme Holdings, Inc. has not maintained effective internal control over financial reporting as of December 31, 2024.",
        "/s/ AUDITOR LLP",
        "Springfield, Ohio",
        "March 1, 2025",
        "CONSOLIDATED BALANCE SHEETS",
        "Total assets 10",
    ]
)
ITEM9A = "\n".join(
    [
        "Item 9A. Controls and Procedures",
        "Our disclosure controls and procedures were not effective as of December 31, 2024.",
        "Management concluded that our internal control over financial reporting was not effective as of December 31, 2024.",
        "Item 9B. Other Information",
        "None.",
    ]
)


def _located(text: str) -> d5.Located:
    item9a = d5.find_item9a(text)
    found, _ = d5.find_auditor_reports(text)
    reports = [d5.end_at_signature(text, r) for r in found]
    return d5.Located(
        item1a=d5._item1a_span(text),
        item9a=d5._span(text, item9a) if item9a else None,
        reports=[d5._span(text, r.section) for r in reports],
    )


def test_item9a_skips_the_table_of_contents() -> None:
    text = join_pages([TOC, RISK, ITEM9A])
    section = d5.find_item9a(text)
    assert section is not None and section.first_page == 3
    assert "Management concluded" in section.text
    assert "Item 9B" not in section.text


def test_icfr_report_without_tenure_line_ends_at_its_signature_date() -> None:
    text = join_pages([ICFR_REPORT])
    (report,), _ = d5.find_auditor_reports(text)
    assert report.covers_icfr and not report.complete
    trimmed = d5.end_at_signature(text, report)
    assert trimmed.complete and trimmed.report_date == "March 1, 2025"
    assert trimmed.section.text.splitlines()[-1] == "March 1, 2025"
    assert "BALANCE SHEETS" not in trimmed.section.text


def test_sentences_are_not_split_after_inc() -> None:
    sentences = d5.split_sentences(
        "In our opinion, Acme Holdings, Inc. has not maintained effective control. Next one."
    )
    assert sentences[0].endswith("effective control.") and len(sentences) == 2


def test_pointer_sentences_are_tagged_by_location() -> None:
    text = join_pages([TOC, RISK, ICFR_REPORT, ITEM9A])
    tags = [s for _, s in d5.icfr_sentences(text, _located(text))]
    assert any("remediate a material weakness" in s and "Item 1A" in s for s in tags)
    assert any("has not maintained effective" in s and "(auditor's report)" in s for s in tags)
    assert any("was not effective" in s and "(Item 9A)" in s for s in tags)


def test_not_effectively_is_not_a_pointer() -> None:
    text = join_pages(["These agreements may not effectively protect our rights."])
    assert d5.icfr_sentences(text, d5.Located(None, None, [])) == []


def test_no_attestation_evidence_is_found() -> None:
    cover = "\n".join(
        [
            "Emerging growth company ☒",
            "Indicate by check mark whether the registrant has filed a report on and attestation to its management's assessment of",
            "the effectiveness of its internal control over financial reporting under Section 404(b) of the Sarbanes-Oxley Act. ☐",
        ]
    )
    report = "The Company is not required to have, nor were we engaged to perform, an audit of its internal control over financial reporting."
    page, lines = d5.cover_404b([cover])
    assert page == 1 and "404(b)" in lines and "☐" in lines
    assert [p for p, _ in d5.not_engaged_sentences([cover, report])] == [2]


def test_financial_statement_report_cross_reference_is_found() -> None:
    fs = "\n".join(
        [
            HEADING,
            "Opinion on the Financial Statements",
            "We also have audited the Company's internal control over financial reporting as of December 31, 2024, and our report dated March 1, 2025 expressed an adverse opinion thereon.",
            "We have served as the Company's auditor since 2015.",
        ]
    )
    reports, _ = d5.find_auditor_reports(join_pages([fs]))
    refs = d5.icfr_cross_references(reports)
    assert len(refs) == 1 and "expressed an adverse opinion" in refs[0][1]


def test_extractor_has_no_model_path() -> None:
    """D5 labels come from a person; the worksheet builder may not call a model."""
    source = Path(d5.__file__).read_text(encoding="utf-8").lower()
    for forbidden in ("langchain", "genai", "analysis_agent", "anthropic", "openai"):
        assert forbidden not in source, f"worksheet builder references {forbidden}"


@pytest.mark.parametrize("company", sorted(d5.PORTFOLIO))
def test_real_filings_locate_item9a_and_the_icfr_report(company: str) -> None:
    pdf = config.FILINGS_DIR / d5.PORTFOLIO[company]["filing"]
    if not pdf.exists():
        pytest.skip(f"{pdf.name} not present locally")
    text = join_pages(d5.read_pages(pdf))
    item9a = d5.find_item9a(text)
    assert item9a is not None and "internal control over financial reporting" in item9a.text
    found, _ = d5.find_auditor_reports(text)
    icfr = [d5.end_at_signature(text, r) for r in found if r.covers_icfr]
    assert icfr and all(r.complete for r in icfr)
    assert all(r.section.last_page - r.section.first_page <= 3 for r in icfr)


def test_builder_refuses_to_overwrite_a_worksheet(tmp_path, monkeypatch) -> None:
    """A worksheet on disk may hold a person's labels; rebuilding must not erase it silently."""
    company = sorted(d5.PORTFOLIO)[0]
    if not (config.FILINGS_DIR / d5.PORTFOLIO[company]["filing"]).exists():
        pytest.skip("filing not present locally")
    monkeypatch.setattr(d5, "OUTPUT_DIR", tmp_path)
    existing = tmp_path / f"{company.lower()}.md"
    existing.write_text("my filled answers", encoding="utf-8")
    with pytest.raises(FileExistsError):
        d5.build_worksheet(company)
    assert existing.read_text(encoding="utf-8") == "my filled answers"
    d5.build_worksheet(company, force=True)
    assert existing.read_text(encoding="utf-8") != "my filled answers"
