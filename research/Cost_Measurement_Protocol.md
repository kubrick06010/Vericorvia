# Cost Measurement Protocol

**Status:** pilot-ready research instrument

**Date:** 2026-07-12

## Objective

Measure the incremental cost caused by broken or unusable relationships among commercial documents, payments and accounting records. The study must not attribute all invoice-processing cost to the specific interoperability gap Vericorvia investigates.

## Cost boundary

Vericorvia distinguishes:

- **baseline processing cost:** work required even in a fully interoperable process;
- **format cost:** capture or conversion from paper/PDF/unstructured input;
- **relationship cost:** locating, matching and validating links among existing records;
- **exception cost:** investigating differences, disputes, returns and corrections;
- **integration cost:** implementation, mapping, testing, maintenance and provider fees;
- **control cost:** approval, fraud prevention, privacy, security, audit and retention;
- **failure cost:** duplicate/incorrect payment, missed discount, late fee, write-off and recovery;
- **transition cost:** parallel operation, training, migration and supplier/customer onboarding.

Only relationship and avoidable exception/integration costs directly support the Vericorvia business case.

## Units of observation

Measure at event and case level, not only through annual estimates:

| Unit | Start | End | Primary measure |
|---|---|---|---|
| Document retrieval | Need for evidence identified | Correct artifact and version obtained | Active minutes, elapsed time, systems/people contacted. |
| Payment matching | Bank entry available | Open item(s) correctly cleared | Automatic/manual status, touches, confidence and elapsed time. |
| Difference resolution | Mismatch detected | Agreed accounting outcome posted | Actors, messages, documents, corrections and days outstanding. |
| Audit reconstruction | Sample selected | Evidence accepted or exception raised | Retrieval time, missing edges and reliance on manual assertion. |
| Consumer proof/refund | Consumer initiates claim | Claim decided and refund evidenced | Consumer/merchant effort, disclosure and elapsed time. |
| Integration change | Requirement/version identified | Change operating and accepted | Internal/external hours, fees, defects and maintenance. |

## Sampling frame

The pilot should include, where feasible:

- at least three EU/EEA jurisdictions;
- self-employed/microbusiness, SME and large-enterprise participants;
- structured eInvoice, PDF and paper-originated cases;
- at least three banks/PSPs and three accounting/ERP product families;
- routine matches and the difficult cases DC-01 through DC-08;
- both successful automation and exception cases;
- consumer cases separated from B2B accounting cases.

Convenience samples may inform discovery but cannot support market-wide cost estimates.

## Event log schema

| Field | Type | Definition |
|---|---|---|
| `case_id` | pseudonymous identifier | Links observations without exposing transaction content. |
| `case_type` | controlled code | Retrieval, matching, dispute, audit, refund or integration. |
| `jurisdiction` | country code | Relevant operating/legal context. |
| `organisation_band` | controlled code | Individual, micro, SME, large, public authority. |
| `source_format` | controlled code | Structured invoice, PDF, paper, bank XML, API, CSV, legacy. |
| `systems_crossed` | integer | Distinct applications or portals used. |
| `people_contacted` | integer | Distinct people/teams needed. |
| `manual_touches` | integer | Discrete human interventions. |
| `active_minutes` | decimal | Hands-on labour time. |
| `elapsed_hours` | decimal | Calendar duration to resolution. |
| `reference_available` | boolean/unknown | Required identifier exists at source. |
| `reference_preserved` | boolean/unknown | Identifier survives relevant boundaries. |
| `relationship_typed` | boolean/unknown | Meaning/cardinality is machine-readable. |
| `outcome` | controlled code | `auto_resolved`, `manually_resolved`, `unresolved`, `error_write_off` or `false_match`. |
| `error_value` | currency amount | Financial exposure, not automatically treated as realised loss. |
| `evidence_grade` | A–D | Direct system evidence through self-reported estimate. |

Do not collect invoice lines, names, account numbers or free-text descriptions unless indispensable and approved under the study's data-protection protocol.

## Evidence grades

- **A — direct:** timestamped system logs, payloads, workflow events or controlled observation.
- **B — corroborated:** time record plus artifacts/interviews from more than one actor.
- **C — self-reported:** structured interview, diary or survey without direct logs.
- **D — modelled:** assumption or secondary estimate applied to volumes.

Results must state the grade and may not pool grades without sensitivity analysis.

## Cost calculation

For case `i`:

```text
labour_cost_i = active_hours_i × loaded_hourly_rate(role, jurisdiction)

case_cost_i = labour_cost_i
            + external_fees_i
            + verified_failure_cost_i
            + allocated_integration_cost_i
```

Report medians, percentiles and exception rates. Means alone are misleading because a small number of disputes can dominate cost.

Integration cost must be annualised over an explicitly stated useful life and divided by the relevant transaction volume. Provide low/base/high sensitivity cases.

## Before/after or matched comparison

Preferred designs, in descending strength:

1. controlled replay of the same cases through two configurations;
2. phased implementation with before/after measurement and stable case mix;
3. matched organisations or transaction cohorts;
4. process-based model using directly observed task times;
5. survey estimate, clearly labelled as weaker evidence.

Avoid comparing paper-heavy microbusinesses with highly automated enterprises and attributing the full difference to one standard.

## Required outcome metrics

- cost per transaction and per exception;
- straight-through-processing rate;
- correct automatic-match rate;
- false-match rate;
- percentage of cases requiring external email/portal evidence;
- retrieval time at median, p90 and p95;
- unresolved or written-off value;
- days to payment/refund/dispute resolution;
- implementation cost by organisation band;
- minimum viable volume / payback threshold;
- personal-data fields disclosed per workflow.

## Existing benchmarks and limitations

### Australia

The ATO's Peppol value assessment uses estimated shared sender/receiver processing costs of AUD 30.87 for paper, AUD 27.67 for PDF and AUD 9.18 for an eInvoice. The calculation is based on task time and exception assumptions derived from Deloitte Access Economics estimates. These figures are useful for modelling format automation, but they are not direct measurements of the narrower document-to-payment relationship cost.

Source: [ATO — Peppol eInvoicing Value Assessment](https://www.ato.gov.au/api/public/content/0-0d9f854c-03cd-415f-a634-9f7d9447e280).

### European Union

A Commission evaluation of invoicing rules estimated about EUR 920 million in administrative-burden reductions from increased e-invoicing over 2015–2017, including about EUR 540 million in 2017. This is regulatory/e-invoicing impact evidence, not a measure of present-day reconciliation and retrieval cost.

Source: [European Commission — Evaluation of invoicing rules](https://taxation-customs.ec.europa.eu/document/download/4d0c0038-dd3f-4c63-9163-0585fcad1166_en).

The Commission's 2024 evaluation of Directive 2014/55/EU and current eInvoicing pages report continuing barriers to full automation and reuse. That supports further measurement but does not quantify the Vericorvia-specific gap.

Source: [European Commission — Report on Directive 2014/55/EU](https://single-market-economy.ec.europa.eu/publications/report-effects-directive-201455eu-internal-market-and-uptake-electronic-invoicing-public-procurement_en).

### New Zealand

Government material records actual agency onboarding costs: about one-third of 32 agencies reportedly became capable for under NZD 20,000, while most spent NZD 20,000–100,000, often as part of wider system upgrades. The same decision used an invoice-volume threshold because low-volume agencies may not recover implementation cost quickly. This is valuable evidence against assuming uniform cost-effectiveness.

Source: [MBIE — Improving Government Payment Times and Uptake of eInvoicing](https://www.mbie.govt.nz/dmsdocument/29864-improving-government-payment-times-for-domestic-trade-invoices-and-uptake-of-einvoicing-proactive-release-pdf).

## Decision thresholds

Before recommending a Vericorvia intervention, the study must show:

1. a reproducible relationship or exception cost after structured e-invoicing is already in place;
2. concentration at identifiable cross-system boundaries;
3. material frequency or severity for at least one target group;
4. lower total cost from the proposed profile/tooling than from existing alternatives;
5. no disproportionate burden on microbusinesses or consumers;
6. no benefit claim dependent on central collection of unnecessary transaction data.

## Publication package

Publish the blank instrument, controlled vocabularies, aggregation code, assumptions and de-identified summary data where lawful. Publish negative results and confidence intervals. Raw commercial or personal evidence remains with authorised custodians and is referenced through verifiable study records rather than uploaded publicly.
