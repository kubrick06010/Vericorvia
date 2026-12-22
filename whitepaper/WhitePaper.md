# Vericorvia — European Commercial–Financial Traceability Initiative

## Research White Paper

**Version:** 0.1.0-research  
**Date:** 2026-07-12; FIDA and SCT status revised 2026-12-23  
**Maturity:** research draft — not a specification or policy position

## Abstract

European commerce already relies on mature but independently governed systems for orders, electronic invoices, VAT reporting, payments, identity and accounting. EN 16931 defines invoice semantics; Peppol supplies document profiles and delivery; ViDA is making structured e-invoicing and transaction-level VAT reporting central to EU policy; ISO 20022 and SEPA carry payment and remittance data; banks return account information; ERP systems post and reconcile it; eIDAS/EUDI provides identity and trust capabilities; and FIDA, which was proposed to govern access to wider financial data, is now listed by the Commission for intended withdrawal.

Vericorvia investigates a narrower question: whether the relationships among those records remain structured, portable and verifiable when they cross organisational and technical boundaries. The hypothesis is not that Europe lacks invoice or payment identifiers. Current evidence contradicts that broad claim. The remaining candidate gap concerns cardinality, propagation, endpoint exposure, exception state, provenance and portability—particularly for aggregated or partial payments, deductions, credits, refunds and consumer evidence.

This paper reports the current evidence and defines falsification tests. It does not yet recommend a new standard. The leading hypothesis is an implementation gap that might be addressed through profiles, mappings and conformance tooling. A limited coverage gap also remains plausible. A new framework becomes justified only if controlled pilots show that existing standards and extension mechanisms cannot meet material requirements at proportionate cost.

## Document conventions

- **Established** means supported by an identified primary source for the narrow claim stated.
- **Inference** means a reasoned interpretation of established facts.
- **Hypothesis** means a proposition awaiting a specified test.
- **Unknown** means evidence is absent or too weak.
- “Vericorvia” refers to the research initiative unless a future normative artifact is explicitly identified.

The repository evidence matrix, coverage matrix and decision gate are authoritative supporting artifacts. This narrative must be updated whenever those artifacts change.

---

# 1. Executive technical summary

## 1.1 The problem under investigation

A single economic relationship can produce an order, delivery, invoice, VAT report, payment instruction, settlement record, bank statement line, clearing document, credit note, refund and audit evidence. Each record can be valid in its own system while the relationships among them become ambiguous or inaccessible elsewhere.

The operational symptom is familiar: a payment reaches the right bank account, yet accounts receivable cannot deterministically allocate it; an invoice is approved, yet “paid” status is not independent bank evidence; a consumer can show a bank debit but not the purchased item; an auditor can retrieve every document only by following internal ERP links, email and bank portals manually.

## 1.2 What the research has already falsified

The following broad claims should not be used:

- “European invoices have no payment references.” EN 16931 and Peppol include payment and document references.
- “SEPA discards remittance by design.” The SCT rulebook requires applicable ordinary remittance to be forwarded and delivered in full and without alteration.
- “ISO 20022 cannot represent multiple invoice references.” Structured remittance and the SCT ERI option provide substantial capacity.
- “ERP systems cannot import bank data.” SAP, Dynamics and Oracle document electronic bank-statement import and reconciliation.
- “Europe needs another invoice network.” Peppol already provides a governed interoperable network.
- “A central transaction database is required.” No such conclusion follows, and it would create severe privacy and security risks.

## 1.3 Current leading interpretation

The likely friction lies at transformation and adoption boundaries:

```text
commercial semantics
  → invoice profile and syntax
  → delivery/access point
  → payer ERP and payment preparation
  → bank product and payment scheme
  → beneficiary bank channel
  → statement transformation
  → accounting/ERP staging and matching
  → audit/export
```

A reference may exist and be transported, yet be flattened, truncated, hidden by a product entitlement, mapped into free text, discarded on import or inaccessible during export. Complex relationships can also exceed profile cardinality or depend on optional scheme arrangements.

## 1.4 Decision status

- H0, no material gap, remains plausible for simple one-invoice/one-payment cases.
- H1, a broad structural gap, is not established.
- H2, an implementation gap, currently has the strongest evidence.
- H3, a limited coverage gap, remains plausible for complex and consumer cases.

Normative design is therefore gated.

---

# 2. Scope and non-scope

## 2.1 In scope

- Links among commercial, fiscal, financial and accounting evidence.
- Structured and unstructured identifiers and their semantics.
- One-to-one, one-to-many and many-to-one relationships.
- Status, correction, cancellation, credit, return, refund and supersession.
- Propagation through Peppol, payment schemes, banks and ERP transformations.
- Provenance, integrity, privacy, security and retention boundaries.
- Access for consumers, self-employed people, SMEs and enterprises.
- Governance and conformance testing.

## 2.2 Out of scope by default

- Replacing EN 16931, ISO 20022, Peppol or SEPA.
- Defining a new payment rail or settlement asset.
- Operating an EU-wide document or transaction-content repository.
- Duplicating ViDA reporting or public tax administration.
- Creating a general ledger or bookkeeping standard.
- Mandating a universal identifier before privacy and collision analysis.
- Treating transaction linkage as permission for profiling or surveillance.

## 2.3 Unit of analysis

The research unit is a scoped evidence chain:

```text
agreement/order
→ fulfilment
→ invoice
→ fiscal report
→ payment instruction
→ settlement
→ bank reporting
→ reconciliation/accounting
→ adjustment/refund
→ audit evidence
```

Coverage of one stage is not proof of the whole chain.

---

# 3. Research method

## 3.1 Competing hypotheses

The project uses four competing hypotheses rather than a confirmation-only search:

- **H0:** existing mechanisms sufficiently solve the problem.
- **H1:** a material end-to-end interoperability gap requires a new framework.
- **H2:** semantics exist, but implementation profiles, mappings, incentives or conformance are missing.
- **H3:** coverage is adequate for some actors and cases but materially incomplete for others.

## 3.2 Evidence hierarchy

EU law and official journals rank first, followed by normative standards and scheme specifications, official infrastructure/product documentation, peer-reviewed research, transparent market studies and finally vendor or interview evidence. Search snippets are discovery aids, not final evidence.

## 3.3 Layered assessment

Every claimed capability is divided into:

1. semantic expressibility;
2. defined business process;
3. network or scheme transport;
4. status and settlement return;
5. endpoint exposure;
6. application ingestion and use;
7. evidence integrity and retention;
8. adoption and cost.

This prevents “supports ISO 20022” from being treated as proof of automatic clearing.

## 3.4 Reproducible tests

The repository contains synthetic fixtures for simple settlement, aggregated payment, partial settlement and credit, consumer refund and a deliberately lossy transformation. They validate relationship endpoints, cardinality, allocation and balances without using production data.

Passing a synthetic fixture proves the validator and represented transformation behavior only. Market conclusions require controlled real-system evidence.

---

# 4. European architecture today

## 4.1 Functional layers

```mermaid
flowchart LR
    A["Commercial process<br/>order and fulfilment"] --> B["EN 16931 / Peppol<br/>invoice semantics and delivery"]
    B --> C["ViDA / national systems<br/>VAT reporting"]
    B --> D["ERP/AP<br/>approval and payment preparation"]
    D --> E["ISO 20022 / SEPA<br/>payment and remittance"]
    E --> F["Bank reporting<br/>camt / API / legacy"]
    F --> G["ERP/AR<br/>matching and clearing"]
    G --> H["Accounting and audit evidence"]
    I["eIDAS / EUDI<br/>identity and trust"] -. supports .-> A
    I -. supports .-> B
    J["Open Finance (FIDA proposal)<br/>not enacted"] -. potential access .-> F
```

No single component is responsible for every arrow. That is a governance fact, not necessarily a defect.

## 4.2 EN 16931

EN 16931 defines the semantic core of an electronic invoice and syntax bindings. Peppol Billing applies a Core Invoice Usage Specification and additional rules. Invoice data can include buyer/order references, preceding-invoice references, despatch and receipt references, supporting documents and payment information.

A 2026 edition of EN 16931-1 was published in May 2026 and the 2017 edition was withdrawn subject to migration arrangements. Research must distinguish the new normative edition from still-deployed 2017-based profiles and national CIUS rules.

## 4.3 Peppol

Peppol supplies participant discovery, access-point governance, delivery and process profiles. Ordering supports order and line references; Billing supports invoice-related references; Invoice Response communicates buyer-side processing status.

Invoice Response is informative and one-directional. Statuses can be omitted, and some disagreement or dialogue occurs outside the profile. A buyer's “Paid” state can support operations but should not be confused with independent settlement confirmation.

## 4.4 ViDA

Directive (EU) 2025/516 makes electronic invoicing and transaction-level digital reporting central to EU VAT reform. Cross-border B2B digital reporting applies from 1 July 2030, with qualifying domestic-system alignment staged to 2035. Implementation details continue to develop.

ViDA's tax control, cross-matching and compliance purposes do not imply a shared commercial-payment evidence model for every private actor.

## 4.5 ISO 20022 and SEPA

ISO 20022 payment and cash-management messages contain structured remittance and transaction references. The 2025 SCT Rulebook protects remittance through scheme transport and beneficiary delivery. The analysis used v1.1; v1.2, effective 30 September 2026, changes only the address element.

Ordinary unstructured remittance is limited. The ISO 11649 structured creditor reference is suited to a single-invoice case. The ERI option can carry extensive repeated structured remittance but depends on PSP participation and customer arrangements. Without the required arrangement, only unstructured content may reach the beneficiary. Some extended party information can be omitted from non-ISO-20022-XML customer interfaces.

## 4.6 Banks and ERP systems

Official documentation for SAP ERP/S/4HANA, Dynamics 365 Finance and Oracle Fusion demonstrates electronic bank-statement import and reconciliation. It also demonstrates configuration boundaries: message versions, bank variants, transformations, matching algorithms and manual postprocessing.

Product documentation does not prove lossless preservation of every remittance occurrence. A field-level payload-to-clearing test is required.

## 4.7 eIDAS and EUDI

EUDI provides identity, attribute, signature, seal and trust capabilities through a common framework. It can support authentication or verifiable claims. It is not a commercial-event model or transaction repository.

## 4.8 FIDA

The 2023 FIDA proposal describes permission dashboards, data-sharing schemes and standardised APIs for customer-directed financial-data access beyond payment-account access. It is not enacted. On 4 November 2026 the Commission listed it among the proposals it intends to withdraw within six months (COM(2026) 710, Annex III, item 5); a formal withdrawal had not been verified on 23 December 2026.

FIDA permission, as proposed, is not automatically GDPR consent or legal basis. Vericorvia must not depend on FIDA interfaces. If a successor framework is enacted, its interfaces should be reused rather than duplicated.

---

# 5. Candidate interoperability gap

## 5.1 Not an identifier shortage

Many identifiers already exist. The research question is whether their issuer, namespace, type, cardinality and purpose remain known after transformation.

## 5.2 Candidate failure modes

| Failure mode | Example | Consequence |
|---|---|---|
| Flattening | Three structured invoice allocations become one text string | IDs remain visible, allocation semantics disappear. |
| Truncation | Bank/legacy export cuts remittance | Automatic match becomes incomplete or wrong. |
| Cardinality restriction | One header order reference cannot represent a multi-order invoice | Proprietary extension or manual evidence is required. |
| Type loss | Payment ID is treated as invoice ID | Trace and audit assertions become misleading. |
| Status ambiguity | Buyer says paid before bank settlement | Cash and commercial state diverge. |
| Optional reachability | ERI is unavailable at one PSP | Rich allocation falls back or payment is rejected/returned. |
| Internal-only relationship | ERP clearing link cannot be exported | Migration or external audit loses the graph. |
| Provider dependence | Receipt is accessible only through merchant app | Consumer evidence disappears after account/provider change. |
| Provenance loss | Attachment copied without issuer/version metadata | Integrity and supersession become uncertain. |

## 5.3 Materiality test

A gap is material only when it is frequent or severe, remains after structured e-invoicing, affects a defined group, cannot be solved through existing profiles or configuration, and costs more than a proportionate intervention.

---

# 6. Use cases

## 6.1 SME aggregate payment

One payment settles twenty invoices. ERI may express the allocations, but the bank product, beneficiary arrangement, interface and accounting import must preserve every occurrence and amount.

## 6.2 Consumer purchase and refund

A consumer needs proof that one item was bought and refunded without disclosing unrelated bank history or basket content. Bank debit proves movement of money; merchant evidence proves goods; the relationship between them must be purpose-bound and selectively disclosed.

## 6.3 Partial payment and deduction

A EUR 10,000 invoice receives EUR 9,700, followed by a EUR 200 credit note and EUR 100 final payment. Payment, dispute, residual item, credit and final clearing must retain distinct sources and statuses.

## 6.4 Audit reconstruction

An auditor must move from approved supplier and order through receipt, invoice, payment approval, settlement, clearing and later adjustment. Every edge needs an explicit typed reference or reproducible mapping.

## 6.5 Banking interface

The same controlled payment is observed through bank UI, camt, API, CSV, MT940 and ERP connector. Field presence and usable structure are recorded separately.

---

# 7. Relationship model requirements

This chapter states test requirements, not a normative Vericorvia model.

## 7.1 Minimum properties

A candidate solution must represent:

- source and target identifiers with issuer/namespace;
- relationship type;
- allocated amount and currency where applicable;
- document or line scope;
- assertion issuer and role;
- creation and effective timestamps;
- status, correction and supersession;
- source/provenance and transformation history where needed;
- privacy purpose and disclosure scope where personal data is involved.

## 7.2 Economic versus evidentiary relationships

An economic allocation consumes an amount. An evidentiary relationship may point to multiple records without consuming the value twice. For example, a refund can relate to a return event and to the original payment; those links explain provenance but do not represent two refunds.

## 7.3 Required cardinalities

- one order to many deliveries;
- many orders to one invoice;
- one invoice to many payments;
- many invoices to one payment;
- one sale to many items;
- one return/refund to selected items;
- one original record to multiple corrections, with unambiguous current state.

## 7.4 Identity rule

Vericorvia should reuse legal-entity, participant, document and payment identifiers. A new identifier is justified only for an object or relationship that existing schemes cannot identify safely. Cross-context correlation must be minimised.

---

# 8. API and exchange requirements

No Vericorvia API is yet proposed. Any future interface must first show why existing Peppol delivery, payment-services interfaces, bank APIs, ISO messages or file exchange cannot carry the required information.

If an interface becomes necessary, minimum properties include:

- object-level authorisation;
- purpose-scoped requests;
- idempotency and replay protection;
- pagination/cardinality without silent truncation;
- explicit version and profile negotiation;
- signed or authenticated assertions where appropriate;
- correction/supersession and revocation status;
- conformance error codes that do not become an enumeration oracle;
- portability and provider exit;
- offline/local validation for sensitive production evidence where feasible.

---

# 9. Mapping to ISO 20022 and SEPA

## 9.1 Reuse first

Payment transaction IDs, PSP references, remittance and return/inquiry datasets already have defined meanings. Vericorvia must not relabel them as commercial identifiers.

## 9.2 Mapping test

For every commercial reference:

1. identify the source invoice/order term;
2. identify the payment/remittance element and scheme constraint;
3. record cardinality and character/data-type limits;
4. verify inter-PSP transport;
5. verify beneficiary availability;
6. verify ERP staging and matching;
7. verify audit export.

## 9.3 ERI decision

If pilots show ERI solves aggregate allocation where available, the preferred intervention may be adoption guidance, reachability disclosure and endpoint conformance rather than new syntax.

---

# 10. Mapping to EN 16931 and Peppol

The research must compare EN 16931:2026 with deployed Peppol and national profiles. Candidate additions should first be tested as:

1. use of an existing business term;
2. clarified implementation guidance;
3. a compliant CIUS or extension;
4. a Peppol process/profile change;
5. only then a separate Vericorvia artifact.

The model must preserve distinctions among invoice, order, despatch, receipt, contract, payment and supporting-document references. An open generic reference field is not sufficient if meaning/cardinality disappears.

---

# 11. ViDA compatibility

Vericorvia must not alter VAT obligations or create a parallel report. Compatibility requires:

- using the applicable EN 16931 baseline and allowed syntaxes;
- respecting national and EU reporting requirements;
- separating tax-authority access from private commercial access;
- tracking implementation changes through 2030–2035;
- avoiding claims that tax reporting provides bank settlement or consumer evidence;
- treating fiscal retention and commercial/privacy retention as related but distinct analyses.

---

# 12. Open Finance compatibility

Vericorvia should use payment-services APIs, or those of any enacted open-finance framework, when they expose relevant data. It should not operate a parallel permission dashboard or financial-data intermediary.

Access must be purpose-specific. Permission and GDPR legal basis must be recorded separately. Derived transaction graphs can reveal sensitive behavior and must not be created merely because access to individual data points is permitted.

---

# 13. Security model

## 13.1 Core properties

- authenticity of assertions and roles;
- integrity and detectable mutation;
- freshness, revocation and supersession;
- object-level authorisation;
- confidentiality and tenant isolation;
- availability and portable export;
- non-equivocation where appropriate;
- unlinkability of unrelated transactions by default.

## 13.2 Principal threats

The threat model covers central correlation, identifier enumeration, link substitution, replay, silent mutation, excessive disclosure, permission laundering, inference, endpoint compromise, API scraping, metadata leakage, key compromise, provider failure, retention conflict, cross-border mismatch, conformance oracles, transformation loss and malicious attachments.

## 13.3 Trust reuse

Peppol transport controls, bank authentication, eIDAS/EUDI signatures or seals and existing enterprise controls should be reused. A new trust anchor requires evidence that these cannot support the required assertion.

---

# 14. Privacy and GDPR

## 14.1 Data minimisation architecture

Transaction content stays with existing authoritative holders. Vericorvia should exchange opaque context-bound references or narrowly scoped claims when full documents are unnecessary.

## 14.2 Prohibited defaults

- central transaction-content storage;
- public lookup of transaction IDs;
- indefinite retention;
- full bank-statement disclosure for a warranty/refund claim;
- reuse of fiscal access for unrelated analytics;
- blanket permission or implied consent;
- production evidence uploaded to public validators.

## 14.3 Controller and purpose mapping

Each pilot must identify controllers/processors, purpose, legal basis, necessity, retention and rights. The final architecture requires DPIA screening and, where high risk exists, a completed DPIA.

---

# 15. Governance

## 15.1 Research phase

The project is maintainer-led, open and versioned. Claims can advance only with cited evidence. Contrary evidence is a first-class contribution.

## 15.2 Future normative governance

If a specification becomes justified, governance must include representation from:

- consumers and civil society;
- self-employed people and SMEs;
- banks and PSPs;
- ERP/accounting and e-invoice providers;
- auditors and accounting professionals;
- tax and data-protection authorities;
- standards bodies and Peppol/EPC stakeholders;
- security, privacy and accessibility experts.

No vendor or institution should control identifiers, conformance or roadmap unilaterally.

## 15.3 Maturity

`hypothesis → research draft → candidate → pilot → stable`

Normative wording, conformance claims and policy submission require explicit maturity labels and versioned evidence.

---

# 16. Compatibility by actor

## 16.1 Banks and PSPs

No replacement of payment messages. Banks should expose scheme-protected data completely through machine-readable channels and disclose product/version constraints. Conformance testing should compare raw input, customer output and return flows.

## 16.2 ERP and accounting vendors

No replacement of clearing engines. Vendors should preserve typed, repeated references through transformation, staging, matching and export. Mappings should be versioned and testable.

## 16.3 Self-employed people and microbusinesses

The solution must work through low-cost accounting products or portals and cannot assume treasury infrastructure. Fixed onboarding cost, usability and support are explicit acceptance criteria.

## 16.4 SMEs

SMEs need interoperable defaults, transparent provider conditions and usable exception flows. Optional rich features that require bilateral negotiation can reproduce the same disadvantage the framework seeks to reduce.

## 16.5 Large enterprises

Large organisations need high volume, multi-entity, multi-bank, factoring, netting, foreign-currency and migration support. Existing ERP document flows should be mapped, not replaced.

## 16.6 Consumers

Consumers need portable purchase/refund evidence with selective disclosure and no requirement to operate an ERP or reveal full account history.

---

# 17. International comparison

## 17.1 Singapore

InvoiceNow demonstrates nationwide Peppol exchange combined with phased GST data submission, accredited providers and SME transition support. It does not yet prove bank/ERP relationship continuity.

## 17.2 Australia and New Zealand

Australia and New Zealand demonstrate Peppol authority cooperation, business-identifier reuse and public prompt-payment policy. The ATO's separation from invoice content shows that network governance need not imply tax possession.

## 17.3 Brazil

Brazil demonstrates strong fiscal-document keys, signatures, authorisation, events, schemas and distribution. Fiscal control should not be imported as a default model for private European traceability.

## 17.4 United States

The BPC/Federal Reserve work and DBNAlliance show a federated invoice exchange plus separately validated e-remittance exchange. This supports a layered approach where rich remittance can travel outside a constrained payment rail, but ubiquitous adoption and endpoint continuity remain unproven.

## 17.5 Implication

International evidence argues for reuse, mappings and conformance rather than new infrastructure.

---

# 18. Cost and environmental assessment

## 18.1 Cost categories

The research separates baseline processing, format conversion, relationship lookup, exception handling, integration, controls, failure and transition. Only avoidable relationship/exception/integration costs support the Vericorvia case.

## 18.2 Measurement

Pilots record active time, elapsed time, systems, people, manual touches, reference availability/preservation, outcome and verified financial exposure. Results report medians and tail percentiles, not means alone.

## 18.3 External benchmarks

Australian, EU and New Zealand evidence supports meaningful e-invoicing efficiency but also material and volume-dependent onboarding costs. These benchmarks cannot substitute for measuring the narrower relationship gap.

## 18.4 Environment

Claims about reduced paper, storage, duplicated transfers or travel require lifecycle evidence. Digital processing also has infrastructure and retention costs. No environmental benefit should be quantified until the baseline, system boundary and rebound effects are defined.

---

# 19. Intervention options and roadmap

## 19.1 Ordered options

The decision must select the least expansive effective option:

1. **Stop / H0:** publish findings that existing mechanisms suffice.
2. **Implementation guidance / H2:** document configurations, mappings and adoption practices.
3. **Conformance tooling / H2:** provide fixtures and loss detection across transformations.
4. **Existing-standard profile or extension / H2–H3:** work through EN 16931, Peppol or EPC/ISO governance.
5. **Limited Vericorvia relationship specification / H3:** define only missing typed relationships and events.
6. **New framework / H1:** only if all narrower routes fail the validated requirements.

## 19.2 Phase gates

### Phase 1 — research

- complete normative field/version mapping;
- obtain bank/ERP payload evidence;
- execute difficult-case pilots;
- measure direct costs;
- complete privacy/security/legal analysis;
- verify naming and stakeholder landscape.

### Phase 2 — decision and concept

- score H0–H3;
- publish contrary evidence;
- choose intervention option;
- define scope, principles and governance;
- consult existing standards owners.

### Phase 3 — candidate artifacts

- publish mappings, fixtures and any candidate profile;
- implement at least two independent producers and consumers;
- test across multiple countries, banks and ERP products;
- conduct security/privacy review.

### Phase 4 — policy proposal

- translate validated findings and costs into non-technical recommendations;
- state legal instrument and institutional owner only where evidence supports them;
- publish impact, proportionality and SME assessments.

### Phase 5 — pilot and rollout

- voluntary bounded pilots;
- transparent evaluation and exit criteria;
- standards-body or scheme-owner adoption where appropriate;
- phased deployment with version/migration support.

## 19.3 Current next action

The next decisive evidence is a controlled raw-payload trace from payer ERP through bank and scheme to beneficiary interface, staging, clearing and audit export. Until that exists, Vericorvia remains a research initiative.

---

# 20. Conclusions

Europe has extensive commercial and financial interoperability components. The simple claim that invoices and payments cannot be linked is false. The credible research question is whether complex relationships remain typed and usable after independent standards, networks, bank products and ERP transformations interact.

Current evidence supports two provisional conclusions:

1. significant functionality already exists and must be reused;
2. optional features and endpoint transformations create plausible implementation and coverage gaps that deserve controlled testing.

The project should continue, but advocacy for a new standard would be premature. Vericorvia's immediate value is methodological: a common lifecycle model, evidence discipline, cross-domain fixtures, transformation tests and a decision gate that permits the project to conclude that no new framework is needed.

---

# Appendix A. Difficult-case catalogue

| ID | Scenario | Required invariant |
|---|---|---|
| DC-01 | One invoice, three instalments | Each payment and remaining balance remain explicit. |
| DC-02 | One payment, twenty invoices | Every allocation and amount reaches beneficiary accounting. |
| DC-03 | Three orders, five deliveries, one invoice | Header/line relationships remain unambiguous. |
| DC-04 | Credit after partial payment | Original, payment, credit, refund/netting and balance reconstruct correctly. |
| DC-05 | Factored invoice | Supplier, payee/factor, entitlement and settlement remain explicit. |
| DC-06 | Fees and FX deduction | Gross, fee/FX and net receipt reconcile structurally. |
| DC-07 | Rejected then corrected invoice | Status and replacement history remain unambiguous. |
| DC-08 | Consumer purchase and refund | Item-level proof works with proportionate disclosure. |

# Appendix B. Required pilot evidence

- source invoice/order/payment records using synthetic identifiers first;
- payer payment instruction;
- authorised inter-PSP evidence where available;
- beneficiary raw camt/API/file;
- channel exports and screenshots as secondary evidence;
- transformation configuration/version;
- staging and application field evidence;
- matching and clearing result;
- audit export;
- active/elapsed time and manual touches;
- data-protection and security record.

# Appendix C. Repository sources

- `research/Research_Plan.md`
- `research/Evidence_Matrix.md`
- `research/Coverage_Matrix.md`
- `research/SEPA_Remittance_Trace.md`
- `research/ERP_Bank_Interface_Sample.md`
- `research/International_Comparison.md`
- `research/Cost_Measurement_Protocol.md`
- `research/FIDA_Open_Finance.md`
- `research/Privacy_Security_Threat_Model.md`
- `research/Decision_Readiness.md`
- `examples/Use_Case_Register.md`
- `examples/fixtures/`
- `specification/terminology/Glossary.md`

# Appendix D. Selected primary sources

The structured bibliography is maintained in `whitepaper/references.bib`. The evidence matrix records the narrow proposition, evidence type and confidence associated with each source.
