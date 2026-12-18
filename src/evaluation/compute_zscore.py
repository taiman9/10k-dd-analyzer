"""
Compute D1 (Financial Health) labels: Altman Z″ from SEC XBRL data.

The label and the agent's verdict must reach their answer by different routes
(CLAUDE.md, "Never do these").  The agent reads retrieved PDF passages; this
module never reads the statements.  It takes each figure from the SEC's
companyfacts API, as tagged by the company, and does the arithmetic:

  1. Read the CIK and accession number from the EDGAR address printed on the PDF.
  2. Keep only facts reported in that filing.  Later filings repeat the same
     year with different tags or restated values, which the filing being
     labeled did not contain.
  3. Resolve the seven inputs by the tag order recorded in CLAUDE.md.
  4. Check that the figures agree with each other, then compute Z″.
  5. Write a worksheet for a person to compare with the printed statements.

No model is called.  If an input is missing or a check fails there is no
rating: the worksheet says why, and a person decides.

Usage:
    python -m src.evaluation.compute_zscore                       # every filing
    python -m src.evaluation.compute_zscore data/filings/shop-20251231.pdf
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import logging
import re
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

import httpx
import pypdfium2 as pdfium

from src import config

_log = logging.getLogger(__name__)

OUTPUT_DIR = config.GROUND_TRUTH_DIR / "d1_worksheets"

_FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"
_EDGAR_ADDRESS = re.compile(r"edgar/data/(\d+)/(\d{10})(\d{2})(\d{6})/")
_HTTP_ATTEMPTS = 3

# Z″ zone boundaries, without the +3.25 constant (CLAUDE.md).
DISTRESS_BELOW = 1.10
SAFE_ABOVE = 2.60

_EQUITY_WITH_NCI = "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"
_LIABILITIES_AND_EQUITY = "LiabilitiesAndStockholdersEquity"
_INTEREST_TAGS = ("InterestExpense", "InterestExpenseNonoperating")
_PRETAX_TAGS = (
    "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
    "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments",
    # Its definition is "before tax" although the name does not say so.
    "IncomeLossIncludingPortionAttributableToNoncontrollingInterest",
)


class LabelError(Exception):
    """The filing's data cannot support a label; the message says why."""


@dataclass
class Input:
    """One Z″ input and the tags it came from."""

    name: str
    value: int
    source: str  # the XBRL tag, or the derivation from several


@dataclass
class ZScore:
    """Everything the label rests on.  `rating` is None when it cannot be given."""

    filing: str
    entity: str
    cik: int
    accession: str
    filed: str = ""
    fiscal_year_start: str = ""
    fiscal_year_end: str = ""
    currency: str = ""
    inputs: dict[str, Input] = field(default_factory=dict)
    ratios: dict[str, float] = field(default_factory=dict)
    z: float | None = None
    rating: str | None = None
    checks: list[str] = field(default_factory=list)
    problems: list[str] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Getting the data
# ---------------------------------------------------------------------------


def edgar_reference(pdf_path: Path) -> tuple[int, str]:
    """(CIK, accession number) from the EDGAR address printed on the PDF's pages."""
    pdf = pdfium.PdfDocument(str(pdf_path))
    for i in range(min(3, len(pdf))):
        m = _EDGAR_ADDRESS.search(pdf[i].get_textpage().get_text_range())
        if m:
            return int(m.group(1)), f"{m.group(2)}-{m.group(3)}-{m.group(4)}"
    raise LabelError(
        "No EDGAR address on the first three pages, so the filing cannot be identified. "
        "Save the PDF from the filing's sec.gov page with headers and footers on."
    )


def _user_agent() -> str:
    """The SEC requires automated requests to name a contact.  Never logged."""
    value = config.SEC_USER_AGENT.strip()
    if "@" not in value or value.startswith("Your Name"):
        raise RuntimeError(
            "SEC_USER_AGENT is not set. Add your name and email to .env; see .env.example."
        )
    return value


def fetch_company_facts(cik: int) -> dict:
    """The company's XBRL facts, with bounded retries for temporary failures."""
    url = _FACTS_URL.format(cik=cik)
    headers = {"User-Agent": _user_agent()}
    for attempt in range(1, _HTTP_ATTEMPTS + 1):
        try:
            response = httpx.get(url, headers=headers, timeout=60)
            if response.status_code == 404:
                raise LabelError(f"The SEC has no XBRL data for CIK {cik}")
            if response.status_code != 429 and response.status_code < 500:
                response.raise_for_status()
                return response.json()
            reason = f"HTTP {response.status_code}"
        except httpx.TransportError as e:
            reason = type(e).__name__
        _log.warning("SEC request %d of %d failed: %s", attempt, _HTTP_ATTEMPTS, reason)
        if attempt < _HTTP_ATTEMPTS:
            time.sleep(2.0**attempt)
    raise RuntimeError(f"SEC companyfacts unavailable for CIK {cik}: {reason}")


# ---------------------------------------------------------------------------
# Reading one filing's figures
# ---------------------------------------------------------------------------


class FilingFacts:
    """The us-gaap facts one 10-K reported for its own fiscal year."""

    def __init__(self, facts: dict, accession: str) -> None:
        self._tags = facts.get("facts", {}).get("us-gaap", {})
        self._accession = accession

        assets = self._reported("Assets")
        if not assets:
            raise LabelError(
                f"No us-gaap Assets figure in filing {accession}: it may use IFRS, "
                "or the SEC has not processed it."
            )
        form = assets[0][1]["form"]
        if form not in {"10-K", "10-K/A", "10-KT"}:
            raise LabelError(f"Filing {accession} is a {form}, not a 10-K")
        self.filed: str = assets[0][1]["filed"]
        self.year_end: str = max(fact["end"] for _, fact in assets)
        currencies = {unit for unit, fact in assets if fact["end"] == self.year_end}
        if len(currencies) != 1:
            raise LabelError(f"Assets reported in several currencies: {sorted(currencies)}")
        self.currency: str = currencies.pop()
        self.year_start = ""  # set by the first full-year figure read

    def _reported(self, tag: str) -> list[tuple[str, dict]]:
        units = self._tags.get(tag, {}).get("units", {})
        return [(u, f) for u, facts in units.items() for f in facts if f["accn"] == self._accession]

    def _single(self, tag: str, facts: list[dict]) -> int | None:
        values = {f["val"] for f in facts}
        if len(values) > 1:
            raise LabelError(f"{tag} has several values for the same period: {sorted(values)}")
        return values.pop() if values else None

    def balance(self, tag: str) -> int | None:
        """A balance-sheet figure at the fiscal year-end."""
        return self._single(
            tag,
            [
                f
                for unit, f in self._reported(tag)
                if unit == self.currency and "start" not in f and f["end"] == self.year_end
            ],
        )

    def full_year(self, tag: str) -> int | None:
        """An income-statement figure for the whole fiscal year (52 or 53 weeks)."""
        facts = [
            f
            for unit, f in self._reported(tag)
            if unit == self.currency
            and "start" in f
            and f["end"] == self.year_end
            and 350 <= _days(f["start"], f["end"]) <= 380
        ]
        value = self._single(tag, facts)
        if value is not None:
            self.year_start = facts[0]["start"]
        return value


def _days(start: str, end: str) -> int:
    return (dt.date.fromisoformat(end) - dt.date.fromisoformat(start)).days


def _first(read, tags: tuple[str, ...]) -> tuple[str, int] | None:
    for tag in tags:
        value = read(tag)
        if value is not None:
            return tag, value
    return None


def resolve_inputs(facts: FilingFacts) -> tuple[dict[str, Input], list[str]]:
    """The seven inputs, and the reasons any of them could not be found."""
    inputs: dict[str, Input] = {}
    problems: list[str] = []

    def put(key: str, name: str, value: int, source: str) -> None:
        inputs[key] = Input(name, value, source)

    for key, name, tag in (
        ("current_assets", "Total current assets", "AssetsCurrent"),
        ("current_liabilities", "Total current liabilities", "LiabilitiesCurrent"),
        ("assets", "Total assets", "Assets"),
        (
            "retained_earnings",
            "Retained earnings (accumulated deficit)",
            "RetainedEarningsAccumulatedDeficit",
        ),
    ):
        value = facts.balance(tag)
        if value is None:
            problems.append(f"{name}: no `{tag}` in this filing")
        else:
            put(key, name, value, tag)

    equity = _first(facts.balance, (_EQUITY_WITH_NCI, "StockholdersEquity"))
    if equity is None:
        problems.append("Total equity: not tagged in this filing")
    else:
        put("equity", "Total equity, including noncontrolling interests", equity[1], equity[0])
        if equity[0] == "StockholdersEquity" and facts.balance("MinorityInterest"):
            problems.append(
                "Total equity: the filing has noncontrolling interests but no total that includes them"
            )

    liabilities = facts.balance("Liabilities")
    total = facts.balance(_LIABILITIES_AND_EQUITY)
    if liabilities is not None:
        put("liabilities", "Total liabilities", liabilities, "Liabilities")
    elif total is not None and equity is not None:
        put(
            "liabilities",
            "Total liabilities",
            total - equity[1],
            f"{_LIABILITIES_AND_EQUITY} − {equity[0]}",
        )
    else:
        problems.append("Total liabilities: not tagged, and cannot be derived")

    operating = facts.full_year("OperatingIncomeLoss")
    pretax = _first(facts.full_year, _PRETAX_TAGS)
    interest = _first(facts.full_year, _INTEREST_TAGS)
    if operating is not None:
        put("ebit", "EBIT", operating, "OperatingIncomeLoss")
    elif pretax is not None and interest is not None:
        # Interest is added back by size: filers tag it with either sign.
        put("ebit", "EBIT", pretax[1] + abs(interest[1]), f"{pretax[0]} + {interest[0]}")
    elif pretax is not None:
        problems.append(
            f"EBIT: no operating income and no interest expense tag. Pre-tax income is {pretax[1]:,}. "
            "Check the statement: the interest line may have an unusual tag, or there may be none"
        )
    else:
        problems.append("EBIT: neither operating income nor pre-tax income is tagged")

    return inputs, problems


def _rounding_unit(values: list[int]) -> int:
    """The unit the filing rounds to: the largest power of ten, up to a million,
    that divides every figure."""
    unit = 1
    while unit < 1_000_000 and all(v % (unit * 10) == 0 for v in values):
        unit *= 10
    return unit


def check_inputs(facts: FilingFacts, inputs: dict[str, Input]) -> tuple[list[str], list[str]]:
    """(checks that passed, checks that failed).  Differences of up to two units
    in the last reported digit are rounding."""
    passed: list[str] = []
    failed: list[str] = []
    tolerance = 2 * _rounding_unit([i.value for i in inputs.values()])

    def compare(label: str, left: int, right: int) -> None:
        line = f"{label}: {left:,} and {right:,}"
        (passed if abs(left - right) <= tolerance else failed).append(line)

    total = facts.balance(_LIABILITIES_AND_EQUITY)
    if "assets" in inputs and total is not None:
        compare("Total assets = total liabilities and equity", inputs["assets"].value, total)

    if {"assets", "liabilities", "equity"} <= inputs.keys():
        # When liabilities were derived from this identity it proves nothing.
        if inputs["liabilities"].source == "Liabilities":
            compare(
                "Total assets = liabilities + equity",
                inputs["assets"].value,
                inputs["liabilities"].value + inputs["equity"].value,
            )

    # The pre-tax tag is only used in the fallback, where the wrong one would
    # change EBIT without disturbing the balance sheet.
    if "ebit" in inputs and inputs["ebit"].source != "OperatingIncomeLoss":
        pretax = _first(facts.full_year, _PRETAX_TAGS)
        tax = facts.full_year("IncomeTaxExpenseBenefit")
        net = _first(facts.full_year, ("ProfitLoss", "NetIncomeLoss"))
        if pretax and tax is not None and net:
            compare("Pre-tax income − income tax = net income", pretax[1] - tax, net[1])
        else:
            failed.append("Pre-tax income could not be checked against tax and net income")
    return passed, failed


# ---------------------------------------------------------------------------
# The score
# ---------------------------------------------------------------------------


def rating_for(z: float) -> str:
    if z < DISTRESS_BELOW:
        return config.RATING_HIGH
    if z > SAFE_ABOVE:
        return config.RATING_LOW
    return config.RATING_MEDIUM


def score_ratios(inputs: dict[str, Input]) -> tuple[dict[str, float], float]:
    v = {key: i.value for key, i in inputs.items()}
    ratios = {
        "X1": (v["current_assets"] - v["current_liabilities"]) / v["assets"],
        "X2": v["retained_earnings"] / v["assets"],
        "X3": v["ebit"] / v["assets"],
        "X4": v["equity"] / v["liabilities"],
    }
    z = 6.56 * ratios["X1"] + 3.26 * ratios["X2"] + 6.72 * ratios["X3"] + 1.05 * ratios["X4"]
    return ratios, z


def compute(filing: str, company_facts: dict, cik: int, accession: str) -> ZScore:
    """Z″ and its rating for one filing, or the reasons there is none."""
    result = ZScore(
        filing=filing, entity=company_facts.get("entityName", ""), cik=cik, accession=accession
    )
    try:
        facts = FilingFacts(company_facts, accession)
        result.inputs, result.problems = resolve_inputs(facts)
        result.checks, failed = check_inputs(facts, result.inputs)
    except LabelError as e:
        result.problems.append(str(e))
        return result

    result.filed, result.currency = facts.filed, facts.currency
    result.fiscal_year_start, result.fiscal_year_end = facts.year_start, facts.year_end
    result.problems += [f"Figures do not agree. {line}" for line in failed]
    if not result.problems:
        if not result.inputs["assets"].value or not result.inputs["liabilities"].value:
            result.problems.append("Total assets or total liabilities is zero")
            return result
        result.ratios, result.z = score_ratios(result.inputs)
        result.rating = rating_for(result.z)
    return result


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------


def render_worksheet(r: ZScore) -> str:
    folder = r.accession.replace("-", "")
    out = [
        f"# D1 label worksheet — {r.entity}, year ended {r.fiscal_year_end or 'unknown'}",
        "",
        f"- **Filing:** `data/filings/{r.filing}.pdf`, filed {r.filed or 'unknown'}",
        f"- **SEC filing:** <https://www.sec.gov/Archives/edgar/data/{r.cik}/{folder}/{r.accession}-index.htm>",
        f"- **Period:** {r.fiscal_year_start or '?'} to {r.fiscal_year_end or '?'}",
        "- **Built by:** `python -m src.evaluation.compute_zscore` from SEC XBRL data; no model was used",
        "",
        "## Result",
        "",
    ]
    if r.rating is None:
        out += ["**No rating.** A person must resolve:", ""]
        out += [f"- {p}" for p in r.problems]
    else:
        margin = min(abs(r.z - DISTRESS_BELOW), abs(r.z - SAFE_ABOVE))
        out += [
            f"- **Z″:** {r.z:.3f}",
            f"- **Rating:** {r.rating}",
            f"- **Distance to the nearest boundary ({DISTRESS_BELOW:.2f} or {SAFE_ABOVE:.2f}):** {margin:.3f}",
        ]
    out += [
        "",
        "## Inputs",
        "",
        "Compare each figure with the printed statements in the PDF, then write the page in the last",
        "column. Use the company's own full statements, not a table inside a note.",
        "",
        f"| Input | Value ({r.currency}) | XBRL tag | Matches PDF p. |",
        "|---|---:|---|---|",
    ]
    out += [f"| {i.name} | {i.value:,} | `{i.source}` |  |" for i in r.inputs.values()]
    if r.ratios:
        out += [
            "",
            "Z″ = 6.56·X1 + 3.26·X2 + 6.72·X3 + 1.05·X4, where "
            + ", ".join(f"{name} = {value:.4f}" for name, value in r.ratios.items()),
        ]
    out += ["", "## Checks that passed", ""]
    out += [f"- {c}" for c in r.checks] or ["- none"]
    out += ["", "## Your check", "", "- **Checked by / date:** ", "- **Notes:** ", ""]
    return "\n".join(out)


def write_outputs(result: ZScore, force: bool = False) -> Path:
    """Write the worksheet and the same data as JSON.  A worksheet on disk may
    hold a person's entries, so it is only replaced with `force`."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / f"{result.filing}.md"
    if path.exists() and not force:
        raise FileExistsError(
            f"{path.name} exists and may hold your entries; pass --force to overwrite it"
        )
    path.write_text(render_worksheet(result), encoding="utf-8")
    record = json.dumps(asdict(result), indent=2, ensure_ascii=False) + "\n"
    path.with_suffix(".json").write_text(record, encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute D1 labels (Altman Z″) from SEC XBRL.")
    parser.add_argument("filings", nargs="*", type=Path, help="10-K PDFs. Default: all of them.")
    parser.add_argument(
        "--force", action="store_true", help="Overwrite worksheets, erasing any entries in them."
    )
    args = parser.parse_args()
    # httpx logs each request at INFO; warnings from this module are enough.
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s | %(message)s")

    pdfs = args.filings or sorted(config.FILINGS_DIR.glob("*.pdf"))
    incomplete = 0
    for pdf in pdfs:
        try:
            cik, accession = edgar_reference(pdf)
            result = compute(pdf.stem, fetch_company_facts(cik), cik, accession)
            write_outputs(result, force=args.force)
        except (LabelError, FileExistsError) as e:
            print(f"{pdf.stem}: {e}")
            incomplete += 1
            continue
        if result.rating is None:
            print(f"{pdf.stem}: NO RATING. {'; '.join(result.problems)}")
            incomplete += 1
        else:
            print(f"{pdf.stem}: Z″ = {result.z:.3f}, {result.rating}")
    return 1 if incomplete or not pdfs else 0


if __name__ == "__main__":
    raise SystemExit(main())
