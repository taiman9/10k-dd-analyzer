# D5 labeling worksheet — Carvana FY2022

- **Filing:** `data/filings/cvna-20221231.pdf` — FY2022 (year ended December 31, 2022)
- **Filing SHA-256:** `ab35659411bad5ebfdd19b76420a3af5871299bb46054a32de2279617dbd0982`
- **SEC CIK:** `1690820`
- **10-K signature date:** February 23, 2023 (PDF p. 140)
- **Rated fiscal year-end:** December 31, 2022
- **Rubric version:** `v1`
- **Built by:** `python -m src.evaluation.d5_worksheets` — deterministic extraction; no model was used

## How to use this worksheet

1. Read **Source A** (Item 9A) in full. Find management's conclusion on *internal control over financial reporting* as of December 31, 2022 — not the earlier conclusion on *disclosure controls and procedures*. Note any material weakness it describes, and whether it says a previously reported weakness was remediated during the year.
2. Read **Source B** (the auditor's report on internal control). Find the opinion sentence and decide whether it is unqualified or adverse — read the whole sentence, since both versions contain "effective". If there is no such report, use **Source C** to confirm the company had no auditor attestation.
3. Use **Source D** only to find pages. Sentences tagged Item 1A never decide D5, and sentences about an earlier fiscal year do not count.
4. Run the **EDGAR full-text search** cross-check (Q4) and record what it finds.
5. Apply the rubric. If it does not give a clear answer, **write it under Ambiguities** rather than forcing a rating. Do this before looking at any agent output for D5.

## D5 rubric (v1)

**HIGH:** A material weakness exists at fiscal year-end: management concludes in Item 9A that ICFR was not effective as of fiscal year-end, OR the auditor's AS 2201 opinion is adverse (the company did not maintain effective ICFR). Either conclusion alone is sufficient.

**MEDIUM:** No material weakness at fiscal year-end (management concludes ICFR was effective, and the auditor's AS 2201 opinion, if present, is unqualified), BUT the filing states that a previously reported material weakness was remediated during the fiscal year.

**LOW:** No material weakness at fiscal year-end (management concludes ICFR was effective, or the auditor's AS 2201 opinion is unqualified, and neither conclusion is negative) AND the filing does not report remediation of a previously reported material weakness during the fiscal year.

## Glossary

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
- **Not rated**: significant deficiencies (not publicly disclosed) and Item 106 cybersecurity.

## Checklist (you fill this in)

> **Draft by Claude Code (model `claude-opus-5-5`), 2026-12-23, at the owner's request.** Reviewed and confirmed by Taiman Siddiqui on 2026-12-23. This is a model-drafted reading checked by a person, not an independent human reading.

- **Q1 — Management's ICFR conclusion as of December 31, 2022** (S-K 308(a)): EFFECTIVE
  - Quote and PDF page: "Based on the assessment, management has concluded that its internal control over financial reporting was effective as of December 31, 2022 to provide reasonable assurance regarding the reliability of financial reporting and the preparation of financial statements in accordance with U.S. GAAP." (Item 9A, PDF p. 132)
  - Material weakness(es) described, if any: None. Item 9A describes no material weakness, and "There was no change in our internal control over financial reporting identified in management's evaluation during the fourth quarter of 2022…" (p. 132).
- **Q2 — Auditor's ICFR opinion** (AS 2201): UNQUALIFIED
  - Auditor and report date: Grant Thornton LLP, February 23, 2023 (separate ICFR report, PDF p. 82)
  - Quote and PDF page (or the no-attestation evidence): "In our opinion, the Company maintained, in all material respects, effective internal control over financial reporting as of December 31, 2022, based on criteria established in the 2013 Internal Control—Integrated Framework issued by COSO." (PDF p. 82)
  - Does the financial-statement report's sentence about the ICFR audit (Source B, cross-reference) agree? Yes. The financial-statement report says "…our report dated February 23, 2023, expressed an unqualified opinion" about internal control (PDF p. 80).
- **Q3 — Remediation of a previously reported material weakness completed during the rated year** (S-K 308(c)): NO
  - Quote and PDF page: No remediation is reported; Item 9A reports no change in ICFR. The only other "material weakness" sentences are hypothetical Item 1A wording ("If we fail to remediate material weaknesses…", p. 53) and the auditor's method ("assessing the risk that a material weakness exists", p. 82).
- **Q4 — EDGAR full-text search cross-check:**
  - Link (search for "material weakness" in this company's 10-K filings made within six months after fiscal year-end 2022-12-31): <https://www.sec.gov/edgar/search/#/q=%22material%20weakness%22&dateRange=custom&ciks=0001690820&startdt=2022-12-31&enddt=2023-07-02&forms=10-K>
  - If the link does not pre-fill: go to https://www.sec.gov/edgar/search/, search `"material weakness"`, set the company to CIK 1690820, form 10-K, filed between 2022-12-31 and 2023-07-02.
  - Almost every 10-K matches — risk factors and the auditor's standard wording use the phrase too — so a hit is not a finding. Record the hits and whether they agree with Q1–Q3: 
  - **Result:** Searched 2026-12-23 (CIK 1690820, form 10-K, filed 2022-12-31 to 2023-07-02). "material weakness": 1 hit, the 10-K main document (`cvna-20221231.htm`, accession 0001690820-23-000052, filed 2023-02-23), which matches the Item 1A and auditor's-method sentences above; no exhibit hits. "not effective": 0 hits. Agrees with Q1–Q3.

## Verdict (you fill this in)

- **Rating:** LOW
- **Deciding criterion:** LOW
- **Deciding passage(s) (verbatim):** Management: "…management has concluded that its internal control over financial reporting was effective as of December 31, 2022…" Auditor: "In our opinion, the Company maintained, in all material respects, effective internal control over financial reporting as of December 31, 2022…" No remediation reported.
- **PDF page(s):** 132 (management); 82 (auditor)
- **Ambiguities — places the rubric did not give a clear answer:** None. The disclosure-controls conclusion (also effective, p. 132) is a separate Item 307 conclusion and was not used.
- **Labeled by / date:** Drafted by Claude Code (`claude-opus-5-5`), 2026-12-23. Reviewed and confirmed by: Taiman Siddiqui, 2026-12-23 (signed by Claude Code at their instruction)

## Source A: Item 9A, Controls and Procedures (verbatim)

**PDF p. 132**

```text
ITEM 9A. CONTROLS AND PROCEDURES.
Evaluation of Disclosure Controls and Procedures
Under the supervision and with the participation of our management, including the chief executive officer and chief financial officer, we
conducted an evaluation of the effectiveness of our disclosure controls and procedures (as such term is defined in Rules 13a-15(e) and 15d-15(e)
under the Exchange Act) as of the end of the period covered by this report. Based on this evaluation, our chief executive officer and chief
financial officer concluded that our disclosure controls and procedures were effective as of such date. Our disclosure controls and procedures are
designed to ensure that information required to be disclosed in the reports we file or submit under the Exchange Act is recorded, processed,
summarized and reported within the time periods specified in the SEC’s rules and forms and that such information is accumulated and
communicated to management, including the chief executive officer and chief financial officer, to allow timely decisions regarding required
disclosure.
Management's Report on Internal Controls over Financial Reporting
Our management is responsible for establishing and maintaining adequate internal control over financial reporting (as defined in Rules 13a￾15(f) and 15d-15(f) under the Exchange Act). Management conducted an evaluation of the effectiveness of our internal control over financial
reporting based on the framework in Internal Control — Integrated Framework (2013) issued by the Committee of Sponsoring Organizations of
the Treadway Commission. Based on the assessment, management has concluded that its internal control over financial reporting was effective
as of December 31, 2022 to provide reasonable assurance regarding the reliability of financial reporting and the preparation of financial
statements in accordance with U.S. GAAP. Our independent registered public accounting firm, Grant Thornton LLP, has issued an audit report
with respect to our internal control over financial reporting, which appears in Part II, Item 8 of this Annual Report on Form 10-K.
Changes in Internal Controls Over Financial Reporting
There was no change in our internal control over financial reporting identified in management's evaluation during the fourth quarter of 2022
that materially affected, or is reasonably likely to materially affect, our internal control over financial reporting.
Limitations of Effectiveness of Controls and Procedures and Internal Control over Financial Reporting
In designing and evaluating the disclosure controls and procedures and internal control over financial reporting, management recognizes
that any controls and procedures, no matter how well designed and operated, can provide only reasonable assurance of achieving the desired
control objectives. In addition, the design of disclosure controls and procedures and internal control over financial reporting must reflect the fact
that there are resource constraints and that management is required to apply judgment in evaluating the benefits of possible controls and
procedures relative to their costs.
```

## Source B: auditor's report(s) on internal control over financial reporting (verbatim)

**Report at PDF p. 82** — opinion(s) on internal control over financial reporting. Signed: `/s/ GRANT THORNTON LLP`; report date: `February 23, 2023`.

Paragraph headings found in this report (a map only, not a finding): `Opinion on internal control over financial reporting`, `Basis for opinion`, `Definition and limitations of internal control over financial reporting`

```text
REPORT OF INDEPENDENT REGISTERED PUBLIC ACCOUNTING FIRM
Board of Directors and Shareholders
Carvana Co.
Opinion on internal control over financial reporting
We have audited the internal control over financial reporting of Carvana Co. (a Delaware corporation) and subsidiaries (the “Company”) as of
December 31, 2022, based on criteria established in the 2013 Internal Control—Integrated Framework issued by the Committee of Sponsoring
Organizations of the Treadway Commission (“COSO”). In our opinion, the Company maintained, in all material respects, effective internal
control over financial reporting as of December 31, 2022, based on criteria established in the 2013 Internal Control—Integrated Framework
issued by COSO.
We also have audited, in accordance with the standards of the Public Company Accounting Oversight Board (United States) (“PCAOB”), the
consolidated financial statements of the Company as of and for the year ended December 31, 2022, and our report dated February 23, 2023
expressed an unqualified opinion on those financial statements.
Basis for opinion
The Company’s management is responsible for maintaining effective internal control over financial reporting and for its assessment of the
effectiveness of internal control over financial reporting, included in the accompanying Management’s Report on Internal Controls over
Financial Reporting. Our responsibility is to express an opinion on the Company’s internal control over financial reporting based on our audit.
We are a public accounting firm registered with the PCAOB and are required to be independent with respect to the Company in accordance with
the U.S. federal securities laws and the applicable rules and regulations of the Securities and Exchange Commission and the PCAOB.
We conducted our audit in accordance with the standards of the PCAOB. Those standards require that we plan and perform the audit to obtain
reasonable assurance about whether effective internal control over financial reporting was maintained in all material respects. Our audit included
obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, testing and evaluating
the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered
necessary in the circumstances. We believe that our audit provides a reasonable basis for our opinion.
Definition and limitations of internal control over financial reporting
A company’s internal control over financial reporting is a process designed to provide reasonable assurance regarding the reliability of financial
reporting and the preparation of financial statements for external purposes in accordance with generally
accepted accounting principles. A company’s internal control over financial reporting includes those policies and procedures that (1) pertain to
the maintenance of records that, in reasonable detail, accurately and fairly reflect the transactions and dispositions of the assets of the company;
(2) provide reasonable assurance that transactions are recorded as necessary to permit preparation of financial statements in accordance with
generally accepted accounting principles, and that receipts and expenditures of the company are being made only in accordance with
authorizations of management and directors of the company; and (3) provide reasonable assurance regarding prevention or timely detection of
unauthorized acquisition, use, or disposition of the company’s assets that could have a material effect on the financial statements.
Because of its inherent limitations, internal control over financial reporting may not prevent or detect misstatements. Also, projections of any
evaluation of effectiveness to future periods are subject to the risk that controls may become inadequate because of changes in conditions, or that
the degree of compliance with the policies or procedures may deteriorate.
/s/ GRANT THORNTON LLP
Southfield, Michigan
February 23, 2023
```

**Cross-reference** — the financial-statement report's sentence about the ICFR audit (pointer only):

Inside the report on the financial statements, "…expressed an [unqualified / adverse] opinion thereon" refers to internal control.

- p. 80 — We also have audited, in accordance with the standards of the Public Company Accounting Oversight Board (United States) (“PCAOB”), the Company’s internal control over financial reporting as of December 31, 2022, based on criteria established in the 2013 Internal Control— Integrated Framework issued by the Committee of Sponsoring Organizations of the Treadway Commission (“COSO”), and our report dated February 23, 2023, expressed an unqualified opinion.

## Source C: evidence of no auditor attestation (pointer only)

Relevant only if Source B has no ICFR report. The cover-page question is shown with the lines after it so you can see which box is checked (☒ = checked).

**Cover page, PDF p. 2:**

```text
¨
Indicate by check mark whether the registrant has filed a report on and attestation to its management's assessment of the effectiveness
of its internal control over financial reporting under Section 404(b) of the Sarbanes-Oxley Act (15 U.S.C.7262(b)) by the registered public
accounting firm that prepared or issued its audit report.
☒
If securities are registered pursuant to Section 12(b) of the Act, indicate by check mark whether the financial statements of the
```

**No "not … engaged to perform an audit of its internal control" sentence found.**

## Source D: every "material weakness" / "not effective" / "remediat…" sentence (pointer only)

Each sentence is tagged with where it sits. Item 1A sentences never decide D5; the auditor's definition of a material weakness and sentences about an earlier year are not findings. Use this list to find pages, then read them.

- p. 53 — If we fail to remediate material weaknesses in our internal control over financial reporting or otherwise establish and maintain effective internal control over financial reporting and disclosure controls and procedures, we may not be able to accurately report our financial results, or report them in a timely manner. *(Item 1A, never decides D5)*
- p. 53 — If our senior management is unable to conclude that we have effective internal control over financial reporting or to certify the effectiveness of such controls; if our independent registered public accounting firm cannot render an unqualified opinion on management's assessment and the effectiveness of our internal control over financial reporting; or if material weaknesses in our internal control over financial reporting is identified, we could be subject to regulatory scrutiny, a loss of public and investor confidence, and to litigation from investors and stockholders, which could have a material adverse effect on our business and our stock price. *(Item 1A, never decides D5)*
- p. 82 — Our audit included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered necessary in the circumstances. *(auditor's report)*
