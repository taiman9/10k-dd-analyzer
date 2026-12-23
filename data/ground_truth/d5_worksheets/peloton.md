# D5 labeling worksheet — Peloton FY2023

- **Filing:** `data/filings/pton-20230630.pdf` — FY2023 (year ended June 30, 2023)
- **Filing SHA-256:** `312efc2529e02cfe2fa486b1e9d5eae325e0766367c59ab7903443dbc668cdd3`
- **SEC CIK:** `1639825`
- **10-K signature date:** August 23, 2023 (PDF p. 192)
- **Rated fiscal year-end:** June 30, 2023
- **Rubric version:** `v1`
- **Built by:** `python -m src.evaluation.d5_worksheets` — deterministic extraction; no model was used

## How to use this worksheet

1. Read **Source A** (Item 9A) in full. Find management's conclusion on *internal control over financial reporting* as of June 30, 2023 — not the earlier conclusion on *disclosure controls and procedures*. Note any material weakness it describes, and whether it says a previously reported weakness was remediated during the year.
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

- **Q1 — Management's ICFR conclusion as of June 30, 2023** (S-K 308(a)): NOT EFFECTIVE
  - Quote and PDF page: "Based on that evaluation, our management concluded that our internal control over financial reporting was not effective as of June 30, 2023 because of the material weaknesses described below." (Item 9A, PDF p. 182)
  - Material weakness(es) described, if any: Two at year-end: (1) inventory — existence, completeness and valuation, first reported for FY2021 and FY2022, "not yet fully remediated" (p. 182); (2) a new FY2023 weakness in IT general controls over user access to a Precor system (p. 183).
- **Q2 — Auditor's ICFR opinion** (AS 2201): ADVERSE
  - Auditor and report date: Ernst & Young LLP, August 23, 2023 (separate ICFR report, PDF pp. 124–125)
  - Quote and PDF page (or the no-attestation evidence): "In our opinion, because of the effect of the material weaknesses described below on the achievement of the objectives of the control criteria, Peloton Interactive, Inc. (the Company) has not maintained effective internal control over financial reporting as of June 30, 2023, based on the COSO criteria." (PDF p. 124)
  - Does the financial-statement report's sentence about the ICFR audit (Source B, cross-reference) agree? Yes. The financial-statement report says the ICFR audit "…and our report dated August 23, 2023 expressed an adverse opinion thereon" (PDF p. 122).
- **Q3 — Remediation of a previously reported material weakness completed during the rated year** (S-K 308(c)): YES — but it does not decide the rating
  - Quote and PDF page: "We have completed execution of our remediation plan for this material weakness and, as of June 30, 2023, successfully remediated this material weakness…" (Item 9A, PDF p. 184), about the FY2022 weakness in controls over goodwill and long-lived asset impairment analyses. The inventory weakness is not remediated ("these remediation steps currently remain ongoing", p. 182).
- **Q4 — EDGAR full-text search cross-check:**
  - Link (search for "material weakness" in this company's 10-K filings made within six months after fiscal year-end 2023-06-30): <https://www.sec.gov/edgar/search/#/q=%22material%20weakness%22&dateRange=custom&ciks=0001639825&startdt=2023-06-30&enddt=2023-12-30&forms=10-K>
  - If the link does not pre-fill: go to https://www.sec.gov/edgar/search/, search `"material weakness"`, set the company to CIK 1639825, form 10-K, filed between 2023-06-30 and 2023-12-30.
  - Almost every 10-K matches — risk factors and the auditor's standard wording use the phrase too — so a hit is not a finding. Record the hits and whether they agree with Q1–Q3: 
  - **Result:** Searched 2026-12-23 (CIK 1639825, form 10-K, filed 2023-06-30 to 2023-12-30). "material weakness": 1 hit, the 10-K main document (`pton-20230630.htm`, accession 0001639825-23-000132, filed 2023-08-23). "not effective": 1 hit, the same document. No exhibit hits. Agrees with Q1–Q2.

## Verdict (you fill this in)

- **Rating:** HIGH
- **Deciding criterion:** HIGH management not effective / HIGH adverse auditor opinion (both)
- **Deciding passage(s) (verbatim):** Management: "…our management concluded that our internal control over financial reporting was not effective as of June 30, 2023 because of the material weaknesses described below." Auditor: "…Peloton Interactive, Inc. (the Company) has not maintained effective internal control over financial reporting as of June 30, 2023, based on the COSO criteria."
- **PDF page(s):** 182 (management); 124 (auditor)
- **Ambiguities — places the rubric did not give a clear answer:** A remediation completed during the year (the impairment weakness, p. 184) would point to MEDIUM on its own, but MEDIUM requires effective year-end conclusions; both conclusions are negative, so HIGH. Item 1A (pp. 45–46) recounts the FY2021–FY2023 weaknesses, but Item 1A never decides D5. The disclosure-controls conclusion is also "not effective" (p. 182), but it is the separate Item 307 conclusion and was not used.
- **Labeled by / date:** Drafted by Claude Code (`claude-opus-5-5`), 2026-12-23. Reviewed and confirmed by: Taiman Siddiqui, 2026-12-23 (signed by Claude Code at their instruction)

## Source A: Item 9A, Controls and Procedures (verbatim)

**PDF pp. 182–186**

```text
Item 9A. Controls and Procedures
Evaluation of Disclosure Controls and Procedures
Under the supervision of our Chief Executive Officer and Chief Financial Officer, we evaluated the effectiveness of our disclosure
controls and procedures (as defined in Rules 13a-15(e) and 15d-15(e) under the Exchange Act) as of June 30, 2023.
Disclosure controls and procedures are designed to ensure that information required to be disclosed in our reports filed or submitted
under the Exchange Act is recorded, processed, summarized, and reported within the time periods specified in the SEC’s rules and
forms. Disclosure controls and procedures include controls and procedures designed to ensure that information required to be disclosed
in our reports filed or submitted under the Exchange Act is accumulated and communicated to management, including our Chief
Executive Officer and Chief Financial Officer, to allow timely decisions regarding required disclosure. As described below, we have
identified a material weakness in our internal control over financial reporting related to controls around the existence, completeness, and
valuation of inventory and have identified a new material weakness related to information technology general controls (“ITGCs”) in the
area of user access over a certain information technology system specific to Precor. Solely as a result of these material weaknesses, our
Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures were not effective as of
June 30, 2023.
Management’s Report on Internal Control over Financial Reporting
Management is responsible for establishing and maintaining adequate internal control over financial reporting for Peloton. With the
participation of the Chief Executive Officer and the Chief Financial Officer, management conducted an evaluation of the effectiveness of
our internal control over financial reporting as of June 30, 2023 based on the guidelines established in the Internal Control—Integrated
Framework (2013 framework) issued by the Committee of Sponsoring Organizations of the Treadway Commission (COSO). Based on
that evaluation, our management concluded that our internal control over financial reporting was not effective as of June 30, 2023
because of the material weaknesses described below.
Inventory and ITGCs Material Weaknesses and Remediation Plans
A material weakness is a deficiency, or a combination of deficiencies, in internal control over financial reporting such that there is a
reasonable possibility that a material misstatement of a company’s annual or interim consolidated financial statements will not be
prevented or detected on a timely basis.
As previously reported in Part II, Item 9A. “Controls and Procedures” of our Annual Reports on Form 10-K for the fiscal years ended
June 30, 2021 and June 30, 2022, we have identified a material weakness in our internal control over financial reporting related to
controls around the existence, completeness, and valuation of inventory.
During the fiscal year ended June 30, 2023, management has continued its enhancements to the Company’s inventory management
process related to the existence, completeness and valuation of inventory and has made further progress in the implementation of the
remediation efforts, including:
• Increased frequency of the periodic inventory physical count process at our distribution centers and final mile locations;
• Increased accuracy of periodic inventory count at all third-party logistics service providers through increased communication,
oversight of their inventory management policies and procedures, and higher partner accountability when dealing with errors;
• Increased operational accuracy of inventory cycle count processes;
• Improved the timeliness and accuracy of transactional processing between Peloton and third-party service providers and
increased the accuracy of inventory data across Peloton internal systems, Peloton warehouses, and third-party providers;
• Consolidation of our inventory network and reduced our inventory exposure to locations with historically high physical count
inaccuracy; and
• Enhancements to training of standard operating procedures and internal controls to key stakeholders within the supply chain,
logistics, and inventory processes.
While management has improved the periodic inventory physical count accuracy across locations and has made progress throughout
the fiscal year ended June 30, 2023 towards the remediation of the material weakness, including the implementation of a number of
operational enhancements to our inventory management process as outlined above, additional time is required to complete the material
weakness remediation work, as management needs to ensure the sustainability of the design and operational effectiveness of recently
implemented controls. In addition, as part of remediation effort, we may deem it necessary to implement additional controls, such as
enhancements to cycle counts controls and systematic reconciliations between warehouse management and Peloton enterprise
resource planning systems. We believe the steps discussed above will be effective in the remediation of the material weakness, but
these remediation steps currently remain ongoing. As a result, we have not yet fully remediated the material weakness relating to
controls around the existence, completeness, and valuation of inventory. We concluded this material weakness did not result in any
material misstatements in our financial statements or disclosures in any of the fiscal years ended June 30, 2021, 2022 or 2023.
[PDF p. 183]
In addition, in connection with our assessment of the effectiveness of internal control over financial reporting as of June 30, 2023, we
identified a material weakness related to ITGCs in the area of user access over a certain information technology system specific to
Precor. Specifically, the Company did not design and maintain sufficient user access controls to ensure appropriate segregation of duties
and adequately restrict user and privileged access to a financial application, programs and data to appropriate Company personnel.
Automated and manual business process controls that are dependent on the affected ITGCs were also deemed ineffective because they
could have been adversely affected to the extent that they rely upon information and configurations from the affected IT system. In order
to remediate this material weakness, we are implementing the following measures:
106
[PDF p. 184]
• rationalization of access privileges for all system users and critical transactions based
• on job responsibilities considering segregation of duties;
• limiting excess rights and access for all system users;
• implementation of controls that require periodic re-evaluation of user access privileges, including administrative access;
• engaging an accounting advisory firm to assist with the documentation, evaluation, remediation and testing of our internal
control over financial reporting based on the criteria established in Internal Control - Integrated Framework (2013) issued by the
Committee of Sponsoring Organizations (COSO) of the Treadway Commission; and
• training of relevant personnel on the design and operation of our internal controls over financial reporting.
These steps are subject to ongoing senior management review, as well as oversight by the audit committee of our Board of Directors.
Additional or modified measures may also be required to remediate the material weaknesses. We will not be able to conclude that we
have completely remediated the material weaknesses until the applicable controls are fully implemented and operate for a sufficient
period of time and management has concluded, through formal testing, that the remediated controls are operating effectively. We will
continue to monitor the design and effectiveness of these and other processes, procedures, and controls and make any further changes
management deems appropriate.
Management considered and documented the procedures performed to gain comfort over the completeness and accuracy of the
financial information relied upon at Precor and to ensure material errors do not exist within the Precor information consolidated into
Peloton’s financial statements.
We concluded with respect to each of the inventory and ITGCs-related material weaknesses described above that these material
weaknesses did not result in any material misstatements in our financial statements or disclosures in any of the fiscal years ended June
30, 2021, 2022 or 2023. Based on additional procedures and post-closing review, management concluded that the consolidated financial
statements included in this Annual Report on Form 10-K present fairly, in all material respects, our financial position, results of
operations, and cash flows for the periods presented in conformity with accounting principles generally accepted in the United States.
Remediation of Previously Disclosed Material Weakness
As previously reported in Part II, Item 9A. “Controls and Procedures” of our Annual Report on Form 10-K for the fiscal year ended June
30, 2022, in connection with our assessment of the effectiveness of internal control over financial reporting as of June 30, 2022, we
identified control deficiencies relating to (i) the design of our controls associated with the application of fair value measurements
pertaining to goodwill and long-lived asset impairment analyses and (ii) evidence of the review supporting the validation of the inputs and
assumptions used in our goodwill and long-lived asset impairment testing and restructuring assessment, which deficiencies in the
aggregate, represented a material weakness in our internal control over financial reporting. We have completed execution of our
remediation plan for this material weakness and, as of June 30, 2023, successfully remediated this material weakness by implementing
the following measures:
• Enhanced the design of our controls and implemented guidelines setting forth specific requirements for documenting our
procedures for validating the data used in our impairment analysis and restructuring assessment.
• Implemented additional review and analysis procedures to validate compliance with our guidelines and our policies outlining the
application fair value in accounting processes when required, including steps to improve the operation and monitoring of control
activities and procedures associated with our impairment assessments; and
• Hiring additional resources to effectively implement additional review and analysis procedures over the assumptions, inputs,
and methodologies.
Changes in Internal Control over Financial Reporting
Other than the completed and ongoing remediation efforts described above, there were no changes in our internal control over financial
reporting (as defined in Rules 13a-15(f) and 15d-15(f) under the Exchange Act) during the three months ended June 30, 2023 that have
materially affected, or are reasonably likely to materially affect, our internal control over financial reporting.
Limitations on the Effectiveness of Disclosure Controls and Procedures
Our management, including our Chief Executive Officer and Chief Financial Officer, does not expect that our disclosure controls and
procedures or internal control over financial reporting will prevent all errors and all fraud. A control system, no matter how well designed
and implemented, can provide only reasonable, not absolute, assurance that the control system’s objectives will be met. Further, the
design of a control system must reflect the fact that there are resource constraints and the benefits of controls must be considered
relative to their costs. Because of the inherent limitations in all control systems, no evaluation of controls can provide absolute assurance
that all control issues within a company are detected. The inherent limitations include the realities that judgments in decision-making can
be faulty and that breakdowns can occur because of simple errors or mistakes. Controls can also be circumvented by the individual acts
of some persons, by collusion of two or more people, or by management override of the controls. Also, projections of any evaluation of
effectiveness to future periods are subject to the risk that controls may become inadequate because of changes in conditions or that the
degree of compliance with the policies or procedures may deteriorate. Because of the inherent limitations in a cost-effective control
system, misstatements due to error or fraud may occur and may not be detected.
[PDF p. 185]
Report of Independent Registered Public Accounting Firm
Ernst & Young LLP, our independent registered public accounting firm that audited the consolidated financial statements, has issued an
audit report on our internal control over financial reporting as of June 30, 2023, which is included in Item 8 of this Annual Report on Form
10-K.
107
[PDF p. 186]
```

## Source B: auditor's report(s) on internal control over financial reporting (verbatim)

**Report at PDF pp. 124–125** — opinion(s) on internal control over financial reporting. Signed: `/s/ Ernst & Young LLP`; report date: `August 23, 2023`.

Paragraph headings found in this report (a map only, not a finding): `Opinion on Internal Control Over Financial Reporting`, `Basis for Opinion`, `Definition and Limitations of Internal Control Over Financial Reporting`

```text
Report of Independent Registered Public Accounting Firm
To the Stockholders and the Board of Directors of Peloton Interactive, Inc.
Opinion on Internal Control Over Financial Reporting
We have audited Peloton Interactive, Inc.’s internal control over financial reporting as of June 30, 2023, based on criteria established in
Internal Control—Integrated Framework issued by the Committee of Sponsoring Organizations of the Treadway Commission (2013
framework) (the COSO criteria). In our opinion, because of the effect of the material weaknesses described below on the achievement of
the objectives of the control criteria, Peloton Interactive, Inc. (the Company) has not maintained effective internal control over financial
reporting as of June 30, 2023, based on the COSO criteria.
A material weakness is a deficiency, or combination of deficiencies, in internal control over financial reporting, such that there is a
reasonable possibility that a material misstatement of the company’s annual or interim financial statements will not be prevented or
detected on a timely basis. The following material weaknesses have been identified and included in management’s assessment.
Management has identified a material weakness in the Company’s inventory process. Management has also identified a material
weakness associated with ineffective user access controls over an information technology system that supports the Company’s financial
reporting process. Consequently, automated and manual business process controls that rely upon information from the affected system
were also deemed ineffective.
We also have audited, in accordance with the standards of the Public Company Accounting Oversight Board (United States) (PCAOB),
the consolidated balance sheets of the Company as of June 30, 2023 and 2022, the related consolidated statements of operations and
comprehensive loss, stockholders’ equity (deficit) and cash flows for each of the three years in the period ended June 30, 2023, and the
related notes. These material weaknesses were considered in determining the nature, timing and extent of audit tests applied in our
audit of the 2023 consolidated financial statements, and this report does not affect our report dated August 23, 2023, which expressed
an unqualified opinion thereon.
Basis for Opinion
The Company’s management is responsible for maintaining effective internal control over financial reporting and for its assessment of
the effectiveness of internal control over financial reporting included in the accompanying Management’s Report on Internal Control over
Financial Reporting. Our responsibility is to express an opinion on the Company’s internal control over financial reporting based on our
audit. We are a public accounting firm registered with the PCAOB and are required to be independent with respect to the Company in
accordance with the U.S. federal securities laws and the applicable rules and regulations of the Securities and Exchange Commission
and the PCAOB.
We conducted our audit in accordance with the standards of the PCAOB. Those standards require that we plan and perform the audit to
obtain reasonable assurance about whether effective internal control over financial reporting was maintained in all material respects.
Our audit included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness
exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such
other procedures as we considered necessary in the circumstances. We believe that our audit provides a reasonable basis for our
opinion.
Definition and Limitations of Internal Control Over Financial Reporting
A company’s internal control over financial reporting is a process designed to provide reasonable assurance regarding the reliability of
financial reporting and the preparation of financial statements for external purposes in accordance with generally accepted accounting
principles. A company’s internal control over financial reporting includes those policies and procedures that (1) pertain to the
maintenance of records that, in reasonable detail, accurately and fairly reflect the transactions and dispositions of the assets of the
company; (2) provide reasonable assurance that transactions are recorded as necessary to permit preparation of financial statements in
accordance with generally accepted accounting principles, and that receipts and expenditures of the company are being made only in
accordance with authorizations of management and directors of the company; and (3) provide reasonable assurance regarding
prevention or timely detection of unauthorized acquisition, use, or disposition of the company’s assets that could have a material effect
on the financial statements.
Because of its inherent limitations, internal control over financial reporting may not prevent or detect misstatements. Also, projections of
any evaluation of effectiveness to future periods are subject to the risk that controls may become inadequate because of changes in
conditions, or that the degree of compliance with the policies or procedures may deteriorate.
/s/ Ernst & Young LLP
[PDF p. 125]
New York, New York
August 23, 2023
```

**Cross-reference** — the financial-statement report's sentence about the ICFR audit (pointer only):

Inside the report on the financial statements, "…expressed an [unqualified / adverse] opinion thereon" refers to internal control.

- p. 122 — We also have audited, in accordance with the standards of the Public Company Accounting Oversight Board (United States) (PCAOB), the Company's internal control over financial reporting as of June 30, 2023, based on criteria established in Internal Control-Integrated Framework issued by the Committee of Sponsoring Organizations of the Treadway Commission (2013 framework) and our report dated August 23, 2023 expressed an adverse opinion thereon.

## Source C: evidence of no auditor attestation (pointer only)

Relevant only if Source B has no ICFR report. The cover-page question is shown with the lines after it so you can see which box is checked (☒ = checked).

**Cover page, PDF p. 3:**

```text
Exchange Act. ☐
Indicate by check mark whether the registrant has filed a report on and attestation to its management’s assessment of
the effectiveness of its internal control over financial reporting under Section 404(b) of the Sarbanes-Oxley Act (15 U.S.C.
7262(b)) by the registered public accounting firm that prepared or issued its audit report. ☒
Indicate by check mark whether the registrant is a shell company (as defined in Rule 12b-2 of the Act).     Yes  ☐     No  ☒
The aggregate market value of the voting and non-voting stock held by non-affiliates of the registrant as of December 30,
```

**No "not … engaged to perform an audit of its internal control" sentence found.**

## Source D: every "material weakness" / "not effective" / "remediat…" sentence (pointer only)

Each sentence is tagged with where it sits. Item 1A sentences never decide D5; the auditor's definition of a material weakness and sentences about an earlier year are not findings. Use this list to find pages, then read them.

<details><summary>47 sentences</summary>

- p. 6 — • risks related to acquisitions or dispositions, including the acquisition of Precor; • risks related to expansion into international markets; • disruptions or failures of information technology systems, websites; • risks related to payment processing, cybersecurity or data privacy; • risks related to the Peloton App and its ability to work with a range of mobile and streaming technologies, systems, networks, and standards; • our ability to effectively price and market our Connected Fitness Products and subscriptions and our limited operating history with which to predict the profitability of our subscription model; • any inaccuracies in operational and business metrics or forecasts of market growth; • our ability to maintain effective internal control over financial and management systems and remediate material weaknesses; • impacts from warranty claims or product returns; • our ability to maintain, protect, and enhance our intellectual property; • our ability to stay in compliance with laws and regulations that currently apply or become applicable to our business both in the United States and internationally; • our reliance on third parties for computing, storage, processing and similar services and delivery and installation of our products; • our ability to attract and retain highly skilled personnel and maintain our culture; • risks related to our common stock and indebtedness; and • those risks and uncertainties described in the sections titled “Management’s Discussion and Analysis of Financial Condition and Results of Operations” in Part II, Item 7 and “Risk Factors” in Part I, Item 1A of this Annual Report on Form 10-K, as such factors may be updated in our filings with the Securities and Exchange Commission (the “SEC”). *(elsewhere)*
- p. 45 — We have identified material weaknesses in our internal control over financial reporting, and if our remediation of such material weaknesses is not effective, or if we fail to develop and maintain an effective system of disclosure controls and internal control over financial reporting, our ability to produce timely and accurate financial statements or comply with applicable laws and regulations could be impaired. *(Item 1A, never decides D5)*
- p. 45 — In the course of preparing our financial statements for fiscal 2021, fiscal 2022 and fiscal 2023, we identified material weaknesses in our internal control over financial reporting. *(Item 1A, never decides D5)*
- p. 45 — A material weakness is a deficiency, or combination of deficiencies, in internal control over financial reporting, such that there is a reasonable possibility that a material misstatement of the annual or interim financial statements will not be prevented or detected on a timely basis. *(Item 1A, never decides D5)*
- p. 45 — In the course of preparing our financial statements for fiscal 2023, we identified a material weakness related to information technology general controls (“ITGCs”) in the area of user access over a certain information technology system specific to Precor. *(Item 1A, never decides D5)*
- p. 45 — We have concluded that this material weakness arose because we did not design and maintain sufficient user access controls to ensure appropriate segregation of duties and adequately restrict user and privileged access to a financial application, programs, and data to appropriate Company personnel. *(Item 1A, never decides D5)*
- p. 45 — The material weakness that we identified in fiscal 2021 and 2022 related to reporting involving inventory; an additional material weakness we identified in fiscal 2022 related to controls that validate the inputs and assumptions used in our impairment testing. *(Item 1A, never decides D5)*
- p. 45 — We have concluded that these material weaknesses arose because our controls were not effectively designed, documented and maintained to (i) verify that our physical inventory counts were correctly counted and communicated; and (ii) apply fair value measurements and validate the inputs and assumptions used in our impairment testing for reporting in our financial statements. *(Item 1A, never decides D5)*
- p. 45 — To address our material weaknesses, we have made changes to our program and controls as set forth in Part II, Item 9A “Controls and Procedures.” Unless otherwise described in Part II, Item 9A “Controls and Procedures”, we will not be able to fully remediate these material weaknesses until these steps have been completed and have been operating effectively for a sufficient period of time. *(Item 1A, never decides D5)*
- p. 45 — Furthermore, we cannot assure you that the measures we have taken to date, and actions we may take in the future, will be sufficient to remediate the control deficiencies that led to our material weakness in our internal control over financial reporting or that they will prevent or avoid potential future material weaknesses. *(Item 1A, never decides D5)*
- p. 45 — Ineffective disclosure controls and procedures and internal control over financial reporting could also cause investors to lose confidence in our reported financial and other information, which would likely have a negative effect on the trading price of our Class A common stock. *(Item 1A, never decides D5)*
- p. 46 — In the course of preparing our financial statements for fiscal 2023, we identified a material weakness in our internal control over financial reporting related to Precor ITGCs. *(Item 1A, never decides D5)*
- p. 46 — Previously, in fiscal 2021 and 2022, we had identified a material weakness related to controls around the existence, completeness, and valuation of inventory. *(Item 1A, never decides D5)*
- p. 46 — If, in the future, we have a material weakness or deficiencies in our internal control over financial reporting, we may 24 *(Item 1A, never decides D5)*
- p. 47 — See “— We have identified material weaknesses in our internal control over financial reporting, and if our remediation of such material weaknesses is not effective, or if we fail to develop and maintain an effective system of disclosure controls and internal control over financial reporting, our ability to produce timely and accurate financial statements or comply with applicable laws and regulations could be impaired.” Pursuant to Sections 302 and 404 of the Sarbanes-Oxley Act, our independent registered public accounting firm has provided an attestation report regarding our internal control over financial reporting. *(Item 1A, never decides D5)*
- p. 57 — Violations of applicable privacy laws or cybersecurity incidents could impact our business in a number of ways, such as a temporary suspension of some or all of our operating and/or information systems, damage our reputation, our relationships with customers, suppliers, vendors, and service providers and the Peloton brand and could result in lost data, lost sales, increased insurance premiums, substantial breach-notification and other remediation costs and lawsuits, as well as adversely affect results of operations. *(Item 1A, never decides D5)*
- p. 115 — The amount of a refund customers are eligible to receive may differ based on the status of an approved remediation of the issue driving the recall, and the age of the Connected Fitness product being returned. *(elsewhere)*
- p. 124 — In our opinion, because of the effect of the material weaknesses described below on the achievement of the objectives of the control criteria, Peloton Interactive, Inc. (the Company) has not maintained effective internal control over financial reporting as of June 30, 2023, based on the COSO criteria. *(auditor's report)*
- p. 124 — A material weakness is a deficiency, or combination of deficiencies, in internal control over financial reporting, such that there is a reasonable possibility that a material misstatement of the company’s annual or interim financial statements will not be prevented or detected on a timely basis. *(auditor's report)*
- p. 124 — The following material weaknesses have been identified and included in management’s assessment. *(auditor's report)*
- p. 124 — Management has identified a material weakness in the Company’s inventory process. *(auditor's report)*
- p. 124 — Management has also identified a material weakness associated with ineffective user access controls over an information technology system that supports the Company’s financial reporting process. *(auditor's report)*
- p. 124 — Consequently, automated and manual business process controls that rely upon information from the affected system were also deemed ineffective. *(auditor's report)*
- p. 124 — These material weaknesses were considered in determining the nature, timing and extent of audit tests applied in our audit of the 2023 consolidated financial statements, and this report does not affect our report dated August 23, 2023, which expressed an unqualified opinion thereon. *(auditor's report)*
- p. 124 — Our audit included obtaining an understanding of internal control over financial reporting, assessing the risk that a material weakness exists, testing and evaluating the design and operating effectiveness of internal control based on the assessed risk, and performing such other procedures as we considered necessary in the circumstances. *(auditor's report)*
- p. 182 — As described below, we have identified a material weakness in our internal control over financial reporting related to controls around the existence, completeness, and valuation of inventory and have identified a new material weakness related to information technology general controls (“ITGCs”) in the area of user access over a certain information technology system specific to Precor. *(Item 9A)*
- p. 182 — Solely as a result of these material weaknesses, our Chief Executive Officer and Chief Financial Officer concluded that our disclosure controls and procedures were not effective as of June 30, 2023. *(Item 9A)*
- p. 182 — Based on that evaluation, our management concluded that our internal control over financial reporting was not effective as of June 30, 2023 because of the material weaknesses described below. *(Item 9A)*
- p. 182 — Inventory and ITGCs Material Weaknesses and Remediation Plans A material weakness is a deficiency, or a combination of deficiencies, in internal control over financial reporting such that there is a reasonable possibility that a material misstatement of a company’s annual or interim consolidated financial statements will not be prevented or detected on a timely basis. *(Item 9A)*
- p. 182 — “Controls and Procedures” of our Annual Reports on Form 10-K for the fiscal years ended June 30, 2021 and June 30, 2022, we have identified a material weakness in our internal control over financial reporting related to controls around the existence, completeness, and valuation of inventory. *(Item 9A)*
- p. 182 — During the fiscal year ended June 30, 2023, management has continued its enhancements to the Company’s inventory management process related to the existence, completeness and valuation of inventory and has made further progress in the implementation of the remediation efforts, including: • Increased frequency of the periodic inventory physical count process at our distribution centers and final mile locations; • Increased accuracy of periodic inventory count at all third-party logistics service providers through increased communication, oversight of their inventory management policies and procedures, and higher partner accountability when dealing with errors; • Increased operational accuracy of inventory cycle count processes; • Improved the timeliness and accuracy of transactional processing between Peloton and third-party service providers and increased the accuracy of inventory data across Peloton internal systems, Peloton warehouses, and third-party providers; • Consolidation of our inventory network and reduced our inventory exposure to locations with historically high physical count inaccuracy; and • Enhancements to training of standard operating procedures and internal controls to key stakeholders within the supply chain, logistics, and inventory processes. *(Item 9A)*
- p. 182 — While management has improved the periodic inventory physical count accuracy across locations and has made progress throughout the fiscal year ended June 30, 2023 towards the remediation of the material weakness, including the implementation of a number of operational enhancements to our inventory management process as outlined above, additional time is required to complete the material weakness remediation work, as management needs to ensure the sustainability of the design and operational effectiveness of recently implemented controls. *(Item 9A)*
- p. 182 — In addition, as part of remediation effort, we may deem it necessary to implement additional controls, such as enhancements to cycle counts controls and systematic reconciliations between warehouse management and Peloton enterprise resource planning systems. *(Item 9A)*
- p. 182 — We believe the steps discussed above will be effective in the remediation of the material weakness, but these remediation steps currently remain ongoing. *(Item 9A)*
- p. 182 — As a result, we have not yet fully remediated the material weakness relating to controls around the existence, completeness, and valuation of inventory. *(Item 9A)*
- p. 182 — We concluded this material weakness did not result in any material misstatements in our financial statements or disclosures in any of the fiscal years ended June 30, 2021, 2022 or 2023. *(Item 9A)*
- p. 183 — In addition, in connection with our assessment of the effectiveness of internal control over financial reporting as of June 30, 2023, we identified a material weakness related to ITGCs in the area of user access over a certain information technology system specific to Precor. *(Item 9A)*
- p. 183 — Automated and manual business process controls that are dependent on the affected ITGCs were also deemed ineffective because they could have been adversely affected to the extent that they rely upon information and configurations from the affected IT system. *(Item 9A)*
- p. 183 — In order to remediate this material weakness, we are implementing the following measures: 106 *(Item 9A)*
- p. 184 — • rationalization of access privileges for all system users and critical transactions based • on job responsibilities considering segregation of duties; • limiting excess rights and access for all system users; • implementation of controls that require periodic re-evaluation of user access privileges, including administrative access; • engaging an accounting advisory firm to assist with the documentation, evaluation, remediation and testing of our internal control over financial reporting based on the criteria established in Internal Control - Integrated Framework (2013) issued by the Committee of Sponsoring Organizations (COSO) of the Treadway Commission; and • training of relevant personnel on the design and operation of our internal controls over financial reporting. *(Item 9A)*
- p. 184 — Additional or modified measures may also be required to remediate the material weaknesses. *(Item 9A)*
- p. 184 — We will not be able to conclude that we have completely remediated the material weaknesses until the applicable controls are fully implemented and operate for a sufficient period of time and management has concluded, through formal testing, that the remediated controls are operating effectively. *(Item 9A)*
- p. 184 — We concluded with respect to each of the inventory and ITGCs-related material weaknesses described above that these material weaknesses did not result in any material misstatements in our financial statements or disclosures in any of the fiscal years ended June 30, 2021, 2022 or 2023. *(Item 9A)*
- p. 184 — Remediation of Previously Disclosed Material Weakness As previously reported in Part II, Item 9A. *(Item 9A)*
- p. 184 — “Controls and Procedures” of our Annual Report on Form 10-K for the fiscal year ended June 30, 2022, in connection with our assessment of the effectiveness of internal control over financial reporting as of June 30, 2022, we identified control deficiencies relating to (i) the design of our controls associated with the application of fair value measurements pertaining to goodwill and long-lived asset impairment analyses and (ii) evidence of the review supporting the validation of the inputs and assumptions used in our goodwill and long-lived asset impairment testing and restructuring assessment, which deficiencies in the aggregate, represented a material weakness in our internal control over financial reporting. *(Item 9A)*
- p. 184 — We have completed execution of our remediation plan for this material weakness and, as of June 30, 2023, successfully remediated this material weakness by implementing the following measures: • Enhanced the design of our controls and implemented guidelines setting forth specific requirements for documenting our procedures for validating the data used in our impairment analysis and restructuring assessment. • Implemented additional review and analysis procedures to validate compliance with our guidelines and our policies outlining the application fair value in accounting processes when required, including steps to improve the operation and monitoring of control activities and procedures associated with our impairment assessments; and • Hiring additional resources to effectively implement additional review and analysis procedures over the assumptions, inputs, and methodologies. *(Item 9A)*
- p. 184 — Changes in Internal Control over Financial Reporting Other than the completed and ongoing remediation efforts described above, there were no changes in our internal control over financial reporting (as defined in Rules 13a-15(f) and 15d-15(f) under the Exchange Act) during the three months ended June 30, 2023 that have materially affected, or are reasonably likely to materially affect, our internal control over financial reporting. *(Item 9A)*

</details>
