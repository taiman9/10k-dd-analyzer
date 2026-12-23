"""
Build and validate the evaluation labels (`data/ground_truth/labels.json`).

Every label comes from a signed worksheet in `data/ground_truth/d*_worksheets/`;
this module only copies what the worksheets say, so no label is made here.
`labels.json` is for the evaluation harness only and is never passed to an
agent (CLAUDE.md, "Never do these").

    python -m src.evaluation.validate_gt            # validate (the default)
    python -m src.evaluation.validate_gt --build    # write labels.json once

Validation fails if:
  - there are not exactly 12 labels, one per company and dimension;
  - a rating is not HIGH, MEDIUM or LOW;
  - a worksheet is unsigned or still holds a placeholder;
  - a label differs from its worksheet, or a worksheet changed after the build
    (each label records the SHA-256 of its worksheet);
  - a D1 rating does not match the Z″ band of its score;
  - a filing PDF present locally differs from the one the worksheet was built on.

Labels are frozen once built: `--build` refuses to overwrite labels.json. A
label changes only after a person re-verifies it against the filing, updates
the worksheet, and rebuilds deliberately with `--build --force`.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

from src import config
from src.evaluation.compute_zscore import rating_for

LABELS_PATH = config.GROUND_TRUTH_DIR / "labels.json"
SCHEMA_VERSION = 1
EXPECTED_COUNT = 12
RATINGS = ("HIGH", "MEDIUM", "LOW")

# The scored-set decision is pending (CLAUDE.md): these are dev filings.
COMPANIES = {
    "Carvana": {"stem": "cvna-20221231", "fiscal_year_end": "2022-12-31"},
    "Peloton": {"stem": "pton-20230630", "fiscal_year_end": "2023-06-30"},
    "Shopify": {"stem": "shop-20251231", "fiscal_year_end": "2025-12-31"},
}
DIMENSIONS = {
    "d1_financial_health": {"worksheets": "d1_worksheets", "experimental": False},
    "d2_going_concern": {"worksheets": "d2_worksheets", "experimental": False},
    "d3_legal_regulatory_exposure": {"worksheets": "d3_worksheets", "experimental": True},
    "d5_internal_controls": {"worksheets": "d5_worksheets", "experimental": False},
}

_PLACEHOLDER = re.compile(r"\[your name\]|\[date\]|HIGH / MEDIUM / LOW", re.I)
_DRAFTED = re.compile(
    r"Drafted by (?P<drafter>[^(]+?)\s*\(`(?P<model>[^`]+)`\),\s*(?P<drafted_on>\d{4}-\d{2}-\d{2})\."
    r"\s*Reviewed and confirmed by:\s*(?P<reviewer>[^,]+),\s*(?P<reviewed_on>\d{4}-\d{2}-\d{2})"
    r"(?P<proxy>\s*\(signed by [^)]*\))?"
)
_PERSON = re.compile(r"^(?P<reviewer>[^,\[\]]+),\s*(?P<reviewed_on>\d{4}-\d{2}-\d{2})\s*$")


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _field(text: str, label: str) -> str | None:
    """The value after `- **<label>:**` on its line, or None."""
    m = re.search(rf"^- \*\*{re.escape(label)}:\*\*[ \t]*(.*)$", text, re.M)
    return m.group(1).strip() if m else None


def _worksheet_path(company: str, dimension_id: str, root: Path) -> Path:
    folder = root / DIMENSIONS[dimension_id]["worksheets"]
    if dimension_id == "d1_financial_health":
        return folder / f"{COMPANIES[company]['stem']}.md"
    return folder / f"{company.lower()}.md"


def parse_provenance(signature: str | None, dimension_id: str) -> dict:
    """Who produced a label and who confirmed it, from the worksheet's sign-off line.

    Raises ValueError for an unsigned or unrecognised sign-off."""
    if not signature or _PLACEHOLDER.search(signature):
        raise ValueError(f"unsigned: {signature!r}")
    drafted = _DRAFTED.search(signature)
    if drafted:
        return {
            "method": "model_drafted_human_reviewed",
            "drafted_by": f"{drafted['drafter'].strip()} ({drafted['model']})",
            "drafted_on": drafted["drafted_on"],
            "reviewed_by": drafted["reviewer"].strip(),
            "reviewed_on": drafted["reviewed_on"],
            "signed_by_proxy": bool(drafted["proxy"]),
        }
    person = _PERSON.match(signature)
    if person:
        return {
            "method": (
                "xbrl_computed_human_checked"
                if dimension_id == "d1_financial_health"
                else "human_read"
            ),
            "drafted_by": None,
            "drafted_on": None,
            "reviewed_by": person["reviewer"].strip(),
            "reviewed_on": person["reviewed_on"],
            "signed_by_proxy": False,
        }
    raise ValueError(f"unrecognised sign-off: {signature!r}")


def read_worksheet(company: str, dimension_id: str, root: Path | None = None) -> dict:
    """One label, copied from its signed worksheet."""
    root = root or config.GROUND_TRUTH_DIR
    path = _worksheet_path(company, dimension_id, root)
    text = path.read_text(encoding="utf-8")
    meta = COMPANIES[company]
    label: dict = {
        "id": f"{company.lower()}__{dimension_id}",
        "company": company,
        "filing": f"{meta['stem']}.pdf",
        "fiscal_year_end": meta["fiscal_year_end"],
        "dimension_id": dimension_id,
        "experimental": DIMENSIONS[dimension_id]["experimental"],
        "worksheet": str(path.relative_to(config.PROJECT_ROOT))
        if path.is_relative_to(config.PROJECT_ROOT)
        else str(path),
        "worksheet_sha256": _sha256(path),
    }
    if dimension_id == "d1_financial_health":
        data = json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
        label["rating"] = data["rating"]
        label["provenance"] = parse_provenance(_field(text, "Checked by / date"), dimension_id)
        label["deciding_criterion"] = "Altman Z″ band (<1.10 HIGH, 1.10–2.60 MEDIUM, >2.60 LOW)"
        label["evidence"] = {
            "z_double_prime": round(data["z"], 3),
            "accession": data["accession"],
            "inputs_usd": {k: v["value"] for k, v in data["inputs"].items()},
            "pages": None,
        }
        label["worksheet_json_sha256"] = _sha256(path.with_suffix(".json"))
        label["filing_sha256"] = None
        md_rating = _field(text, "Rating")
        if md_rating != data["rating"]:
            raise ValueError(
                f"{path}: Markdown rating {md_rating!r} ≠ JSON rating {data['rating']!r}"
            )
    else:
        label["rating"] = _field(text, "Rating")
        label["provenance"] = parse_provenance(_field(text, "Labeled by / date"), dimension_id)
        label["deciding_criterion"] = _field(text, "Deciding criterion")
        label["evidence"] = {
            "passage": _field(text, "Deciding passage (verbatim)")
            or _field(text, "Deciding passage(s) (verbatim)"),
            "pages": _field(text, "PDF page") or _field(text, "PDF page(s)"),
        }
        sha = re.search(r"^- \*\*Filing SHA-256:\*\* `([0-9a-f]{64})`", text, re.M)
        label["filing_sha256"] = sha.group(1) if sha else None
    return label


def collect(root: Path | None = None) -> list[dict]:
    return [
        read_worksheet(company, dimension_id, root)
        for company in COMPANIES
        for dimension_id in DIMENSIONS
    ]


def majority_baselines(labels: list[dict]) -> dict[str, dict]:
    """Per dimension: the most common label(s) and the accuracy of always answering it."""
    out: dict[str, dict] = {}
    for dimension_id in DIMENSIONS:
        ratings = [x["rating"] for x in labels if x["dimension_id"] == dimension_id]
        counts = Counter(ratings)
        top = max(counts.values()) if counts else 0
        out[dimension_id] = {
            "majority": sorted(r for r, n in counts.items() if n == top),
            "accuracy": top / len(ratings) if ratings else None,
            "n": len(ratings),
            "counts": dict(counts),
        }
    return out


def build(path: Path = LABELS_PATH, force: bool = False, root: Path | None = None) -> Path:
    if path.exists() and not force:
        raise FileExistsError(
            f"{path} exists. Labels are frozen; rebuild only after a person has re-verified a "
            "worksheet against the filing, with --build --force."
        )
    labels = collect(root)
    problems = check(labels, root)
    if problems:
        raise ValueError("refusing to build:\n  " + "\n  ".join(problems))
    doc = {
        "schema_version": SCHEMA_VERSION,
        "rubric_version": config.RUBRIC_VERSION,
        "built_on": dt.date.today().isoformat(),
        "built_by": "python -m src.evaluation.validate_gt --build",
        "set": "dev",
        "note": (
            "Evaluator-only: never pass this file to an agent. Dev filings, already run during "
            "development; accuracy on them is not an independent result. D3 is experimental and in "
            "no accuracy claim. D2, D3 and D5 labels were drafted by a model and reviewed by a "
            "person; D1 labels were computed from XBRL and checked by a person (see provenance)."
        ),
        "labels": labels,
    }
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def check(labels: list[dict], root: Path | None = None) -> list[str]:
    """Problems with a list of labels, checked against the worksheets. Empty means valid."""
    problems: list[str] = []
    if len(labels) != EXPECTED_COUNT:
        problems.append(f"expected {EXPECTED_COUNT} labels, found {len(labels)}")
    ids = [x.get("id") for x in labels]
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"duplicate label id {dup}")
    expected = {(c, d) for c in COMPANIES for d in DIMENSIONS}
    found = {(x.get("company"), x.get("dimension_id")) for x in labels}
    for c, d in sorted(expected - found):
        problems.append(f"missing label: {c} / {d}")
    for c, d in sorted(found - expected):
        problems.append(f"unexpected label: {c} / {d}")

    for x in labels:
        where = x.get("id", "?")
        if x.get("rating") not in RATINGS:
            problems.append(f"{where}: rating {x.get('rating')!r} is not one of {RATINGS}")
        if (x.get("company"), x.get("dimension_id")) not in expected:
            continue
        try:
            current = read_worksheet(x["company"], x["dimension_id"], root)
        except (OSError, ValueError, KeyError) as e:
            problems.append(f"{where}: worksheet unreadable or unsigned — {e}")
            continue
        if x.get("worksheet_sha256") != current["worksheet_sha256"]:
            problems.append(
                f"{where}: worksheet {current['worksheet']} changed since labels.json was built"
            )
        for key in ("rating", "provenance", "experimental", "worksheet_json_sha256"):
            if x.get(key) != current.get(key):
                problems.append(
                    f"{where}: {key} {x.get(key)!r} differs from the worksheet's {current.get(key)!r}"
                )
        if x["dimension_id"] == "d1_financial_health":
            z = (x.get("evidence") or {}).get("z_double_prime")
            if not isinstance(z, (int, float)) or rating_for(z) != x.get("rating"):
                problems.append(f"{where}: rating {x.get('rating')!r} is not the Z″ band of {z!r}")
        pdf = config.FILINGS_DIR / x["filing"]
        if x.get("filing_sha256") and pdf.exists() and _sha256(pdf) != x["filing_sha256"]:
            problems.append(
                f"{where}: {pdf.name} differs from the filing the worksheet was built on"
            )
    return problems


def validate(path: Path = LABELS_PATH, root: Path | None = None) -> list[str]:
    if not path.exists():
        return [f"{path} not found; build it with --build"]
    doc = json.loads(path.read_text(encoding="utf-8"))
    problems = []
    if doc.get("schema_version") != SCHEMA_VERSION:
        problems.append(f"schema_version {doc.get('schema_version')!r}, expected {SCHEMA_VERSION}")
    return problems + check(doc.get("labels", []), root)


def _print_summary(labels: list[dict]) -> None:
    print(f"{len(labels)} labels")
    for x in labels:
        flag = " (experimental)" if x["experimental"] else ""
        print(
            f"  {x['company']:<8} {x['dimension_id']:<30} {x['rating']:<6} {x['provenance']['method']}{flag}"
        )
    print("Majority-class baselines (report every accuracy beside these):")
    for dimension_id, b in majority_baselines(labels).items():
        print(
            f"  {dimension_id:<30} always {'/'.join(b['majority'])}: {b['accuracy']:.0%} "
            f"of {b['n']}  {b['counts']}"
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build or validate data/ground_truth/labels.json.")
    parser.add_argument(
        "--build", action="store_true", help="Write labels.json from the worksheets."
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="With --build: overwrite labels.json (only after a person re-verified a worksheet).",
    )
    args = parser.parse_args(argv)
    if args.build:
        path = build(force=args.force)
        print(f"wrote {path.relative_to(config.PROJECT_ROOT)}")
    problems = validate()
    if problems:
        print("labels.json is NOT valid:")
        for p in problems:
            print(f"  - {p}")
        return 1
    labels = json.loads(LABELS_PATH.read_text(encoding="utf-8"))["labels"]
    print("labels.json is valid.")
    _print_summary(labels)
    return 0


if __name__ == "__main__":
    sys.exit(main())
