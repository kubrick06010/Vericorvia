# Preliminary Gap Analysis

**Status:** hypothesis framing — not a finding  
**Date:** 2026-07-12

## Candidate problem

European systems may exchange individual commercial and financial documents successfully while still losing the relationship between them across organisational and technical boundaries. The candidate gap is therefore not “Europe lacks e-invoicing” or “payments lack references.” It is whether the complete relationship is portable, structured, returned after settlement, retained and usable by all relevant actors.

## What existing components appear to cover

| Component | Apparent primary role | What must not be assumed |
|---|---|---|
| EN 16931 | Semantic core and syntaxes for electronic invoices | That invoice semantics cover the full order-to-audit lifecycle. |
| ViDA | VAT e-invoicing and digital reporting legal framework | That tax reporting provides commercial or accounting traceability for every actor. |
| Peppol | Document interoperability, participant discovery and transport profiles | That every lifecycle event and payment-return reference is supported and universally adopted. |
| ISO 20022 | Structured financial messages including remittance information | That all data is populated, transported without loss and exposed consistently by banks. |
| SEPA/EPC schemes | Payment-scheme rules and implementation guidance | That a payment reference is a durable multi-document commercial graph. |
| eIDAS/EUDI | Identity, attributes and trust services | That identity and signatures define commercial transaction semantics or retention. |
| ERP/accounting systems | Internal document flow, postings, matching and controls | That identifiers and relationships remain interoperable outside a configured installation. |

## Candidate gap requirements

A gap would be material only if existing mechanisms cannot jointly and practically satisfy requirements such as:

- stable references across organisations without a central commercial-data repository;
- explicit links among orders, fulfilments, invoices, credit notes, payments and refunds;
- one-to-many and many-to-one relationships;
- partial payment, aggregation, fees, currency conversion and netting;
- return of settlement status and usable reconciliation data;
- provenance and integrity evidence without exposing unnecessary line-item or personal data;
- consistent ERP and bank ingestion/export;
- accessibility to citizens, microenterprises and self-employed users;
- correction, retention and deletion rules compatible with legal obligations and GDPR.

## Falsification tests

Vericorvia's central hypothesis should be rejected or narrowed if current standards, profiles and common implementations already:

1. express the required relationships without proprietary extensions;
2. preserve them through invoice and payment networks;
3. return them in bank reporting and expose them through practical APIs/files;
4. support the difficult cardinality and exception cases;
5. do so with documented adoption and proportionate cost.

## Risks of premature design

- Duplicating an EN 16931 extension, Peppol process or ISO 20022 element.
- Confusing legal mandates with technical adoption.
- Creating a universal identifier without governance, collision or privacy analysis.
- Turning traceability into centralised surveillance or excessive data retention.
- Optimising for large ERP environments while burdening smaller actors.
- Making environmental claims without lifecycle evidence.

## Current conclusion

The sources reviewed establish meaningful but bounded capabilities in invoice semantics, tax reporting, financial messaging and digital identity. They do **not yet establish either the existence or absence of the proposed end-to-end gap**. The next decisive artifact is a field-and-event coverage matrix based on current normative documents and real implementation flows.
