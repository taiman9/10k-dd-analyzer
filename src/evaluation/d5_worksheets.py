"""
Build D5 (Internal Controls) labeling worksheets from 10-K PDFs.

The D5 label comes from a person reading the two formal ICFR conclusions a
10-K contains: management's, in Item 9A (S-K Item 308), and the auditor's
AS 2201 opinion.  This module does only the deterministic part of that job:

  1. Copy Item 9A verbatim, from its heading to Item 9B.
  2. Copy each auditor's report that gives an opinion on internal control
     over financial reporting (separate or combined with the financial
     statements), and point to the financial-statement report's sentence
     about the ICFR audit.
  3. Point to the evidence that there is no auditor attestation: the
     "not … engaged to perform an audit of its internal control" sentence
     and the cover-page Section 404(b) check box.
  4. List every "material weakness" / "not effective" / "remediat…" sentence
     with its PDF page and where it sits (Item 1A, Item 9A, an auditor's
     report, elsewhere) — pointers, not findings.
  5. Lay out the rubric, a glossary and a blank checklist for the reviewer.

No model is called, and nothing here decides whether a control is effective.
Anything that cannot be located is reported as such.

Usage:
    python -m src.evaluation.d5_worksheets
    python -m src.evaluation.d5_worksheets --company Peloton
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from dataclasses import dataclass
from pathlib import Path

from src import config
from src.evaluation.d2_worksheets import (
    AuditorReport,
    _fiscal_year_end,
    _pointer_list,
    _report_block,
    edgar_cik,
    find_auditor_reports,
    signature_date,
)
from src.evaluation.d3_worksheets import (
    _SENTENCE_SPLIT,
    PORTFOLIO,
    Section,
    _section,
    _sha256,
    join_pages,
    read_pages,
)

OUTPUT_DIR = config.GROUND_TRUTH_DIR / "d5_worksheets"

_ITEM9A = re.compile(
    r"^[ \t]*item\s+9a\s*[.:]?\s*controls\s+and\s+procedures\.?[ \t]*$", re.I | re.M
)
_ITEM9B = re.compile(r"^[ \t]*item\s+9b\b", re.I | re.M)
_ITEM1A = re.compile(r"^[ \t]*item\s+1a\s*[.:]?\s*risk\s+factors\.?[ \t]*$", re.I | re.M)
_ITEM1A_END = re.compile(r"^[ \t]*item\s+(?:1b|1c|2)\s*[.:]", re.I | re.M)

# Sentences a reviewer should see.  A hit is a pointer: Item 1A's hypothetical
# weaknesses and the auditor's definition of a material weakness match too.
_ICFR_TERMS = re.compile(r"material\s+weakness|not\s+effective\b|ineffective\b|remediat", re.I)
_NOT_ENGAGED = re.compile(
    r"not\s+required\s+to\s+have,?\s+nor\s+were\s+we\s+engaged\s+to\s+perform,?\s+an\s+audit\s+of\s+its\s+internal\s+control",
    re.I,
)
# The financial-statement report's sentence about the ICFR audit, e.g.
# "… internal control over financial reporting as of …, and our report dated
# … expressed an adverse opinion thereon."
_ICFR_CROSS_REFERENCE = re.compile(
    r"internal\s+control\s+over\s+financial\s+reporting[^.]{0,400}?expressed\s+an?\s+\w+\s+opinion",
    re.I,
)
_COVER_404B = re.compile(r"attestation\s+to\s+its\s+management\S{0,2}\s+assessment", re.I)
_COVER_LINES = 5


@dataclass
class Located:
    """Spans of the filing a sentence can be tagged with."""

    item1a: tuple[int, int] | None
    item9a: tuple[int, int] | None
    reports: list[tuple[int, int]]


def find_item9a(text: str) -> Section | None:
    """Item 9A body: the last "Item 9A. Controls and Procedures" heading (the
    table of contents comes first) up to the next "Item 9B" heading."""
    starts = list(_ITEM9A.finditer(text))
    if not starts:
        return None
    start = starts[-1]
    end = _ITEM9B.search(text, start.end())
    if end is None:
        return None
    return _section(text, start.start(), end.start(), start.group(0).strip())


def _item1a_span(text: str) -> tuple[int, int] | None:
    """The Item 1A body: the last "Item 1A. Risk Factors" heading followed by
    an Item 1B / 1C / 2 heading (the table-of-contents entry is shorter)."""
    best: tuple[int, int] | None = None
    for m in _ITEM1A.finditer(text):
        end = _ITEM1A_END.search(text, m.end())
        if end and (best is None or end.start() - m.start() > best[1] - best[0]):
            best = (m.start(), end.start())
    return best


_SIGNED = re.compile(r"^[ \t]*/s/[^\n]*$", re.M)
_DATE_LINE = re.compile(
    r"^[ \t]*(?:January|February|March|April|May|June|July|August|September|October|November|December)"
    r"\s+\d{1,2},\s+\d{4}[ \t]*$",
    re.M,
)


def end_at_signature(text: str, report: AuditorReport) -> AuditorReport:
    """A report the D2 locator could not end (no auditor-tenure line, as in
    most separate ICFR reports) is cut at the report date that follows its
    /s/ signature within four lines.  Left unchanged if there is no such date."""
    if report.complete:
        return report
    start = text.index(report.section.text)
    body = report.section.text
    for sig in _SIGNED.finditer(body):
        window_end = body.find("\n", sig.end())
        for _ in range(4):
            if window_end < 0:
                break
            window_end = body.find("\n", window_end + 1)
        window = body[sig.end() : window_end if window_end >= 0 else len(body)]
        date = _DATE_LINE.search(window)
        if date:
            end = start + sig.end() + date.end()
            return AuditorReport(
                section=_section(text, start, end, report.section.heading),
                covers_financial_statements=report.covers_financial_statements,
                covers_icfr=report.covers_icfr,
                headings=report.headings,
                signed=sig.group(0).strip(),
                report_date=date.group(0).strip(),
                complete=True,
            )
    return report


def _span(text: str, section: Section) -> tuple[int, int]:
    start = text.index(section.text)
    return start, start + len(section.text)


# A period after these does not end a sentence ("Peloton Interactive, Inc. has
# not maintained effective internal control…" must stay one sentence).
_ABBREVIATION_END = re.compile(r"\b(?:Inc|Corp|Co|Ltd|LLC|LLP|No|U\.S|S\.A|N\.A|Mr|Ms|Dr|St)\.$")


def split_sentences(text: str) -> list[str]:
    """Split on sentence ends, rejoining pieces split after an abbreviation."""
    out: list[str] = []
    for piece in _SENTENCE_SPLIT.split(text):
        if out and _ABBREVIATION_END.search(out[-1]):
            out[-1] = f"{out[-1]} {piece}"
        else:
            out.append(piece)
    return out


def icfr_sentences(text: str, located: Located) -> list[tuple[int, str]]:
    """Every sentence with an ICFR term, with its PDF page and a location tag."""
    hits: list[tuple[int, str]] = []
    seen: set[str] = set()
    pieces = re.split(r"(\[PDF p\. \d+\])", text)
    offset = 0
    page = 1
    for piece in pieces:
        marker = re.fullmatch(r"\[PDF p\. (\d+)\]", piece)
        if marker:
            page = int(marker.group(1))
            offset += len(piece)
            continue
        cursor = 0
        for sentence in split_sentences(piece):
            # A rejoined sentence has a space where the original had a line
            # break, so locate it by its opening words.
            pos = piece.find(sentence[:40], cursor)
            if pos >= 0:
                cursor = pos + 1
                pos += len(sentence) - len(sentence.lstrip())
            clean = " ".join(sentence.split())
            if not clean or not _ICFR_TERMS.search(clean):
                continue
            key = clean.lower()
            if key in seen:
                continue
            seen.add(key)
            where = _where(offset + max(pos, 0), located)
            hits.append((page, f"{clean} *({where})*"))
        offset += len(piece)
    return hits


def _where(pos: int, located: Located) -> str:
    def inside(span: tuple[int, int] | None) -> bool:
        return span is not None and span[0] <= pos < span[1]

    if inside(located.item9a):
        return "Item 9A"
    if any(inside(s) for s in located.reports):
        return "auditor's report"
    if inside(located.item1a):
        return "Item 1A, never decides D5"
    return "elsewhere"


def not_engaged_sentences(pages: list[str]) -> list[tuple[int, str]]:
    return _flat_sentences(pages, _NOT_ENGAGED)


def icfr_cross_references(reports: list[AuditorReport]) -> list[tuple[int, str]]:
    """The financial-statement report's sentence naming the ICFR opinion."""
    out: list[tuple[int, str]] = []
    for r in reports:
        if not r.covers_financial_statements or r.covers_icfr:
            continue
        flat = " ".join(re.sub(r"\[PDF p\. \d+\]", " ", r.section.text).split())
        for sentence in split_sentences(flat):
            if _ICFR_CROSS_REFERENCE.search(sentence):
                out.append((r.section.first_page, sentence.strip()))
    return out


def cover_404b(pages: list[str]) -> tuple[int, str] | None:
    """The cover page's Section 404(b) attestation question and the lines
    after it, verbatim, so the reviewer can see which box is checked."""
    for i, page in enumerate(pages[:6], start=1):
        lines = page.split("\n")
        for n in range(len(lines)):
            if _COVER_404B.search(" ".join(lines[max(0, n - 1) : n + 1])):
                start = max(0, n - 1)
                return i, "\n".join(lines[start : n + _COVER_LINES]).strip()
    return None


def _flat_sentences(pages: list[str], pattern: re.Pattern) -> list[tuple[int, str]]:
    hits: list[tuple[int, str]] = []
    for i, page in enumerate(pages, start=1):
        for sentence in split_sentences(" ".join(page.split())):
            if pattern.search(sentence):
                hits.append((i, sentence.strip()))
    return hits


def edgar_search_link(cik: str | None, fye: dt.date | None) -> str | None:
    if not cik or not fye:
        return None
    end = fye + dt.timedelta(days=183)
    return (
        "https://www.sec.gov/edgar/search/#/q=%22material%20weakness%22&dateRange=custom"
        f"&ciks={int(cik):010d}&startdt={fye.isoformat()}&enddt={end.isoformat()}&forms=10-K"
    )


def _load_d5_rubric() -> dict:
    path = config.DIMENSIONS_DIR / "d5_internal_controls.json"
    return json.loads(path.read_text(encoding="utf-8"))["rubric"]


_GLOSSARY = """\
- **ICFR** (internal control over financial reporting): the processes that make the financial statements reliable. D5 rates only ICFR.
- **Management's ICFR conclusion** (S-K Item 308(a)): the sentence in Item 9A, usually under "Management's (Annual) Report on Internal Control over Financial Reporting", that ICFR "was effective" or "was not effective" as of the fiscal year-end. "Not effective" means a material weakness exists.
- **Disclosure controls conclusion** (S-K Item 307): a *separate*, earlier conclusion in Item 9A about "disclosure controls and procedures". Not the ICFR conclusion — use it only if it says expressly that it rests on a material weakness in ICFR.
- **Auditor's ICFR opinion** (AS 2201): **unqualified** = "the Company maintained, in all material respects, effective internal control over financial reporting as of [year-end]". **Adverse** = "because of the effect of the material weakness(es) …, the Company has not maintained effective internal control over financial reporting". Both contain the word "effective": read the whole sentence and its negation.
- **Each report names the other's outcome**: inside an ICFR report, "…expressed an unqualified opinion thereon" refers to the *financial statements*; inside the financial-statement report, "…our report dated … expressed an adverse opinion thereon" refers to *ICFR* and may be used as the auditor's ICFR outcome.
- **Combined report**: one report giving both opinions ("Opinions on the Financial Statements and Internal Control over Financial Reporting").
- **No auditor attestation**: smaller, non-accelerated and emerging growth filers have no auditor ICFR opinion. The evidence is the financial-statement auditor's "not required to have, nor were we engaged to perform, an audit of its internal control over financial reporting" sentence, or the cover-page Section 404(b) box not checked. Management's conclusion then decides alone.
- **Material weakness** (AS 2201 Appendix A): a deficiency giving a reasonable possibility that a material misstatement will not be prevented or detected on time. Its *definition*, and the auditor's description of its method ("assessing the risk that a material weakness exists"), are not findings.
- **Remediation** (S-K Item 308(c)): MEDIUM needs a previously reported material weakness to have been remediated *during the rated fiscal year*, AND effective year-end conclusions. "Progress towards remediation", "remediation is ongoing" and "not yet fully remediated" are not remediation. A remediation sentence never shows year-end effectiveness by itself.
- **Only the rated fiscal year counts**: a "not effective" conclusion or a remediation about an *earlier* year (often recounted in Item 1A), or an undated "which has now been remediated", does not count.
- **Item 1A never decides D5**: risk factors can describe hypothetical weaknesses or real ones; either way, the rating comes from Item 9A and the auditor's report.
- **Not rated**: significant deficiencies (not publicly disclosed) and Item 106 cybersecurity."""


def render_worksheet(
    company: str,
    meta: dict,
    pdf_path: Path,
    sha256: str,
    cik: str | None,
    item9a: Section | None,
    reports: list[AuditorReport],
    cross_refs: list[tuple[int, str]],
    not_engaged: list[tuple[int, str]],
    cover: tuple[int, str] | None,
    hits: list[tuple[int, str]],
    signed: tuple[int, str] | None,
    rubric: dict,
) -> str:
    icfr_reports = [r for r in reports if r.covers_icfr]
    fye = _fiscal_year_end(meta)
    link = edgar_search_link(cik, fye)
    year_end = fye.strftime("%B %-d, %Y") if fye else "the fiscal year-end"

    out: list[str] = []
    out.append(f"# D5 labeling worksheet — {company} {meta['fiscal_year'].split(' ')[0]}")
    out.append("")
    out.append(f"- **Filing:** `data/filings/{pdf_path.name}` — {meta['fiscal_year']}")
    out.append(f"- **Filing SHA-256:** `{sha256}`")
    out.append(f"- **SEC CIK:** `{cik or 'not found'}`")
    out.append(
        "- **10-K signature date:** "
        + (f"{signed[1]} (PDF p. {signed[0]})" if signed else "not found automatically")
    )
    out.append(f"- **Rated fiscal year-end:** {year_end}")
    out.append(f"- **Rubric version:** `{config.RUBRIC_VERSION}`")
    out.append(
        "- **Built by:** `python -m src.evaluation.d5_worksheets` — deterministic extraction; no model was used"
    )
    out.append("")
    out.append("## How to use this worksheet")
    out.append("")
    out.append(
        f"1. Read **Source A** (Item 9A) in full. Find management's conclusion on *internal control over financial reporting* as of {year_end} — not the earlier conclusion on *disclosure controls and procedures*. Note any material weakness it describes, and whether it says a previously reported weakness was remediated during the year."
    )
    out.append(
        '2. Read **Source B** (the auditor\'s report on internal control). Find the opinion sentence and decide whether it is unqualified or adverse — read the whole sentence, since both versions contain "effective". If there is no such report, use **Source C** to confirm the company had no auditor attestation.'
    )
    out.append(
        "3. Use **Source D** only to find pages. Sentences tagged Item 1A never decide D5, and sentences about an earlier fiscal year do not count."
    )
    out.append("4. Run the **EDGAR full-text search** cross-check (Q4) and record what it finds.")
    out.append(
        "5. Apply the rubric. If it does not give a clear answer, **write it under Ambiguities** rather than forcing a rating. Do this before looking at any agent output for D5."
    )
    out.append("")
    out.append(f"## D5 rubric ({config.RUBRIC_VERSION})")
    out.append("")
    for level in ("HIGH", "MEDIUM", "LOW"):
        out.append(f"**{level}:** {rubric[level]['threshold']}")
        out.append("")
    out.append("## Glossary")
    out.append("")
    out.append(_GLOSSARY)
    out.append("")
    out.append("## Checklist (you fill this in)")
    out.append("")
    out.append(
        f"- **Q1 — Management's ICFR conclusion as of {year_end}** (S-K 308(a)): EFFECTIVE / NOT EFFECTIVE / NOT FOUND"
    )
    out.append("  - Quote and PDF page: ")
    out.append("  - Material weakness(es) described, if any: ")
    out.append(
        "- **Q2 — Auditor's ICFR opinion** (AS 2201): UNQUALIFIED / ADVERSE / NO ATTESTATION"
    )
    out.append("  - Auditor and report date: ")
    out.append("  - Quote and PDF page (or the no-attestation evidence): ")
    out.append(
        "  - Does the financial-statement report's sentence about the ICFR audit (Source B, cross-reference) agree? "
    )
    out.append(
        "- **Q3 — Remediation of a previously reported material weakness completed during the rated year** (S-K 308(c)): YES / NO"
    )
    out.append("  - Quote and PDF page: ")
    out.append("- **Q4 — EDGAR full-text search cross-check:**")
    if link and fye:
        end = (fye + dt.timedelta(days=183)).isoformat()
        out.append(
            f'  - Link (search for "material weakness" in this company\'s 10-K filings made within six months after fiscal year-end {fye.isoformat()}): <{link}>'
        )
        out.append(
            f'  - If the link does not pre-fill: go to https://www.sec.gov/edgar/search/, search `"material weakness"`, set the company to CIK {cik}, form 10-K, filed between {fye.isoformat()} and {end}.'
        )
    else:
        out.append(
            '  - Link could not be built (CIK or fiscal year-end not found). Search https://www.sec.gov/edgar/search/ for `"material weakness"`, this company, form 10-K.'
        )
    out.append(
        "  - Almost every 10-K matches — risk factors and the auditor's standard wording use the phrase too — so a hit is not a finding. Record the hits and whether they agree with Q1–Q3: "
    )
    out.append("")
    out.append("## Verdict (you fill this in)")
    out.append("")
    out.append("- **Rating:** HIGH / MEDIUM / LOW")
    out.append(
        "- **Deciding criterion:** HIGH management not effective / HIGH adverse auditor opinion / MEDIUM remediated during the year / LOW"
    )
    out.append("- **Deciding passage(s) (verbatim):** ")
    out.append("- **PDF page(s):** ")
    out.append("- **Ambiguities — places the rubric did not give a clear answer:** ")
    out.append("- **Labeled by / date:** ")
    out.append("")

    out.append("## Source A: Item 9A, Controls and Procedures (verbatim)")
    out.append("")
    if item9a is None:
        out.append(
            '**Not located automatically.** Find "Item 9A. Controls and Procedures" in the PDF (after Item 8) and read it to Item 9B.'
        )
    else:
        pages = (
            f"PDF p. {item9a.first_page}"
            if item9a.first_page == item9a.last_page
            else f"PDF pp. {item9a.first_page}–{item9a.last_page}"
        )
        out.append(f"**{pages}**")
        out.append("")
        out.append("```text")
        out.append(item9a.text)
        out.append("```")
    out.append("")

    out.append(
        "## Source B: auditor's report(s) on internal control over financial reporting (verbatim)"
    )
    out.append("")
    if not icfr_reports:
        out.append(
            "**None found.** Either the company had no auditor attestation (see Source C) or the report was not located — check Item 8 and Item 15 in the PDF."
        )
        out.append("")
    for r in icfr_reports:
        out.extend(_report_block(r))
        out.append("")
    out.extend(
        _pointer_list(
            "**Cross-reference** — the financial-statement report's sentence about the ICFR audit (pointer only):",
            'Inside the report on the financial statements, "…expressed an [unqualified / adverse] opinion thereon" refers to internal control.',
            cross_refs,
        )
    )

    out.append("## Source C: evidence of no auditor attestation (pointer only)")
    out.append("")
    out.append(
        "Relevant only if Source B has no ICFR report. The cover-page question is shown with the lines after it so you can see which box is checked (☒ = checked)."
    )
    out.append("")
    if cover:
        out.append(f"**Cover page, PDF p. {cover[0]}:**")
        out.append("")
        out.append("```text")
        out.append(cover[1])
        out.append("```")
    else:
        out.append("**Cover-page Section 404(b) question not found.**")
    out.append("")
    if not_engaged:
        out.append('**"Not … engaged to perform an audit of its internal control" sentences:**')
        out.append("")
        for page, sentence in not_engaged:
            out.append(f"- p. {page} — {sentence}")
    else:
        out.append(
            '**No "not … engaged to perform an audit of its internal control" sentence found.**'
        )
    out.append("")

    out.extend(
        _pointer_list(
            '## Source D: every "material weakness" / "not effective" / "remediat…" sentence (pointer only)',
            "Each sentence is tagged with where it sits. Item 1A sentences never decide D5; the auditor's definition of a material weakness and sentences about an earlier year are not findings. Use this list to find pages, then read them.",
            hits,
            collapse_over=15,
        )
    )
    return "\n".join(out)


def build_worksheet(
    company: str, filings_dir: Path = config.FILINGS_DIR, force: bool = False
) -> tuple[Path, dict]:
    meta = PORTFOLIO[company]
    pdf_path = filings_dir / meta["filing"]
    pages = read_pages(pdf_path)
    text = join_pages(pages)

    item9a = find_item9a(text)
    found, _ = find_auditor_reports(text)
    reports = [end_at_signature(text, r) for r in found]
    located = Located(
        item1a=_item1a_span(text),
        item9a=_span(text, item9a) if item9a else None,
        reports=[_span(text, r.section) for r in reports],
    )
    hits = icfr_sentences(text, located)
    worksheet = render_worksheet(
        company,
        meta,
        pdf_path,
        _sha256(pdf_path),
        edgar_cik(pdf_path),
        item9a,
        reports,
        icfr_cross_references(reports),
        not_engaged_sentences(pages),
        cover_404b(pages),
        hits,
        signature_date(pages),
        _load_d5_rubric(),
    )
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / f"{company.lower()}.md"
    if out_path.exists() and not force:
        # A worksheet on disk may hold a person's answers; regenerating would erase them.
        raise FileExistsError(
            f"{out_path} exists and may hold filled-in answers; pass --force to overwrite it"
        )
    out_path.write_text(worksheet, encoding="utf-8")

    summary = {
        "item9a": f"pp. {item9a.first_page}-{item9a.last_page}" if item9a else "NOT LOCATED",
        "icfr_reports": [
            f"pp. {r.section.first_page}-{r.section.last_page}{'' if r.complete else ' (INCOMPLETE)'}"
            for r in reports
            if r.covers_icfr
        ]
        or "NONE",
        "item1a_located": located.item1a is not None,
        "icfr_sentences": len(hits),
        "by_location": {
            w: sum(1 for _, s in hits if s.endswith(f"({w})*"))
            for w in ("Item 9A", "auditor's report", "Item 1A, never decides D5", "elsewhere")
        },
    }
    return out_path, summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Build D5 human-labeling worksheets.")
    parser.add_argument(
        "--company",
        choices=sorted(PORTFOLIO),
        action="append",
        help="Company to build (repeatable). Default: all.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing worksheets, erasing any answers filled in.",
    )
    args = parser.parse_args()
    for company in args.company or sorted(PORTFOLIO):
        path, summary = build_worksheet(company, force=args.force)
        print(f"{company}: {path.relative_to(config.PROJECT_ROOT)}  {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
