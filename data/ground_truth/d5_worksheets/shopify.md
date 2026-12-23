# D5 labeling worksheet — Shopify FY2025

- **Filing:** `data/filings/shop-20251231.pdf` — FY2025 (year ended December 31, 2025)
- **Filing SHA-256:** `6368a3ddaa7fb47d26fbc68fe77ec62c293276fe4c1fdd2ffd8aaf8ac12a6176`
- **SEC CIK:** `1594805`
- **10-K signature date:** February 11, 2026 (PDF p. 132)
- **Rated fiscal year-end:** December 31, 2025
- **Rubric version:** `v1`
- **Built by:** `python -m src.evaluation.d5_worksheets` — deterministic extraction; no model was used

## How to use this worksheet

1. Read **Source A** (Item 9A) in full. Find management's conclusion on *internal control over financial reporting* as of December 31, 2025 — not the earlier conclusion on *disclosure controls and procedures*. Note any material weakness it describes, and whether it says a previously reported weakness was remediated during the year.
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

- **Q1 — Management's ICFR conclusion as of December 31, 2025** (S-K 308(a)): EFFECTIVE
  - Quote and PDF page: "Based on this assessment, management, including the Chief Executive Officer and Chief Financial Officer, have determined that the Company's internal control over financial reporting was effective as of December 31, 2025." (Item 9A, PDF p. 77)
  - Material weakness(es) described, if any: None. Item 9A describes no material weakness and reports no changes in ICFR during the last fiscal quarter (p. 77).
- **Q2 — Auditor's ICFR opinion** (AS 2201): UNQUALIFIED
  - Auditor and report date: PricewaterhouseCoopers LLP, February 11, 2026 (combined report on the financial statements and ICFR, PDF pp. 81–84)
  - Quote and PDF page (or the no-attestation evidence): "Also in our opinion, the Company maintained, in all material respects, effective internal control over financial reporting as of December 31, 2025, based on criteria established in Internal Control ‒ Integrated Framework (2013) issued by the COSO." (PDF p. 81)
  - Does the financial-statement report's sentence about the ICFR audit (Source B, cross-reference) agree? Not applicable: the report is combined, so there is no separate cross-reference sentence.
- **Q3 — Remediation of a previously reported material weakness completed during the rated year** (S-K 308(c)): NO
  - Quote and PDF page: No remediation of a material weakness is reported. The "remediat…" sentences are Item 1A wording about security incidents (pp. 23, 37); the only "material weakness" sentence is the auditor's method (p. 81).
- **Q4 — EDGAR full-text search cross-check:**
  - Link (search for "material weakness" in this company's 10-K filings made within six months after fiscal year-end 2025-12-31): <https://www.sec.gov/edgar/search/#/q=%22material%20weakness%22&dateRange=custom&ciks=0001594805&startdt=2025-12-31&enddt=2026-07-02&forms=10-K>
  - If the link does not pre-fill: go to https://www.sec.gov/edgar/search/, search `"material weakness"`, set the company to CIK 1594805, form 10-K, filed between 2025-12-31 and 2026-07-02.
  - Almost every 10-K matches — risk factors and the auditor's standard wording use the phrase too — so a hit is not a finding. Record the hits and whether they agree with Q1–Q3: 
  - **Result:** Searched 2026-12-23 (CIK 1594805, form 10-K, filed 2025-12-31 to 2026-07-02). "material weakness": 1 hit, the 10-K main document (`shop-20251231.htm`, accession 0001594805-26-000007, filed 2026-02-11), which matches the auditor's-method sentence; no exhibit hits. (An extra "not effective" search returned a server error from EDGAR; the phrase does not occur in the PDF.) Agrees with Q1–Q3.

## Verdict (you fill this in)

- **Rating:** LOW
- **Deciding criterion:** LOW
- **Deciding passage(s) (verbatim):** Management: "…have determined that the Company's internal control over financial reporting was effective as of December 31, 2025." Auditor: "Also in our opinion, the Company maintained, in all material respects, effective internal control over financial reporting as of December 31, 2025…" No remediation reported.
- **PDF page(s):** 77 (management); 81 (auditor)
- **Ambiguities — places the rubric did not give a clear answer:** None. Combined report: the opinion paragraph gives both opinions; the second ("Also in our opinion…") is the ICFR one.
- **Labeled by / date:** Drafted by Claude Code (`claude-opus-5-5`), 2026-12-23. Reviewed and confirmed by: Taiman Siddiqui, 2026-12-23 (signed by Claude Code at their instruction)

## Source A: Item 9A, Controls and Procedures (verbatim)

**PDF pp. 76–77**

```text
Item 9A: Controls and Procedures
All control systems, no matter how well designed, have inherent limitations. Accordingly, even disclosure controls and
procedures and internal controls over financial reporting determined to be effective can only provide reasonable assurance
of achieving their control objectives with respect to financial statement preparation and presentation.
Evaluation of disclosure controls and procedures: Management of the Company, under the supervision of the Chief
Executive Officer and Chief Financial Officer, is responsible for establishing and maintaining
66
[PDF p. 77]
Table of Contents
disclosure controls and procedures (as defined by the SEC in Rule 13a-15(e) under the Exchange Act) for the Company to
ensure that material information relating to the Company, including its consolidated subsidiaries, that is required to be
made known to the Chief Executive Officer and Chief Financial Officer by others within the Company and disclosed by the
Company in reports filed or submitted by it under the Exchange Act is (i) recorded, processed, summarized and reported
within the time periods specified in the SEC's rules and forms; and (ii) accumulated and communicated to the Company's
management, including its Chief Executive Officer and Chief Financial Officer, to allow timely decisions regarding required
disclosure.
Management, including the Chief Executive Officer and Chief Financial Officer, have evaluated the effectiveness of the
Company's disclosure controls and procedures as of December  31, 2025 and have concluded that the Company's
disclosure controls and procedures were effective as of December 31, 2025.
Management’s Annual Report on Internal Control over Financial Reporting
Management of the Company, under the supervision of the Chief Executive Officer and the Chief Financial Officer, is
responsible for establishing and maintaining adequate internal control over the Company's financial reporting. Internal
control over financial reporting is designed to provide reasonable assurance regarding the reliability of financial reporting
and the preparation of financial statements in accordance with United States generally accepted accounting principles.
Management, including the Chief Executive Officer and Chief Financial Officer, have assessed the effectiveness of the
Company's internal control over financial reporting in accordance with Internal Control – Integrated Framework (2013)
issued by the Committee of Sponsoring Organizations of the Treadway Commission. Based on this assessment,
management, including the Chief Executive Officer and Chief Financial Officer, have determined that the Company's
internal control over financial reporting was effective as of December 31, 2025.
The effectiveness of the Company's internal control over financial reporting as of December 31, 2025 has been audited by
PricewaterhouseCoopers LLP, an independent registered public accounting firm, as stated in their report which appears in
Item 15 of this Annual Report on Form 10-K.
Changes in internal control over financial reporting: There were no changes in our internal control over financial
reporting (as defined in Exchange Act Rule 13a15(f)) identified in connection with the evaluation required by Exchange Act
Rules 13a-15(d) or 15d-15(d) that occurred during our most recently completed fiscal quarter that have materially affected,
or are reasonably likely to materially affect, our internal control over financial reporting.
```

## Source B: auditor's report(s) on internal control over financial reporting (verbatim)

**Report at PDF pp. 81–84** — opinion(s) on the financial statements and internal control over financial reporting. Signed: `/s/ PricewaterhouseCoopers LLP`; report date: `February 11, 2026`.

Paragraph headings found in this report (a map only, not a finding): `Opinions on the Financial Statements and Internal Control over Financial Reporting`, `Basis for Opinions`, `Definition and Limitations of Internal Control over Financial Reporting`, `Critical Audit Matters`

```text
Report of Independent Registered Public Accounting Firm
To the Board of Directors and Shareholders of Shopify Inc.
Opinions on the Financial Statements and Internal Control over Financial Reporting
We have audited the accompanying consolidated balance sheets of Shopify Inc. and its subsidiaries (the Company) as of
December  31, 2025 and 2024, and the related consolidated statements of operations and comprehensive income, of
changes in shareholders’ equity and of cash flows for each of the three years in the period ended December 31, 2025,
including the related notes (collectively referred to as the consolidated financial statements). We also have audited the
Company’s internal control over financial reporting as of December  31, 2025, based on criteria established in Internal
Control ‒ Integrated Framework (2013) issued by the Committee of Sponsoring Organizations of the Treadway
Commission (COSO).
In our opinion, the consolidated financial statements referred to above present fairly, in all material respects, the financial
position of the Company as of December 31, 2025 and 2024, and the results of its operations and its cash flows for each of
the three years in the period ended December 31, 2025 in conformity with accounting principles generally accepted in the
United States of America. Also in our opinion, the Company maintained, in all material respects, effective internal control
over financial reporting as of December 31, 2025, based on criteria established in Internal Control ‒ Integrated Framework
(2013) issued by the COSO.
Basis for Opinions
The Company’s management is responsible for these consolidated financial statements, for maintaining effective internal
control over financial reporting, and for its assessment of the effectiveness of internal control over financial reporting,
included in Management’s Annual Report on Internal Control over Financial Reporting appearing under Item 9A. Our
responsibility is to express opinions on the Company’s consolidated financial statements and on the Company’s internal
control over financial reporting based on our audits. We are a public accounting firm registered with the Public Company
Accounting Oversight Board (United States) (PCAOB) and are required to be independent with respect to the Company in
accordance with the U.S. federal securities laws and the applicable rules and regulations of the Securities and Exchange
Commission and the PCAOB.
We conducted our audits in accordance with the standards of the PCAOB. Those standards require that we plan and
perform the audits to obtain reasonable assurance about whether the consolidated financial statements are free of material
misstatement, whether due to error or fraud, and whether effective internal control over financial reporting was maintained
in all material respects.
Our audits of the consolidated financial statements included performing procedures to assess the risks of material
misstatement of the consolidated financial statements, whether due to error or fraud, and performing procedures that
respond to those risks. Such procedures included examining, on a test basis, evidence regarding the amounts and
disclosures in the consolidated financial statements. Our audits also included evaluating the accounting principles used
and significant estimates made by management, as well as evaluating the overall presentation of the consolidated financial
statements. Our audit of internal control over financial reporting included obtaining an understanding of internal control
over financial reporting, assessing the risk that a material weakness exists, and testing and evaluating the design and
operating effectiveness of internal control based on the assessed risk. Our audits also included performing such other
procedures as we considered necessary in the circumstances. We believe that our audits provide a reasonable basis for
our opinions.
Definition and Limitations of Internal Control over Financial Reporting
A company’s internal control over financial reporting is a process designed to provide reasonable assurance regarding the
reliability of financial reporting and the preparation of financial statements for
[PDF p. 82]
71
[PDF p. 83]
external purposes in accordance with generally accepted accounting principles. A company’s internal control over financial
reporting includes those policies and procedures that (i) pertain to the maintenance of records that, in reasonable detail,
accurately and fairly reflect the transactions and dispositions of the assets of the company; (ii) provide reasonable
assurance that transactions are recorded as necessary to permit preparation of financial statements in accordance with
generally accepted accounting principles, and that receipts and expenditures of the company are being made only in
accordance with authorizations of management and directors of the company; and (iii) provide reasonable assurance
regarding prevention or timely detection of unauthorized acquisition, use, or disposition of the company’s assets that could
have a material effect on the financial statements.
Because of its inherent limitations, internal control over financial reporting may not prevent or detect misstatements. Also,
projections of any evaluation of effectiveness to future periods are subject to the risk that controls may become inadequate
because of changes in conditions, or that the degree of compliance with the policies or procedures may deteriorate.
Critical Audit Matters
The critical audit matter communicated below is a matter arising from the current period audit of the consolidated financial
statements that was communicated or required to be communicated to the audit committee and that (i) relates to accounts
or disclosures that are material to the consolidated financial statements and (ii) involved our especially challenging,
subjective, or complex judgments. The communication of critical audit matters does not alter in any way our opinion on the
consolidated financial statements, taken as a whole, and we are not, by communicating the critical audit matter below,
providing a separate opinion on the critical audit matter or on the accounts or disclosures to which it relates.
Revenue Recognition — Principal versus Agent Considerations
As described in Note 3 to the consolidated financial statements, management follows the guidance provided in ASC 606,
Revenue from Contracts with Customers, for determining whether the Company is the principal or an agent in
arrangements with customers that involve another party that contributes to providing a specified service to a customer. In
these instances, management determines whether the Company has promised to provide the service itself (as principal) or
to arrange for the specified service to be provided by another party (as an agent). As disclosed by management, this
determination is a matter of significant judgment that depends on the facts and circumstances of each arrangement. The
Company recognizes revenue from the sale of shipping labels, the sale of apps, the sale of themes, card services and
installments services on a net basis as the Company is the agent in the arrangement with customers. All other revenue is
reported on a gross basis, as management has determined it is the principal in the respective arrangements. Revenue
reported on a gross basis makes up a significant portion of total revenues of $11,556 million.
The principal considerations for our determination that performing procedures relating to Revenue Recognition – Principal
versus Agent Considerations is a critical audit matter are (i) that there was significant judgment applied by management, in
some instances, in assessing whether the Company (a) was primarily responsible for the fulfillment of the specified
service, (b) had control of the specified service before it was transferred to the customer, and (c) had full discretion in
establishing the price for the specified service; and (ii) a high degree of auditor judgment, subjectivity and effort in
performing audit procedures and evaluating the results of those procedures.
Addressing the matter involved performing procedures and evaluating audit evidence in connection with forming our overall
opinion on the consolidated financial statements. These procedures included testing the effectiveness of controls relating
to management’s determination as to whether the Company had promised to provide the service as principal or as an
agent. These procedures also included, among others, testing the reasonableness of management’s determination as to
whether the Company had promised to provide the service as principal or as an agent, which included assessing whether
the Company was primarily responsible for the fulfillment of the specified service, had control of the
72
[PDF p. 84]
specified service before it was transferred to the customer, and had full discretion in establishing the price for the specified
service by considering the contractual terms with customers, on a sample basis, and agreements with service providers,
where applicable, and considering whether these conclusions were consistent with evidence obtained in other areas of the
audit.
/s/ PricewaterhouseCoopers LLP
Chartered Professional Accountants, Licensed Public Accountants
Ottawa, Canada
February 11, 2026
We have served as the Company’s auditor since 2011.
```

**Cross-reference** — the financial-statement report's sentence about the ICFR audit (pointer only):

Inside the report on the financial statements, "…expressed an [unqualified / adverse] opinion thereon" refers to internal control.

**None found.**

## Source C: evidence of no auditor attestation (pointer only)

Relevant only if Source B has no ICFR report. The cover-page question is shown with the lines after it so you can see which box is checked (☒ = checked).

**Cover page, PDF p. 3:**

```text
or revised financial accounting standards provided pursuant to Section 13(a) of the Exchange Act. ☐
Indicate by check mark whether the registrant has filed a report on and attestation to its management’s assessment of the effectiveness of its internal
control over financial reporting under Section 404(b) of the Sarbanes-Oxley Act (15 U.S.C. 7262(b)) by the registered public accounting firm that prepared
or issued its audit report. ☒
If securities are registered pursuant to Section 12(b) of the Act, indicate by check mark whether the financial statements of the registrant included in the
filing reflect the correction of an error to previously issued financial statements. ☐
```

**No "not … engaged to perform an audit of its internal control" sentence found.**

## Source D: every "material weakness" / "not effective" / "remediat…" sentence (pointer only)

Each sentence is tagged with where it sits. Item 1A sentences never decide D5; the auditor's definition of a material weakness and sentences about an earlier year are not findings. Use this list to find pages, then read them.

- p. 23 — We cannot provide any assurances that we will be able to react in a timely manner to any cyberattack or other security incident, or that our remediation efforts will be successful. *(Item 1A, never decides D5)*
- p. 33 — Acquisitions, divestitures and investments involve a number of risks, such as: • diversion of management time and focus from operating our business; • use of resources that are needed in other areas of our business; • in the case of an acquisition: ◦ implementation or remediation of controls, procedures and policies of the acquired company; ◦ difficulty integrating the operations of the acquired company; ◦ coordination of product, engineering and sales and marketing functions, as applicable, including difficulties and additional expenses associated with supporting legacy services and products and hosting infrastructure of the acquired company, as applicable, difficulties associated with supporting new products or services, difficulties converting the customers of the acquired company onto our platform, as applicable, and difficulties associated with contract terms, including disparities in the revenues, licensing, support or professional services model of the acquired company; ◦ retention and integration of employees from the acquired company; and ◦ in the case of foreign acquisitions, the need to integrate operations across different cultures and languages and to address the particular economic, currency, political and regulatory risks associated with specific countries; • unforeseen costs or liabilities; • adverse effects to our existing business relationships with partners and merchants as a result of the acquisition or investment; • the possibility of adverse tax consequences; • the possibility of unforeseen brand or reputational harm; • fluctuations in the value of our strategic investments, impairment to the value of our investments or the failure to realize a return on such investments; and 28 *(Item 1A, never decides D5)*
- p. 37 — We may also be unsuccessful in our efforts to enforce our policies or otherwise remediate any such incidents. *(Item 1A, never decides D5)*
- p. 44 — Some of the factors that may cause the market price of our Class A subordinate voting shares to fluctuate, many of which are beyond our control, include: • market risk due to changes to interest rates, foreign exchange rates, geopolitical events or recessions; • significant volatility in the market price and trading volume of comparable companies; • actual or anticipated changes or fluctuations in our operating results or in the expectations of market analysts; • adverse market reaction to any indebtedness we may incur or securities we may issue in the future; • short sales, hedging and other derivative transactions in our shares; • announcements of technological innovations, new products, strategic alliances or significant agreements by us or by our competitors; • changes in the prices of our solutions or the prices of our competitors' solutions; • litigation or regulatory action against us; • breaches of security or privacy incidents, and the costs associated with any such breaches and remediation; • investors' general perception of us and the public's reaction to our press releases, our other public announcements and our filings with U.S. and Canadian securities regulators; • fluctuations in quarterly results; • publication of research reports or news stories about us, our competitors or our industry or positive or negative recommendations or withdrawal of research coverage by securities analysts; • changes in general political, economic, industry and market conditions and trends; • sales of our Class A subordinate voting shares and Class B restricted voting shares by our directors, executive officers and existing shareholders; • recruitment or departure of key personnel; and • the other risk factors described in this section of our Annual Report on Form 10-K. *(Item 1A, never decides D5)*
- p. 81 — Our audit of internal control over financial reporting included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, and testing and evaluating the design and operating effectiveness of internal control based on the assessed risk. *(auditor's report)*
- p. 95 — The ineffective portion of the gains or losses, if any, is recorded immediately in "Other income, net" in the consolidated statements of operations and comprehensive income. 83 *(elsewhere)*
