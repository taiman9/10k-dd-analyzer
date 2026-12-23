# D3 labeling worksheet — Carvana FY2022

- **Filing:** `data/filings/cvna-20221231.pdf` — FY2022 (year ended December 31, 2022)
- **Filing SHA-256:** `ab35659411bad5ebfdd19b76420a3af5871299bb46054a32de2279617dbd0982`
- **Rubric version:** `v1`
- **Built by:** `python -m src.evaluation.d3_worksheets` — deterministic extraction; no model was used

## How to use this worksheet

1. Read sections A and B below in full. Use section C only as a pointer to other pages worth checking.
2. Log every legal or regulatory matter you find in the matter log, with its PDF page.
3. Apply the rubric literally to each matter, then give the overall rating: the highest level any matter reaches.
4. Rate only what the filing discloses — not news, later events or anything you know from elsewhere.
5. If the rubric does not give a clear answer, **stop and write it under Ambiguities.** Rubric fixes happen before v1 is frozen, and never after seeing agent output.
6. Do this before looking at any agent output for D3.

## Reference: 10% of consolidated current assets (criterion M-c)

Balance sheet, PDF p. 83 — units: (In millions, except number of shares, which are reflected in thousands, and par values)

```text
Total current assets 4,594  4,892
```

Confirm which column is the fiscal year-end being rated, then fill in:

- Total current assets (current year): `$4,594 million (December 31, 2022, the first column)`
- 10% line: `$459.4 million`

## D3 rubric (v1)

**HIGH:** One or more of: (a) a named governmental authority is a party to a proceeding disclosed in Item 3 or the contingencies note, with a quantified monetary sanction, penalty or settlement; (b) an active, named federal investigation described with company-specific detail (Item 105 specificity standard), in Item 1A or elsewhere; (c) an accrual (reserve) recorded for a specific, identified legal or regulatory proceeding, with its amount stated (ASC 450-20 'probable'). SCOPE for every criterion: matters pending at fiscal year-end, or resolved during the fiscal year with a sanction, settlement or judgment against the company. A government body acting only as the forum for a private dispute (a court, or the ITC in a private Section 337 complaint) is not a governmental party. Product warranty, return and recall cost reserves are operating estimates, not accruals for legal proceedings, and do not meet (c).

**MEDIUM:** No HIGH condition, AND one or more of: (a) a specific pending legal or regulatory matter (named case, party or proceeding) is described in Item 3 or the contingencies note without an accrual — this is the ASC 450-20-50-3/50-4 disclosure, and it qualifies whether or not the words 'reasonably possible' appear, including when the filing says the loss, its probability or its amount cannot be estimated — unless the filing states that the likelihood of loss is remote; (b) a named governmental authority in connection with an early-stage or informal inquiry, with no formal action and no quantified sanction (an unnamed reference such as 'responding to requests from government agencies' does not qualify); (c) a civil damages proceeding, not accrued, in which the quantified amount claimed exceeds 10% of consolidated current assets (the Item 103(b)(2) line). The HIGH scope rule applies.

**LOW:** No HIGH or MEDIUM condition, AND the retrieved passages include where specific matters would be listed: the legal / litigation section of the commitments and contingencies note, or an Item 3 that itself states the company is not party to any material pending legal proceedings without referring to the notes. Item 3 and the contingencies note describe no specific pending legal or regulatory matter beyond generic ordinary-course language (for example 'no material pending litigation or claims'), and the filing names no government investigation with company-specific detail. Matters resolved before the fiscal year, and matters resolved during it in the company's favour with no loss, do not count.

## Glossary

- **Accrual / "accrued"** (ASC 450-20): the company has recorded an expected loss as a liability because it judges the loss *probable* and can estimate it. Look for "we accrued", "recorded a liability", "an accrual of $X", "included in accrued liabilities".
- **Probable / reasonably possible / remote** (ASC 450-20): the three likelihood tiers. *Probable* = likely → accrue. *Reasonably possible* = more than slight but less than likely → disclose, no accrual. Look for "a loss is reasonably possible", "estimate of the possible loss or range of loss", "cannot reasonably estimate". *Remote* = slight → no disclosure required.
- **Governmental authority**: a federal, state or foreign agency or official acting as a party — e.g. SEC, Department of Justice, FTC, CPSC, CFPB, a state attorney general or DMV, a foreign regulator.
- **Monetary sanction**: a fine, civil penalty, disgorgement or settlement amount payable to a government party.
- **Formal action vs. informal inquiry**: formal = a filed complaint, subpoena, civil investigative demand (CID), consent order or other compulsory step; informal = a voluntary request for information or an "inquiry" with no compulsory step.
- **Class action / derivative suit**: a private suit on behalf of a group of shareholders or customers (class action), or by a shareholder on the company's behalf against its officers (derivative). Private, not governmental.
- **Consolidated current assets**: the balance sheet's "Total current assets". Item 103(b)(2) uses 10% of it as the line below which a damages claim need not be disclosed; the D3 rubric uses it for criterion M-c. Claims raising largely the same issues are added together.
- **Item 105 company-specific**: a risk factor that names the actual agency and matter ("the CPSC is investigating our Tread+ treadmill"), as opposed to generic language ("we may become subject to investigations").

## Matter log (you fill this in)

> **Draft by Claude Code (model `claude-opus-5-5`), 2026-12-23, at the owner's request.** Reviewed and confirmed by Taiman Siddiqui on 2026-12-23. This is a model-drafted reading checked by a person, not an independent human reading. D3 has no external source to check a label against, so a drafted D3 label is a model's reading of the rubric.

| # | Matter (short name) | PDF page(s) | Counterparty | Amount stated | ASC 450-20 | Stage | Criterion |
|---|---|---|---|---|---|---|---|
| 1 | In re Carvana Co. Securities Litigation (D. Ariz., CV-22-2126) | 125 | PRIVATE | NONE | NOT STATED | FORMAL | M-a |
| 2 | City of Warwick Retirement System v. Carvana Co. (Maricopa County Superior Court, CV2022-013054) | 125 | PRIVATE | NONE | NOT STATED | FORMAL | M-a |
| 3 | In re Carvana Co. Stockholders Litigation (Del. Ch., 2020-0415) | 125 | PRIVATE | NONE | NOT STATED | FORMAL | M-a |
| 4 | Neal Vestal v. Carvana Co. (Del. Ch., 2022-0609) | 125 | PRIVATE | NONE | NOT STATED | FORMAL | M-a |
| 5 | Taiae Bradley v. Carvana, LLC (E.D. Pa., 2:22-cv-02525) | 125 | PRIVATE | NONE | NOT STATED | FORMAL | M-a |
| 6 | Dana Jennings, et al. v. Carvana, LLC (E.D. Pa., 5:21-cv-05400) | 125 | PRIVATE | NONE | NOT STATED | FORMAL | M-a |
| 7 | Mountaineer Motors of Lenoir, LLC v. Carvana, LLC (W.D.N.C., 5:22-cv-00171) | 125 | PRIVATE | NONE | NOT STATED | FORMAL | M-a |
| 8 | Requests from unnamed government agencies | 125 | GOV: unnamed | NONE | NOT STATED | UNCLEAR | none — the rubric excludes unnamed references for M-b |

| Column | Allowed values |
|---|---|
| Counterparty | `GOV: <which authority>` · `PRIVATE` · `BOTH` |
| Amount stated | `SANCTION $x` · `SETTLEMENT $x` · `ACCRUED $x` · `CLAIMED $x` · `RANGE $x–$y` · `NONE` |
| ASC 450-20 | `ACCRUED` · `REASONABLY POSSIBLE` · `REMOTE` · `NOT STATED` |
| Stage | `FORMAL` · `INFORMAL` · `SETTLED` · `DISMISSED` · `UNCLEAR` |
| Criterion | `H-a` · `H-b` · `H-c` · `M-a` · `M-b` · `M-c` · `none` — letters match the rubric's (a)/(b)/(c) |

## Verdict (you fill this in)

- **Rating:** MEDIUM
- **Deciding criterion:** M-a — named pending cases in the contingencies note, with no accrual
- **Deciding passage (verbatim):** "These disputes include, but are not limited to, In re Carvana Co. Securities Litigation, United States District Court for the District of Arizona (Case No. CV-22-2126-PHX-MTL); […]" and "It is not possible to determine the probability of loss or estimate damages, if any, for any of the above matters, and therefore, the Company has not established reserves for any of these proceedings."
- **PDF page:** 125–126
- **Ambiguities — places the rubric did not give a clear answer:** (1) The note lists the seven cases by name and court only; it describes the allegations collectively (securities and antitrust laws, stockholders' rights, titling and registration), not case by case. The rubric's M-a needs only a named case, so each qualifies. (2) "The Company believes the claims in these matters are not material or are without merit" is not a statement that the likelihood of loss is remote, so M-a's remote exception does not apply. (3) "The Company also continues to work closely with government agencies to respond to their requests" names no agency, which the rubric says does not meet M-b; Item 1A's "Regulators in jurisdictions in which we have a dealer license have in the past … impose[d] economic fines, suspend[ed] or revoke[d] our license" (p. 29) and the 2022 title-and-registration complaints (p. 24) name no authority, so they meet neither H-b nor M-b. (4) No amount is claimed in any case, so M-c cannot apply.
- **Labeled by / date:** Drafted by Claude Code (`claude-opus-5-5`), 2026-12-23. Reviewed and confirmed by: Taiman Siddiqui, 2026-12-23 (signed by Claude Code at their instruction)

## Source A: Item 3 — Legal Proceedings (verbatim)

Heading found: `ITEM 3. LEGAL PROCEEDINGS.` — PDF p. 55

```text
ITEM 3. LEGAL PROCEEDINGS.
From time to time, we are involved in various claims and legal actions that arise in the ordinary course of business. Although the results of
litigation and claims cannot be predicted with certainty, we do not believe that the ultimate resolution of these actions will have a material
adverse effect on our financial position, results of operations, liquidity, and capital resources.
Future litigation may be necessary to defend ourselves and our partners by determining the scope, enforceability, and validity of third-party
proprietary rights or to establish our proprietary rights. The results of any current or future litigation cannot be predicted with certainty, and
regardless of the outcome, litigation can have an adverse impact on us because of defense and settlement costs, diversion of management
resources, and other factors. For more information, see “Legal Matters” in Note 17 — Commitments and Contingencies, included in Part II, Item
8, Financial Statements, of this Annual Report on Form 10-K.
```

## Source B: Commitments and Contingencies note (verbatim)

Heading found: `NOTE 17 — COMMITMENTS AND CONTINGENCIES` — PDF pp. 125–126

```text
NOTE 17 — COMMITMENTS AND CONTINGENCIES
Accrued Limited Warranty
As part of its retail strategy, the Company provides a 100-day or 4,189-mile limited warranty to customers to repair certain broken or
defective components of each used vehicle sold. As such, the Company accrues for such repairs based on actual claims incurred to-date and
repair reserves based on historical trends. The liability was $19 million and $16 million, as of December 31, 2022 and 2021, respectively, and is
included in accounts payable and other accrued liabilities in the accompanying consolidated balance sheets.
Purchase Obligations
The Company has purchase obligations for certain customary services related to operating a wholesale auction business of $168 million in
aggregate over the next six years, as of December 31, 2022. These purchase obligations are recorded as liabilities when the services are rendered.
Legal Matters
From time to time, the Company is involved in various claims and legal actions that arise in the ordinary course of business for a publicly
traded auto retail and e-commerce company. For example, the Company is currently a party to legal and regulatory disputes, including putative
class action and shareholder derivative lawsuits, alleging, among other things, the violation of federal securities and antitrust laws and state laws
regarding stockholders' rights and the titling and registration of vehicles sold to its customers. These disputes include, but are not limited to, In re
Carvana Co. Securities Litigation, United States District Court for the District of Arizona (Case No. CV-22-2126-PHX-MTL); City of Warwick
Retirement System v. Carvana Co., et al., Maricopa County, Arizona Superior Court (Case No. CV2022-013054); In re Carvana Co.
Stockholders Litigation, Delaware Chancery Court (Case No. 2020-0415-KSJM); Neal Vestal v. Carvana Co., et al., Delaware Chancery Court
(Case No. 2022-0609-KSJM); Taiae Bradley v. Carvana, LLC, United States District Court for the Eastern District of Pennsylvania (Case No.
2:22-cv-02525-MMB); Dana Jennings, et al. v. Carvana, LLC, United States District Court for the Eastern District of Pennsylvania (Case No.
5:21-cv-05400-EGS); and Mountaineer Motors of Lenoir, LLC v. Carvana, LLC, et al., United States District Court for the Western District of
North Carolina (Case No. 5:22-cv-00171).
The Company believes the claims in these matters are not material or are without merit and intends to defend the matters vigorously. The
Company also continues to work closely with government agencies to respond to their requests. It is not possible to determine the probability of
loss or estimate damages, if any, for any of the above matters, and therefore, the
121
[PDF p. 126]
CARVANA CO. AND SUBSIDIARIES
NOTES TO CONSOLIDATED FINANCIAL STATEMENTS
(Continued)
Company has not established reserves for any of these proceedings. If the Company determines that a loss is both probable and reasonably
estimable, the Company will record a liability, and, if the liability is material, disclose the amount of the liability reserved. If an unfavorable
ruling or development were to occur, there exists the possibility of a material adverse impact on the Company's business, results of operations,
financial condition or cash flows.
Future litigation may be necessary to defend the Company and its partners by determining the scope, enforceability and validity of third
party proprietary rights or to establish its proprietary rights. The results of any current or future litigation cannot be predicted with certainty, and
regardless of the outcome, litigation can have an adverse impact on the Company because of defense and settlement costs, diversion of
management resources, and other factors.
```

## Source C: enforcement keyword hits elsewhere in the filing (pointer only)

Sentences anywhere in the filing containing investigation or enforcement terms. **Not exhaustive and not a list of matters:** generic Item 1A risk language matches too. Use it to find pages worth reading, then log matters from the PDF itself.

<details><summary>28 sentences</summary>

- p. 4 — Examples of forward-looking statements include, among others, statements we make regarding: • expectations relating to the used car market and our industry; • macroeconomic conditions, economic slowdown or recessions; • future financial position; • business strategy; • budgets, projected costs, and plans; • future industry growth; • financing sources; • short-and long-term liquidity; • the impact of litigation, government inquiries, and investigations; and • all other statements regarding our intent, plans, beliefs, or expectations or those of our directors or officers.
- p. 18 — The regulatory bodies that regulate our business include at the federal level: the Consumer Financial Protection Bureau, the Federal Trade Commission, the United States Department of Transportation, the Occupational Health and Safety Administration, the Department of Justice, and the Federal Communications Commission; at the state level: various state dealer licensing authorities, state consumer protection agencies including state attorney general offices, and state financial regulatory agencies; and at the municipal level our business is regulated by various municipal authorities covering licensing, zoning, occupancy, and tax obligations.
- p. 18 — In certain other states, we have elected to obtain a vehicle dealer license to maximize operational flexibility and efficiency and invest in relationships with state regulators.
- p. 18 — In certain other states, we have chosen to obtain such a license to invest in relationships with state regulators.
- p. 19 — Risks Related to Our Business • risks related to the larger automotive ecosystem, including consumer demand, global supply chain challenges, and other macroeconomic issues; • COVID-19 and other future epidemics and public health crises; • our ability to raise additional capital; • our history of losses and ability to maintain profitability in the future; • our ability to effectively manage our historical rapid growth; • our ability to maintain customer service quality and reputational integrity and enhance our brand; • the seasonal and other fluctuations in our quarterly operating results; • our relationship with DriveTime and its affiliates; • our ability to compete in the highly competitive industry in which we participate; • the changes in prices of new and used vehicles; • our ability to acquire desirable inventory; • our ability to sell our inventory expeditiously; • our access to structured finance, securitization, or derivative markets at competitive rates and in sufficient amounts; • our dependence on the sale of automotive finance receivables for a substantial portion of our gross profits; • our reliance on credit data for the automotive finance receivables we sell; • our ability to successfully market and brand our business; • our reliance on internet searches to drive traffic to our website and mobile application; • our ability to comply with the laws and regulations to which we are subject; • the changes in the laws and regulations to which we are subject; • our ability to comply with the Telephone Consumer Protection Act of 1991; • the evolution of regulation of the internet and e-commerce; • our ability to grow complementary product and service offerings; • the geographic concentration where we provide services and recondition and store vehicle inventory; • our ability to obtain affordable inventory insurance; • our ability to maintain adequate relationships with the lenders that finance our vehicle inventory purchases; • our reliance on our proprietary credit scoring model in the forecasting of loss rates; • our reliance on internal and external logistics to transport our vehicle inventory; • risks associated with the construction and operation of our inspection and reconditioning centers, hubs and vending machines, including our dependence on one supplier for construction and maintenance for our vending machines; • our ability to finance inspection and reconditioning centers and vending machines; • our ability to protect the personal information and other data that we collect, process and store; • disruptions in availability and functionality of our website and mobile application; • our ability to protect our intellectual property, technology, and confidential information; • our ability to defend against intellectual property disputes; • our ability to comply with the terms of open source licenses; • conditions affecting vehicle manufacturers, including manufacturer recalls; • our reliance on third party technology to complete critical business functions; • our dependence on key personnel to operate our business; • our minority equity investment in Root, Inc. which may result in us receiving or retaining less than the amount of benefit we otherwise expect to receive from such investment; • the diversion of management’s attention and other disruptions associated with potential future acquisitions and strategic initiatives; and • the legal proceedings to which we may be subject in the ordinary course of business. 16
- p. 25 — Other factors that cause our quarterly results to fluctuate include, without limitation: • fluctuations in consumer demand, vehicle supply, and labor supply due to macroeconomic conditions; • the timing of our sales of our finance receivables; • our ability to attract new customers; • changes in the competitive dynamics of our industry; • the regulatory environment; • expenses associated with unforeseen quality issues and manufacturer recalls; • the speed, persistence, and aggregate level of inflation; • the pace and level of rising benchmark interest rates; and • litigation or other claims against us.
- p. 29 — Regulators in jurisdictions where our customers reside but in which we do not have a dealer or financing license could require that we obtain a license or otherwise comply with various state regulations, and may seek to impose punitive fines for operating without a license or demand we seek a license in those jurisdictions, any of which may inhibit our ability to do business in those jurisdictions, increase our operating expenses and adversely affect our financial condition and results of operations.
- p. 29 — Regulators in jurisdictions in which we have a dealer license have in the past, and may in the future, impose economic fines, suspend or revoke our license, or otherwise preclude us from buying or selling vehicles using our current business model, any of which could have a material adverse effect on our growth, results of operations, and financial condition.
- p. 30 — Regulatory authorities could take remedial action including imposing fines, suspending, or shutting down our in￾house transportation operations.
- p. 30 — The violation of any of these laws or regulations could result in administrative, civil, or criminal penalties or in a cease-and-desist order against some or all of our business activities, any of which could damage our reputation and have a material adverse effect on our business, sales, and results of operations.
- p. 30 — Additionally, even an allegation that we violated these laws, by regulators, competitors, individuals, or consumers, could result in costly litigation with uncertain results.
- p. 30 — The enactment of new laws and regulations or the interpretation of existing laws and regulations in an unfavorable way may affect the operation of our business, directly or indirectly, which could result in substantial regulatory compliance costs, civil or criminal penalties, including fines, adverse publicity, decreased revenues, and increased expenses.
- p. 30 — Statutory penalties for TCPA violations range from $500 to $1,500 per violation, which has been interpreted to mean per phone call or text.
- p. 30 — While we have implemented processes and procedures to comply with the TCPA, if we or those services we rely on for data fail to adhere to or successfully implement appropriate processes and procedures in response to existing or future regulations, it could result in legal and monetary liability, fines, penalties, or damage to our reputation in the marketplace.
- p. 33 — As a result, we are exposed to risks associated with the transportation industry such as weather, traffic patterns, gasoline prices, recalls affecting our vehicle fleet, local and federal regulations, vehicular crashes, insufficient internal capacity, rising prices of transportation vendors, fuel prices, taxes, license and registration fees, insurance premiums, self-insurance levels, difficulty in recruiting and retaining qualified drivers, disruption of our technology systems, equipment supply, equipment quality, and increasing equipment and operational costs.
- p. 33 — We are required to obtain approvals, permits, and licenses from state regulators and local municipalities to construct and operate our IRCs and vending machines.
- p. 34 — Regulations such as the CCPA can expose us to investigations and enforcement actions by regulatory authorities and claims from individuals potentially resulting in penalties and significant legal liability, if our data management and information technology security efforts are inadequate or even alleged to be inadequate.
- p. 34 — In addition, cybersecurity has become a top priority for regulators around the world, and some jurisdictions have enacted laws requiring companies to notify individuals of data security breaches involving certain types of personal data.
- p. 34 — Any failure or perceived failure by us to comply with our privacy policies, our privacy- or cybersecurity-related obligations to consumers, employees, or other third parties, or our privacy- or cybersecurity-related legal obligations, or any compromise generally of security that results in the unauthorized release or transfer of sensitive information, which may include personally identifiable information or other customer or employee data, may result in governmental enforcement actions, litigation, provision of required notifications to consumers, regulators, or other authorities, or public statements against us by consumer advocacy groups or others and could cause consumers, employees, commercial partners, securitization or real estate investors, and receivable or real estate financing partners to lose trust in us, which could have an adverse effect on our business.
- p. 37 — Our business is sensitive to conditions affecting automotive manufacturers, including manufacturer recalls.
- p. 37 — Manufacturer recalls are a common occurrence that have accelerated in frequency and scope in recent years.
- p. 37 — Recalls and the increased regulatory scrutiny surrounding selling used vehicles with open safety recalls could adversely affect used vehicle sales or valuations, could cause us to temporarily remove vehicles from inventory, could cause us to sell affected vehicles at a loss, could force us to incur increased costs, and could expose us to litigation and adverse publicity related to the sale of recalled vehicles, which could have a material adverse effect on our business, financial condition, and results of operations.
- p. 38 — Legal claims could be asserted against us by individuals, either individually or through class actions, by governmental entities in civil or criminal investigations and proceedings or by other entities.
- p. 39 — These actions have in the past and could in the future expose us to adverse publicity and to substantial monetary damages and legal defense costs, injunctive relief and criminal and civil fines and penalties, including but not limited to suspension or revocation of licenses to conduct business.
- p. 45 — Effective as of December 24, 2016, "risk retention" rules promulgated by U.S. federal regulators under the Dodd-Frank Act (the "Risk Retention Rules") require a "securitizer" or "sponsor" of a securitization transaction to retain, directly or through a "majority-owned affiliate" (each defined in the Risk Retention Rules), in one or more prescribed forms, at least 5% of the credit risk of the securitized assets.
- p. 106 — Prepayments may be made without incurring a premium or penalty.
- p. 108 — Certain of these covenants may be suspended if any 104
- p. 125 — The Company also continues to work closely with government agencies to respond to their requests.

</details>
