# Research Plan

**Status:** research draft  
**Baseline date:** 2026-07-12

## 1. Objective

Determine whether a material, addressable interoperability gap exists between European commercial, fiscal, accounting and financial flows, and identify the least duplicative intervention that could close it.

## 2. Competing hypotheses

- **H1 — material gap:** no existing combination provides portable end-to-end linkage with adequate adoption and retention.
- **H2 — implementation gap:** the required data structures exist, but profiles, mappings, incentives or implementation practices are missing.
- **H3 — coverage gap:** existing mechanisms solve the problem for some actors or lifecycle stages but not others.
- **H0 — no material gap:** existing standards and infrastructures already solve the stated problem sufficiently; Vericorvia should not define a new framework.

## 3. Unit of analysis

A transaction evidence chain spanning, where applicable:

`agreement/order → fulfilment → invoice → fiscal report → payment instruction → settlement → bank statement → reconciliation → adjustment/return → accounting entry → audit evidence`

The study must distinguish document exchange, data semantics, transport, identity, payment, settlement, record retention and evidentiary integrity. Coverage of one is not proof of coverage of the others.

## 4. Evaluation dimensions

For each standard or infrastructure assess:

1. legal and geographic scope;
2. actors and transaction types;
3. lifecycle stages covered;
4. identifiers defined, transported and returned;
5. structured data and cardinality;
6. transport and discovery;
7. identity, authenticity and authorisation;
8. status and exception events;
9. persistence and auditability;
10. bank and ERP implementation behaviour;
11. privacy, proportionality and security;
12. adoption, cost and accessibility for smaller actors.

## 5. Evidence hierarchy

1. EU law, official journals and regulator publications.
2. Normative standards and official implementation specifications.
3. Scheme-owner and public infrastructure documentation.
4. Peer-reviewed research and public-sector studies.
5. Auditable market studies with disclosed methods.
6. Vendor documentation and expert interviews, clearly labelled.

Search snippets and uncited summaries are discovery aids, not final evidence.

## 6. Method

### Stage A — landscape

Map ViDA, EN 16931, Peppol, ISO 20022, SEPA/EPC rulebooks, PSD2/PSD3/PSR, FIDA/Open Finance and eIDAS/EUDI. Record version and effective dates.

### Stage B — lifecycle mapping

Map normative fields and messages to the evidence chain. Test identifier propagation, multiplicity, partial payments, aggregation, credit notes, refunds, disputes and factoring.

### Stage C — implementation reality

Collect documented ERP and bank interfaces and conduct structured interviews across citizens, SMEs, accountants, controllers, auditors, banks, PSPs and ERP/e-invoicing vendors.

### Stage D — international comparison

Compare at least Singapore, Australia/New Zealand, Brazil and the United States using the same dimensions, avoiding false equivalence between tax clearance, e-invoicing and payment systems.

### Stage E — cost evidence

Define measurable activities: document retrieval, manual matching, exception handling, duplicate storage, audit sampling and failed reconciliation. Separate published measurements from Vericorvia estimates.

### Stage F — decision

Score the competing hypotheses and recommend one of:

- stop: no material gap;
- implementation guidance or profile;
- mappings and conformance tooling;
- limited extension to an existing standard;
- new framework, only if alternatives cannot meet the requirements.

## 7. Quality controls

- Two-source corroboration for high-impact quantitative claims where feasible.
- Primary-source confirmation of normative scope.
- Contrary-evidence section for every major conclusion.
- Dates and versions attached to time-sensitive claims.
- Legal review before describing obligations.
- Public issue for unresolved ambiguity.

## 8. Phase-one exit criteria

Research may advance to framework design only when:

- the lifecycle and standards matrices are substantially complete;
- at least three representative end-to-end workflows have been tested;
- the alleged gap is stated as testable requirements;
- overlapping initiatives and extension mechanisms have been evaluated;
- costs and risks have evidence grades;
- H0 has been seriously tested and the decision is documented.
