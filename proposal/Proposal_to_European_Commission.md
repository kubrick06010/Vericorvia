# A European Initiative for Commercial-to-Financial Traceability

## Research and pilot proposal to the European Commission

**Project:** Vericorvia — European Commercial–Financial Traceability Initiative
**Version:** 0.1.0-policy-research  
**Date:** 2026-07-12; FIDA status revised 2026-12-23  
**Status:** consultation draft — not an institutional submission

## Purpose of this document

This document invites the European Commission and relevant European bodies to examine a practical question arising between existing digital initiatives:

> When a commercial transaction becomes an invoice, a tax record, a payment and an accounting entry, can citizens and businesses preserve the relationship among those records across different providers, countries and systems?

The proposal does not ask the European Union to adopt a new standard now. It asks for a focused evidence programme and cross-sector pilot. The programme should determine whether the remaining problem is:

- already solved by existing standards;
- an implementation and adoption problem;
- a limited gap affecting particular cases or groups; or
- a genuine structural gap requiring additional European coordination.

If existing mechanisms are sufficient, the initiative should say so and stop. If a limited intervention is justified, it should reuse ViDA, EN 16931, Peppol, ISO 20022, SEPA, Open Finance and eIDAS/EUDI rather than compete with them.

---

# Executive summary

Europe has made major progress in digital invoicing, VAT reporting, payments, identity and financial-data access. Yet these systems are governed separately. A company can receive a valid electronic invoice and a valid bank payment while still needing staff to determine manually which invoices the payment settles. A consumer can prove that money left a bank account but may struggle to recover item-level proof of purchase. An auditor can find the order, invoice, payment and ledger entry, but only through several systems and internal conventions.

The issue is not a general lack of identifiers. Existing standards contain many references. The more credible concern is that the meaning or structure of those references may be lost when information passes through invoice networks, payment products, banking interfaces, ERP transformations and exports.

Simple transactions are often well covered. The difficult cases include:

- one payment settling many invoices;
- one invoice paid in instalments;
- deductions, disputes and residual balances;
- credit notes, returns and refunds;
- factoring or a payee different from the supplier;
- bank fees and currency differences;
- consumer proof of purchase after changing provider;
- audit reconstruction after ERP or bank migration.

Vericorvia proposes a research-first European initiative with four safeguards:

1. **No duplication:** use existing standards and governance mechanisms first.
2. **No central transaction database:** commercial and financial content should remain with actors that already have a lawful reason to hold it.
3. **No mandate without evidence:** controlled pilots and measured costs must precede policy or standardisation.
4. **No disproportionate SME burden:** adoption cost, usability and provider choice are core acceptance criteria.

The immediate recommendation is to establish a time-limited multi-stakeholder study and pilot. Its output should be a public decision among five options: no action; implementation guidance; conformance tools; an extension/profile within an existing standard; or, only as a last resort, a narrowly scoped new framework.

---

# 1. The problem in everyday terms

## 1.1 A chain of records, not one document

A commercial transaction does not end when an invoice is issued. It can generate:

- an order or contract;
- a delivery or proof of service;
- an invoice or receipt;
- a VAT report;
- a payment instruction;
- a bank settlement record;
- an accounting entry;
- a credit, return or refund;
- evidence for an audit, warranty or dispute.

Each record may be correct. The practical problem arises when the links among them are incomplete, proprietary or difficult to retrieve.

## 1.2 Effects on citizens

A bank transaction normally shows that a payment occurred. It may not show which item was purchased. A merchant receipt shows the goods, but it may be locked in an email account or merchant application. A partial refund can appear as a separate bank credit without a clear consumer-visible link to the returned item.

Citizens can therefore be asked to assemble proof from several sources. Doing so can expose more personal information than necessary—for example, a full bank statement for a warranty claim.

## 1.3 Effects on self-employed people and SMEs

Smaller organisations often use a mixture of accounting software, online banking, email and customer/supplier portals. They may not have treasury specialists or integration teams. A missing or unusable reference becomes manual work performed by the owner, accountant or external adviser.

Complex solutions available to large enterprises may be economically unrealistic for a microbusiness. A European solution that increases fixed cost or requires bilateral negotiations could worsen rather than reduce inequality.

## 1.4 Effects on larger enterprises

Large organisations already invest heavily in ERP workflows, electronic bank statements and automated matching. Their difficulty is often scale and diversity: many countries, banks, formats, legal entities, acquired systems and customer conventions.

The same reference may pass through bank-specific formats, transformation software and ERP configuration before it becomes an accounting record. Automation can work well while still depending on local mappings that are difficult to migrate or audit externally.

## 1.5 Effects on audit and internal control

Auditors and controllers need to demonstrate that:

- the obligation was valid and authorised;
- goods or services were received;
- the invoice was processed correctly;
- payment reached the intended party;
- accounting was complete and accurate;
- corrections and refunds were recorded.

When relationships exist only inside one ERP or in email, evidence collection is slower and more dependent on individual knowledge.

---

# 2. What Europe already has

The proposal starts from a position of reuse.

## 2.1 EN 16931 and electronic invoicing

EN 16931 defines the semantic core of a European electronic invoice. It supports structured processing and includes commercial and payment-related references. A new edition of EN 16931-1 was published in 2026, making current version and migration analysis essential.

## 2.2 Peppol

Peppol provides a governed network for discovering participants and exchanging structured business documents. It includes processes for orders, invoices and invoice responses. It is already used within and outside Europe.

## 2.3 ViDA

The VAT in the Digital Age package introduces structured e-invoicing and digital reporting as central elements of European VAT modernisation. Cross-border B2B digital reporting begins from July 2030, with staged alignment through 2035.

ViDA addresses tax administration and compliance. It should not be expected, without evidence, to provide every private commercial or banking relationship.

## 2.4 ISO 20022 and SEPA

ISO 20022 and SEPA support payment references and remittance information. The current SEPA Credit Transfer rules require ordinary remittance information to be transported and delivered without alteration. Extended structured remittance can support complex allocation, subject to participation and service arrangements.

This means the simple claim that payment references are absent is incorrect.

## 2.5 Banks and ERP systems

Mainstream ERP products import electronic bank statements and reconcile payments. Banks provide XML, APIs and other channels. These capabilities are valuable and should not be replaced.

The unresolved question is whether the complete structure and meaning of the information survives every product and transformation used by the customer.

## 2.6 eIDAS/EUDI and Open Finance

The European Digital Identity framework provides identity and trust capabilities. It can support aspects of traceability but should not be treated as a general repository of commercial transactions. The proposed FIDA regulation would have added customer-directed access to financial data, but the Commission announced in November 2026 that it intends to withdraw it. This proposal therefore does not depend on FIDA.

---

# 3. The possible gap

## 3.1 A loss of relationships

The working hypothesis is not that records are missing. It is that relationships can lose structure.

For example, a payment can settle three invoices. If the receiving system obtains only a text field containing three invoice numbers, the numbers have survived but their individual allocated amounts may not have. The payment can still require manual investigation.

## 3.2 Where loss may occur

Potential boundaries include:

- invoice profile and national rules;
- access-point or service-provider transformation;
- payer ERP and payment preparation;
- bank product and payment scheme;
- beneficiary banking interface;
- conversion from XML/API to CSV or legacy format;
- ERP staging and matching rules;
- archive and audit export;
- provider or system migration.

## 3.3 What remains unproven

The research has not established how frequently these problems occur, their total economic cost, or whether existing configuration and standards extensions can solve them. These are precisely the questions the proposed initiative should answer.

---

# 4. Benefits of investigating the issue

## 4.1 Citizens

A well-designed approach could make it easier to retrieve purchase, warranty and refund evidence while sharing only the information needed for the purpose.

## 4.2 SMEs and self-employed people

Better defaults and conformance could reduce manual matching, document searches and dependence on portals or local conventions. The benefit must be measured against onboarding and subscription costs.

## 4.3 The Single Market

Reusable relationships across countries and providers could reduce the need for bilateral formats and local integrations. This would support provider choice and reduce switching costs.

## 4.4 Payments and cash flow

More reliable remittance and status could improve matching and exception handling. Faster matching is not the same as faster payment, but it can improve visibility and reduce avoidable queries.

## 4.5 Audit and public administration

Explicit relationships could reduce evidence retrieval time and make missing or inconsistent records easier to detect. Public authorities should receive only data covered by their legal mandate.

## 4.6 Innovation and competition

Open mappings and conformance fixtures can lower the cost of developing compatible products. They can also make product claims easier to compare.

## 4.7 Environmental considerations

Structured digital processes can reduce printing, physical transport and duplicate handling. However, storage, computation and long retention also have environmental costs. Any environmental claim should be supported by a defined lifecycle assessment rather than assumed.

---

# 5. Costs and proportionality

## 5.1 Existing evidence

Published studies show that structured e-invoicing can cost substantially less to process than paper or emailed PDF. European evaluations also report large aggregate administrative savings. New Zealand evidence shows, however, that implementation costs vary significantly and may not be justified at low transaction volumes.

These findings support digitalisation but do not quantify the narrower cost of broken document-to-payment relationships.

## 5.2 Costs to measure

The proposed pilot should measure:

- active time spent locating and matching evidence;
- number of systems and people involved;
- exception and dispute time;
- incorrect or duplicate payment exposure;
- integration, provider and maintenance cost;
- training and migration;
- automatic and correct matching rates;
- costs by organisation size and transaction volume.

## 5.3 Proportionality rule

No intervention should proceed unless its total cost is lower than the verified friction it removes. Requirements should have a low-cost route suitable for microbusinesses and consumers.

---

# 6. Risks and safeguards

## 6.1 Privacy and surveillance

Combining commercial and financial records can reveal more than either source alone. A central database of purchases and payments would create unacceptable concentration and correlation risk.

**Safeguard:** keep content with current authoritative holders; exchange narrowly scoped references or claims; use purpose limitation and selective disclosure.

## 6.2 Cybersecurity and fraud

Attackers could substitute links, replay evidence, enumerate identifiers or compromise signing keys.

**Safeguard:** context-bound high-entropy references, authenticated assertions, revocation, replay protection, least privilege and incident procedures.

## 6.3 Duplication of standards

A new format could add cost and fragmentation.

**Safeguard:** require a documented evaluation of guidance, conformance tooling and existing-standard extensions before any new syntax.

## 6.4 Burden on SMEs

Mandates can impose fixed costs and dependency on service providers.

**Safeguard:** measure costs by size, provide low-cost options, use phased voluntary pilots and publish exit criteria.

## 6.5 Vendor capture

A provider could control identifiers, certification or access.

**Safeguard:** open governance, transparent conformance, multiple implementations and portable export.

## 6.6 Function creep

Data collected for tax, payment or warranty purposes could be reused for unrelated profiling.

**Safeguard:** separate legal bases, roles, purposes and interfaces; prohibit blanket permissions and unrelated reuse.

## 6.7 Premature legislation

A legal mandate could freeze a solution before ViDA and EN 16931:2026 implementation mature and the future of EU open-finance rules is settled.

**Safeguard:** begin with a research and pilot mandate, not a technical mandate.

---

# 7. Recommended European action

## Recommendation 1 — Establish a time-limited evidence programme

The Commission should convene a 12–18 month study with representatives from relevant Directorates-General, the ECB where appropriate, the European Payments Council, CEN, OpenPeppol, banks, PSPs, ERP/accounting providers, SMEs, consumer organisations, auditors and data-protection experts.

The programme should publish its research protocol, evidence matrix, conflicts of interest and negative findings.

## Recommendation 2 — Run controlled cross-border pilots

Pilots should use synthetic data first, followed by authorised and minimised real evidence. They should test:

- one invoice and one payment as a control;
- aggregate and partial payments;
- credits, returns and refunds;
- factoring and different payees;
- fees and currency differences;
- consumer proof and selective disclosure;
- ERP and bank migration/export.

At least two independent producers and consumers should participate in every candidate technical approach.

## Recommendation 3 — Publish transformation conformance

The programme should evaluate whether structured references remain intact through bank and ERP transformations. Conformance should test values, repetition, relationship type and allocations—not only whether text remains visible.

## Recommendation 4 — Reuse existing governance

Where a gap belongs within EN 16931, Peppol, ISO 20022, EPC scheme rules or EUDI, the result should be submitted through that organisation's change process. A separate Vericorvia specification should be a last resort.

## Recommendation 5 — Adopt privacy-preserving architecture principles

The programme should explicitly reject central transaction-content storage. It should require purpose-specific access, data minimisation, portability, retention controls, DPIA screening and security testing.

## Recommendation 6 — Measure SME and consumer outcomes

Technical success is insufficient. Evaluation should include active time, cost, accessibility, provider choice, disclosure burden, exception resolution and switching/migration.

## Recommendation 7 — Publish a formal decision

At the end of the programme, the Commission or designated steering body should select and justify one of the following:

1. no further action;
2. implementation guidance;
3. open conformance tools and mappings;
4. extension/profile within existing standards;
5. narrowly scoped new framework.

---

# 8. Proposed governance

## 8.1 Institutional participation

Potential participants include, subject to competence:

- DG GROW for the Single Market and e-invoicing;
- DG TAXUD for ViDA and VAT reporting;
- DG FISMA for financial data access and payments policy;
- DG CONNECT for digital identity and interoperability;
- the ECB and national central banks for relevant payment perspectives;
- the European Payments Council for SEPA scheme rules;
- CEN/TC 434 and OpenPeppol for invoice/process standards;
- the EDPB/EDPS and national data-protection authorities for privacy guidance;
- SME, consumer, accounting and audit representatives.

This list does not presume that every body should own or endorse Vericorvia.

## 8.2 Representation

The governance model should prevent large vendors and institutions from dominating. SMEs, self-employed people and consumers should have funded participation where necessary.

## 8.3 Transparency

Meeting summaries, evidence, drafts, test fixtures and decisions should be public unless confidentiality or security requires a defined exception. Production transaction data should never be published.

## 8.4 Independence

Conformance and identifiers should not depend on a single commercial operator. Reference implementations and tests should be openly licensed.

---

# 9. Roadmap

## Phase 1 — Evidence and standards mapping

**Duration:** 3–6 months

- complete versioned field and process mappings;
- track EN 16931:2026 and ViDA implementation, and the outcome of the FIDA proposal;
- select countries, banks, ERP/accounting products and participant groups;
- approve privacy, security and cost-measurement protocols.

**Gate:** proceed only when difficult-case requirements and alternatives are explicit.

## Phase 2 — Controlled pilots

**Duration:** 6–9 months

- execute synthetic and authorised real traces;
- measure data preservation, matching and cost;
- test consumer and SME usability;
- compare existing profiles and extension mechanisms.

**Gate:** identify a reproducible boundary and material impact.

## Phase 3 — Decision and candidate intervention

**Duration:** 3 months

- score competing hypotheses;
- publish contrary evidence;
- select the least expansive effective option;
- submit changes to existing standards owners where appropriate.

## Phase 4 — Candidate implementation

**Duration:** 9–18 months if justified

- develop mappings, profile or limited specification;
- implement independently in multiple products;
- perform security, privacy and accessibility assessment;
- evaluate migration and provider exit.

## Phase 5 — Scale or stop

Scale only if benefits, proportionality, interoperability and rights protections are demonstrated. Otherwise publish the result and stop or narrow the initiative.

---

# 10. Requested response from institutions and stakeholders

At this stage, Vericorvia seeks:

- confirmation or correction of the problem definition;
- identification of existing initiatives that already cover the requirements;
- access to non-sensitive implementation documentation and test environments;
- participation in controlled pilots;
- evidence on costs, exceptions and adoption;
- privacy, legal and security review;
- guidance on the appropriate existing standards change processes.

It does not seek endorsement of a new standard.

---

# 11. Success criteria

The initiative succeeds if it produces a reliable decision, including a decision that no new framework is needed.

If an intervention proceeds, it must demonstrate:

- measurable reduction in manual relationship and exception work;
- correct handling of difficult cardinalities and adjustments;
- compatibility with existing European standards and schemes;
- low and proportionate adoption cost;
- provider and ERP/bank portability;
- strong privacy and security by default;
- no central transaction-content repository;
- open governance and independent implementation.

---

# 12. Conclusion

Europe has already built the essential foundations for digital commerce. The next question is not whether to digitise invoices or payments, but whether their relationships remain useful across the whole commercial and financial chain.

There is enough evidence to justify a focused investigation. There is not yet enough evidence to mandate a new European framework.

A research-first programme would protect public resources, avoid duplication and give citizens, SMEs, banks, ERP providers and public authorities a common way to test the issue. If the gap is real, Europe can address it through the smallest effective intervention. If it is not, the programme can improve implementation guidance and close with a transparent result.

---

## Selected sources

- [European Commission — eInvoicing](https://single-market-economy.ec.europa.eu/single-market/public-procurement/digital-procurement/einvoicing_en)
- [Council Directive (EU) 2025/516 — ViDA](https://eur-lex.europa.eu/eli/dir/2025/516/oj/eng)
- [European Payments Council — 2025 SCT Rulebook v1.1](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/2025-sepa-credit-transfer-rulebook-version-11)
- [European Commission — EUDI Regulation](https://digital-strategy.ec.europa.eu/en/policies/eudi-regulation)
- [EUR-Lex — FIDA proposal](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=COM%3A2023%3A0360%3AFIN)
- [European Commission — 2027 work programme and annexes, COM(2026) 710](https://commission.europa.eu/publications/2027-commission-work-programme-and-annexes_en)
- [EDPB — Statement 2/2024](https://www.edpb.europa.eu/system/files/2024-05/edpb_statement_20230523_financialdatapaymentpackage_en.pdf)

Detailed propositions, confidence grades and contrary evidence are maintained in `research/Evidence_Matrix.md`.
