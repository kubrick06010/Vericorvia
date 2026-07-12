# Vericorvia Pilot Roadmap

**Status:** candidate research plan; execution requires participating organisations and approvals

**Target duration:** 9-12 months after the research MVP gate

**Execution package:** see the versioned [pilot kit](../pilot/README.md) for onboarding, protocol, data management, DPIA screening, result scoring and blank registers.

## Objective

Determine, with reproducible evidence, whether commercial-to-financial relationships survive real invoice, payment, bank and ERP transformations; measure the resulting costs; and decide among H0-H3 without exposing unnecessary transaction data.

## Entry gate

The pilot may start only when:

- the research MVP deliverables are reviewed;
- applicable standards and message versions are fixed for each test;
- synthetic fixtures pass in every candidate implementation;
- participant roles and system boundaries are documented;
- DPIA screening, security review and legal approval are complete;
- no production artifact will be committed to the public repository;
- raw-evidence custodians and retention schedules are agreed;
- success, stop and incident criteria are signed off.

## Cohorts

| Cohort | Minimum diversity | Purpose |
|---|---|---|
| Microbusiness/SME | At least two accounting products and two banking products | Test affordability, usability and ordinary bank channels. |
| Enterprise | At least two ERP families, multi-bank configuration and more than one legal entity | Test transformations, allocations, audit export and migration. |
| Consumer/merchant | At least two merchant/payment arrangements | Test retrieval, partial refund and selective disclosure. |
| Banking/PSP | Originator and beneficiary sides, including one ERI-capable path if available | Observe transport, endpoint availability and product conditions. |
| E-invoicing | At least two access-point or solution providers | Test Peppol/document-profile continuity. |
| Assurance | Internal control and independent audit perspectives | Validate provenance, completeness and reconstruction. |

At least three EU/EEA jurisdictions should be represented. A convenience sample may support discovery but cannot justify EU-wide conclusions.

## Work packages

### WP1 - Test design and onboarding

- Select product/version/configuration combinations.
- Bind DC-01 through DC-08 to concrete participant flows.
- Prepare synthetic messages and expected relationship manifests.
- Train observers on cost and evidence logging.
- Test incident, revocation and withdrawal procedures.

**Exit evidence:** approved test plan, system inventory, synthetic dry run and risk register.

### WP2 - Simple control flow

- Execute one-invoice/one-payment cases.
- Verify source reference, scheme transport, beneficiary exposure, ERP matching and audit export.
- Establish a known-good baseline for H0.

**Exit evidence:** complete raw-to-ledger trace or documented break, with active and elapsed time.

### WP3 - Complex allocation and exception flows

- Aggregate payment.
- Instalments and partial payment.
- Deduction, residual item and dispute.
- Credit, return, refund and corrected invoice.
- Factoring/different payee.
- Fee or FX difference where legally and operationally applicable.

**Exit evidence:** field/occurrence preservation matrix and calculated balances at every boundary.

### WP4 - Consumer evidence

- Retrieve commercial evidence from consumer-available data.
- Link one basket item to return and refund.
- Test selective disclosure for merchant and warranty purposes.
- Test provider/account change and export.

**Exit evidence:** task completion, disclosure inventory, security/privacy observations and usability results.

### WP5 - Cost and control measurement

- Capture direct time and system events.
- Measure matching, false-match, exception and retrieval rates.
- Record implementation and recurring costs.
- Compare existing configuration, richer remittance and any candidate mapping/tooling.

**Exit evidence:** de-identified results with evidence grades, distributions and sensitivity analysis.

### WP6 - Independent review and decision

- Reproduce selected tests independently.
- Review security, privacy, accessibility and proportionality.
- Score H0-H3.
- Evaluate the ordered intervention options.

**Exit evidence:** public decision memorandum and contrary-evidence appendix.

## Test result classification

| Result | Meaning |
|---|---|
| Preserved | Value, type, occurrence and association remain usable. |
| Transported only | Present at an upstream boundary but unavailable downstream. |
| Flattened | Characters survive; structure or cardinality does not. |
| Truncated | Only part of the source content survives. |
| Reinterpreted | Value survives but its meaning/namespace changes or becomes ambiguous. |
| Conditional | Depends on product, arrangement, counterparty or channel. |
| Unsupported | Rejected or omitted. |
| Unknown | Evidence is insufficient. |

## Success thresholds

Thresholds must be fixed before observing results. At minimum, a candidate intervention must:

- reduce verified manual relationship/exception work versus the control;
- introduce no false match in the controlled sample;
- preserve all required occurrences and allocations in the scoped use case;
- support correction and supersession without silent overwrite;
- operate through at least two independent implementations;
- avoid central transaction-content storage;
- demonstrate a low-cost route for SMEs;
- pass security, privacy and accessibility reviews;
- offer export and provider-exit behavior.

No broad deployment claim may be made from a narrow sample.

## Stop conditions

Pause the affected work package immediately after:

- personal or confidential data exposure;
- uncontrolled production evidence entering public tooling;
- material mismatch between approved and actual data flow;
- evidence tampering or loss of provenance;
- participant withdrawal where lawful continuation is impossible;
- a false automatic match with financial effect;
- an unmitigated high-risk security or privacy finding.

Stop framework development if existing standards and configurations satisfy the validated requirements at proportionate cost.

## Deliverables

- Versioned system and message inventory.
- Synthetic and authorised real test manifests.
- Boundary-by-boundary preservation matrix.
- De-identified cost and usability results.
- Security/privacy/accessibility assessment.
- Conformance fixtures and mapping tests.
- H0-H3 decision memorandum.
- Recommendation to stop, guide, tool, extend/profile or specify.

## Public/private evidence split

Public artifacts include methodology, synthetic fixtures, field mappings, aggregated results and decisions. Raw production payloads, account identifiers, invoices, contracts and internal configurations remain with authorised custodians. Public records may store hashes or study references only when their privacy and evidentiary implications are assessed.
