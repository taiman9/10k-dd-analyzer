# D3 labeling worksheet — Shopify FY2025

- **Filing:** `data/filings/shop-20251231.pdf` — FY2025 (year ended December 31, 2025)
- **Filing SHA-256:** `6368a3ddaa7fb47d26fbc68fe77ec62c293276fe4c1fdd2ffd8aaf8ac12a6176`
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

Balance sheet, PDF p. 85 — units: (In US $ millions, except share amounts)

```text
Current assets
Cash and cash equivalents 1,545 1,498
Marketable securities 4,233 3,981
Trade and other receivables, net 500 342
Loans and merchant cash advances, net 1,784 1,224
Other current assets 234 209
8,296 7,254
```

**This balance sheet prints the current-assets subtotal without a label** — it is the last line above. Confirm it equals the sum of the lines above it.

Confirm which column is the fiscal year-end being rated, then fill in:

- Total current assets (current year): `$8,296 million (December 31, 2025, the first column)`
- 10% line: `$829.6 million`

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
| 1 | Express Mobile, Inc. patent suit (D. Del.; Court of Appeals) | 115 | PRIVATE | NONE (a $55M liability recorded in 2022 was reversed in 2024) | NOT STATED | DISMISSED | none — resolved during FY2025 in the company's favour (appeal dismissed, no infringement), no loss |

| Column | Allowed values |
|---|---|
| Counterparty | `GOV: <which authority>` · `PRIVATE` · `BOTH` |
| Amount stated | `SANCTION $x` · `SETTLEMENT $x` · `ACCRUED $x` · `CLAIMED $x` · `RANGE $x–$y` · `NONE` |
| ASC 450-20 | `ACCRUED` · `REASONABLY POSSIBLE` · `REMOTE` · `NOT STATED` |
| Stage | `FORMAL` · `INFORMAL` · `SETTLED` · `DISMISSED` · `UNCLEAR` |
| Criterion | `H-a` · `H-b` · `H-c` · `M-a` · `M-b` · `M-c` · `none` — letters match the rubric's (a)/(b)/(c) |

## Verdict (you fill this in)

- **Rating:** LOW
- **Deciding criterion:** LOW — no matter meets a HIGH or MEDIUM criterion
- **Deciding passage (verbatim):** "The Company currently has no material pending litigation or claims. The Company is not aware of any litigation matters or loss contingencies that would be expected to have a material adverse effect on the business, consolidated financial position, results of operations or cash flows."
- **PDF page:** 115
- **Ambiguities — places the rubric did not give a clear answer:** Express Mobile was resolved during the rated year ("In 2025, the U.S. Court of Appeals dismissed Express Mobile's appeal and affirmed there was no infringement by the Company"), in the company's favour with no loss, so LOW's rule says it does not count; the liability reversal was in 2024, the prior year. Item 1A's regulatory sentences (Source C) are generic and name no investigation. LOW's clause about "retrieved passages" concerns the agent's evidence; for a person reading the whole filing it is met by the note's Litigation and Loss Contingencies section (p. 115).
- **Labeled by / date:** Drafted by Claude Code (`claude-opus-5-5`), 2026-12-23. Reviewed and confirmed by: Taiman Siddiqui, 2026-12-23 (signed by Claude Code at their instruction)

## Source A: Item 3 — Legal Proceedings (verbatim)

Heading found: `Item 3: Legal Proceedings` — PDF p. 49

```text
Item 3: Legal Proceedings
The information set forth under “Note 17 — Commitments and Contingencies — Litigation and Loss Contingencies” to the
consolidated financial statements included in Part IV, Item 15 of this Annual Report on Form 10-K is incorporated herein by
reference.
```

## Source B: Commitments and Contingencies note (verbatim)

Heading found: `17. Commitments and Contingencies` — PDF p. 115

```text
17. Commitments and Contingencies
Unconditional Purchase Obligations
During the year ended December 31, 2024, the Company has entered into agreements where it commits to usage levels
related to third-party services with an annual minimum fixed unconditional purchase obligation of $200 million. The amount
of the minimum fixed and determinable portion of the unconditional purchase obligations over the next two years, as of
December 31, 2025, was $251 million.
Litigation and Loss Contingencies
From time to time, the Company may become a party to litigation and subject to claims incidental to the ordinary course of
business, including intellectual property claims, labor and employment claims and threatened claims, breach of contract
claims, tax and other matters.
The Company records accruals for loss contingencies when losses are probable and reasonably estimable. The Company
currently has no material pending litigation or claims. The Company is not aware of any litigation matters or loss
contingencies that would be expected to have a material adverse effect on the business, consolidated financial position,
results of operations or cash flows.
During the year ended December 31, 2024, the Company reversed the previously recorded liability of $55 million within
"General and administrative" in the consolidated statement of operations and comprehensive income, as a loss
contingency was no longer considered probable. The initial recognition of the liability in 2022 related to a jury in the U.S.
District Court for the District of Delaware returning a verdict finding that the Company infringed three web technology
patents owned by Express Mobile, Inc.. The Company filed a post-trial motion for judgment as a matter of law. In the year
ended December 31, 2024, the court granted that motion, vacating the jury verdict in its entirety and mooting the plaintiff's
motion for pre- and post-judgment interest. In 2025, the U.S. Court of Appeals dismissed Express Mobile's appeal and
affirmed there was no infringement by the Company.
```

## Source C: enforcement keyword hits elsewhere in the filing (pointer only)

Sentences anywhere in the filing containing investigation or enforcement terms. **Not exhaustive and not a list of matters:** generic Item 1A risk language matches too. Use it to find pages worth reading, then log matters from the PDF itself.

<details><summary>27 sentences</summary>

- p. 14 — Some jurisdictions have enacted laws requiring companies to notify individuals and regulators of data security breaches involving certain types of personal information and our agreements with certain merchants require us to notify them in the event of a security incident.
- p. 21 — Some jurisdictions have enacted laws requiring companies to notify individuals and government regulators of security breaches involving certain types of personal information and our agreements with certain merchants and partners require us to notify them in the event of certain security incidents.
- p. 21 — Our failure to comply with legal or contractual requirements around the privacy and security of personal information could lead to significant fines and penalties imposed by regulators, as well as claims by our merchants, their buyers or other relevant stakeholders.
- p. 21 — As a result, we could be subject to fines and higher transaction fees, we could face regulatory or other legal action and our merchants could end their relationships with us.
- p. 23 — Many jurisdictions have enacted laws requiring companies to notify individuals, customers or government regulators of data security breaches involving certain types of personal data and our agreements with certain merchants and partners require us to notify them in the event of a security incident.
- p. 23 — Any such notifications may be costly, could lead to negative publicity, scrutiny and/or fines from regulators and may cause our merchants to lose confidence in the effectiveness of our data security measures.
- p. 26 — If any of these suppliers violates laws or implements practices or standards regarded as unethical, corrupt or non-compliant, we could experience and have in the past experienced supply chain disruptions, government actions or fines, litigation, merchant and other stakeholder dissatisfaction and canceled orders, which may damage our reputation and impact our business operations.
- p. 27 — These risks include, but are not limited to: • greater difficulty in enforcing contracts, including our terms of service and other agreements; • burdens, complexity and potential delays involved with compliance with foreign laws and regulations and laws and regulations potentially applicable to international or cross-border operations including tariffs and customs, export controls, taxation, copyright, consumer protection, international trade, anti-money laundering, sanctions laws and data privacy and data localization laws that may require that merchant and buyer data and data of consumers with whom we have a direct relationship be stored and processed in a designated territory; • potentially restrictive actions by foreign governments or regulators, including actions that prevent or limit access to our platform, services, apps or websites and uncertainty regarding liability for services and content; • changes in trade or investment policies, treaties and tariffs (which may affect trade within North America as well as other countries); • difficulties in managing systems integrators and technology partners; • differing technology standards and different strategic priorities for merchants in various jurisdictions and costs and difficulties associated with localizing our platform and solutions including developing products in multiple languages and tailored for local preferences including challenges supporting our merchants as we implement new products and solutions to enable them to sell internationally; • changes in tax laws, including increased tax rates, new tax laws or revised interpretations of existing tax laws and precedents or adverse outcomes resulting from tax examinations; • increased financial accounting and reporting burdens and complexities and increased exposure in foreign jurisdictions with growing international operations; • different employee/employer relationships and different legal and statutory regimes, including more restrictive labor laws and regulatory environments and the existence of work councils and labor unions and statutory equity requirements; • difficulties in implementing appropriate systems, policies, benefits and compliance programs; • uncertain political and economic climates and increased exposure to global political, economic and social risks that may impact our operations or our merchants' operations and/or decrease consumer spending, in particular on goods, including the impact of global health emergencies, supply chain disruptions, trade disputes or tariffs, terrorism, war, natural disasters and other events; • lower levels of credit card usage and increased payment risks; • currency exchange rates and restrictions related to foreign exchange controls; • reduced or uncertain protection for intellectual property rights in some countries and risks associated with operating in locations with higher incidence of corruption or fraudulent business practices; • new and different sources of competition; • lower levels of consumer spending; and • restricted access to and/or lower levels of use of the internet.
- p. 29 — Such risks include: • we pay interchange and/or other fees on these transactions, which may increase our operating expenses; • if we are unable to maintain our chargeback rate at acceptable levels, or comply with other applicable network rules, our credit card fees may increase, we may receive fines from credit card networks, or credit card issuers may terminate their relationship with us or with particular merchants on our platform; • increased costs and diversion of management time and effort and other resources to deal with fraudulent transactions or chargeback disputes, which may increase in an economic downturn; • potential fraudulent or otherwise illegal activity by merchants, their buyers, developers, employees, consultants or third parties, in particular with respect to unauthorized account access and unauthorized transactions for Shopify Balance where funds cannot be recovered or transactions reversed, which could lead to increased costs, fines or liabilities for Shopify; • exposure to transaction losses on Shopify Payments, Shop Pay Installments and Shopify Balance as a result of unrecovered merchant transactions due to returns and disputes; • restrictions on funds or required reserves related to payments; and • compliance with evolving payment industry rules and legal requirements, including the Payment Card Industry Data Security Standard ("PCI-DSS").
- p. 29 — We are required by our payment processors to comply with payment card network operating rules and we have agreed to reimburse our payment processors for certain fees or fines they are assessed by payment card networks as a result of any rule violations by us or our merchants.
- p. 29 — In addition, we face the risk that one or more payment card networks or payment processors may, at any time, assess penalties against us, against our merchants, or terminate our ability to accept credit card payments or other forms of online payments from buyers, which would have an adverse effect on our business, financial condition and operating results.
- p. 29 — Such failure to comply may subject us to fines, penalties, damages, higher transaction fees and civil liability, and could eventually prevent us from processing or accepting payment cards or could lead to a loss of payment processor partners, even if there is no compromise of customer information.
- p. 30 — In the event that we are found to be in violation of any such legal or regulatory requirements, we may be subject to monetary fines or other penalties such as a cease and desist order, or we may be required to make changes to our platform, any of which could have an adverse effect on our business, financial condition and results of operations.
- p. 31 — We could incur significant expenses, lost revenue and reputational harm as a result of recalls, safety alerts, product liability claims or regulatory actions, particularly if we fail to prevent, detect or address such issues through design, testing or warranty repairs.
- p. 33 — As the enforcement landscape further develops, and supervisory authorities issue further guidance on international data transfers, we could encounter additional costs, complaints, regulatory investigations or fines.
- p. 33 — Beyond impacting the demand for our services, our failure to comply with applicable privacy and data protection laws or regulations could expose us to significant fines and penalties as well as injunctions imposed by regulators, and has in the past and could in the future expose us to legal claims by our merchants, or their buyers, or other relevant stakeholders.
- p. 33 — If these records or disclosures contain any information that a court or regulator finds to be inaccurate, we could also be exposed to legal or regulatory liability.
- p. 36 — We may also become subject to claims, lawsuits (including class action or individual lawsuits), government or regulatory investigations, inquiries or audits and other proceedings.
- p. 36 — Such investigations and legal proceedings may have a material and adverse impact on us due to their costs, diversion of our resources and other factors. 31
- p. 37 — Developments in these laws in various jurisdictions could subject us to liability, penalties or restrictions on our business.
- p. 37 — Any such developments may also subject us to litigation and regulatory inquiries, which could divert management's time and attention and subject us to monetary penalties and damages or other remedies.
- p. 37 — Such enactments could affect our effective tax rates and overall tax liability as well as the taxes applicable to our merchants or require us or our merchants to pay fines or penalties, as well as interest for past amounts.
- p. 37 — Although we believe that our tax payments and accruals are reasonable, the final determination of any tax audits or litigation could be materially different from our historical tax provisions and accruals, or the content of our tax filings or tax positions, which could result in additional tax, interest and penalties on us, which could have an impact on our results of operations. 32
- p. 44 — Some of the factors that may cause the market price of our Class A subordinate voting shares to fluctuate, many of which are beyond our control, include: • market risk due to changes to interest rates, foreign exchange rates, geopolitical events or recessions; • significant volatility in the market price and trading volume of comparable companies; • actual or anticipated changes or fluctuations in our operating results or in the expectations of market analysts; • adverse market reaction to any indebtedness we may incur or securities we may issue in the future; • short sales, hedging and other derivative transactions in our shares; • announcements of technological innovations, new products, strategic alliances or significant agreements by us or by our competitors; • changes in the prices of our solutions or the prices of our competitors' solutions; • litigation or regulatory action against us; • breaches of security or privacy incidents, and the costs associated with any such breaches and remediation; • investors' general perception of us and the public's reaction to our press releases, our other public announcements and our filings with U.S. and Canadian securities regulators; • fluctuations in quarterly results; • publication of research reports or news stories about us, our competitors or our industry or positive or negative recommendations or withdrawal of research coverage by securities analysts; • changes in general political, economic, industry and market conditions and trends; • sales of our Class A subordinate voting shares and Class B restricted voting shares by our directors, executive officers and existing shareholders; • recruitment or departure of key personnel; and • the other risk factors described in this section of our Annual Report on Form 10-K.
- p. 45 — The program could affect the trading price of our Class A subordinate voting shares and increase volatility, and any announcement of a modification, suspension, or termination of this program may result in a decrease in the trading price of our Class A subordinate voting shares.
- p. 69 — The type of securities and the specific terms thereof will be determined at the time of any offering and will be described in the applicable prospectus supplement to be filed separately with Canadian securities regulators and the SEC.
- p. 73 — The Company's accounting policy is to recognize interest and penalties related to uncertain tax positions as a component of income tax expense.

</details>
