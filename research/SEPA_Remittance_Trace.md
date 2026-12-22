# SEPA Remittance Trace

**Status:** source-backed desk analysis

**Baseline:** EPC 2025 SEPA Credit Transfer Rulebook v1.1, effective 2025-10-05

**Version check, 2026-12-23:** [v1.2](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/2025-sepa-credit-transfer-rulebook-version-12) has applied since 2026-09-30. It states that its only change is to the address message element, so the remittance findings below are unaffected.

## Question

Can an invoice reference or allocation supplied by a payer survive a SEPA Credit Transfer and become usable by the beneficiary's accounting or ERP system?

## Short answer

For ordinary remittance information, the rulebook requires data supplied by the originator to be forwarded through the scheme and delivered to the beneficiary in full and without alteration. This is strong transport protection.

It does not by itself prove automated invoice allocation because:

- ordinary unstructured remittance is limited to 140 characters;
- the structured creditor reference is described as the preferred convention for a payment referring to a **single invoice**;
- extended structured remittance is an optional scheme feature requiring participant and customer/PSP arrangements;
- a payment may be rejected or returned when extended remittance reaches a PSP that does not participate in that option;
- without the relevant beneficiary arrangement, only the unstructured occurrence is delivered rather than the extended structured content;
- the rulebook permits some extended reference-party information to be omitted from non-ISO-20022-XML customer interfaces;
- DS-04 states what the beneficiary PSP must make available, but does not prove how a particular bank channel or ERP connector exposes or stores it.

The evidence therefore narrows the candidate gap: **scheme transport is stronger than initially assumed; customer-interface availability and complex allocation remain the likely breakpoints.**

## Trace by boundary

| Boundary | Dataset / artifact | Relevant data | Rulebook result | Residual question |
|---|---|---|---|---|
| Originator → originator PSP | DS-01 / customer-to-PSP instruction | AT-T009 remittance information; AT-T014 originator transaction reference | Full range may be supplied; the PSP must accept compliant C2PSP messages at customer request under stated conditions. | Which bank products accept XML pain.001 and structured remittance from SMEs? |
| Originator PSP → beneficiary PSP | DS-02 / inter-PSP payment | Amount, remittance, originator reference, settlement and PSP references | Remittance must be forwarded in full and unaltered through PSPs, intermediaries and CSM. | Which exact ISO elements and occurrences are permitted in ordinary versus ERI processing? |
| Beneficiary PSP → beneficiary | DS-04 / account reporting or customer interface | Remittance, originator reference, amount and selected party data | Present DS-02 attributes must be made available in full, subject to prior agreement; special rules apply to ERI and non-XML interfaces. | Is the data exposed through camt.053/054, API, CSV, MT940 or only screen text? |
| Beneficiary → ERP | Bank connector / import | Bank transaction and remittance payload | Not governed as an ERP integration by the cited SCT rulebook. | Does the connector preserve structure, repetition and identifiers, and can matching rules consume them? |

## Ordinary remittance

The SCT rulebook:

1. identifies AT-T009 as remittance information sent by the originator to the beneficiary;
2. limits unstructured remittance to 140 characters;
3. recommends the ISO 11649 structured creditor reference for identifying a payment referring to a single invoice;
4. requires remittance data to pass through originator PSP, intermediaries and clearing/settlement mechanisms in full and without alteration;
5. requires the beneficiary PSP to deliver received remittance data in full and without alteration.

This means that a simple invoice-to-payment reference is not absent from SEPA. Vericorvia must not propose a replacement merely to solve that simple case.

## Extended Remittance Information option

Annex V defines an ERI option with:

- AT-T010: one occurrence of up to 140 characters of unstructured remittance;
- AT-T011: up to 999 occurrences of 280 characters of structured ISO 20022 remittance information.

This capacity could represent multi-invoice allocation much more effectively than ordinary free text. However, it is not unconditional end-to-end availability:

- participating PSP reachability matters;
- a non-participating beneficiary PSP causes rejection/return unless an originator arrangement permits removal of structured occurrences and transmission of only unstructured remittance;
- delivery of AT-T011 to the beneficiary depends on an arrangement between beneficiary and beneficiary PSP;
- without that arrangement, only AT-T010 is delivered.

Therefore “ISO 20022 supports many invoice references” and “a beneficiary ERP receives many invoice references” are different claims.

## Transaction identifiers are not invoice identifiers

AT-T014 is the originator's reference for the SEPA Credit Transfer transaction. If the originator supplies no reference, the scheme default is “Not provided.” It identifies the payment transaction from the originator perspective; it must not be treated as an invoice identifier unless the business process explicitly creates that relationship.

AT-T054 is an originator-PSP reference delivered unaltered to the beneficiary PSP. It is valuable for payment tracing but, again, is not inherently a commercial-document reference.

## Exceptions and reversals

The scheme defines structured reject, return, recall, request-for-recall and inquiry datasets. Several include an exact copy or clear reference to the original inter-PSP dataset. This is meaningful financial traceability. It does not automatically establish the accounting relationship among an original invoice, credit note, refund and replacement payment; that relationship must be tested across billing and ERP layers.

## Evidence grading

| Proposition | Grade | Basis |
|---|---|---|
| Ordinary SCT can carry invoice-related remittance data | Established | EPC rulebook sections 2.7, DS-01/02/04 and AT-T009. |
| Scheme actors must preserve ordinary remittance | Established | Explicit full-and-unaltered rule. |
| SCT has capacity for extensive structured remittance | Established, conditional | Annex V ERI option. |
| Every beneficiary can receive ERI structured content | Contradicted | Participation and arrangement conditions apply. |
| Every bank exposes received data in an ERP-ready structured channel | Not established | Requires bank-channel implementation sample. |
| SEPA alone creates a persistent commercial evidence graph | Not established | Payment identifiers and remittance are not a cross-domain graph by themselves. |

## Primary sources

- [EPC 2025 SCT Rulebook v1.1](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/2025-sepa-credit-transfer-rulebook-version-11), especially sections 2.7, 4.5, 4.7 and Annex V.
- [EPC Customer-to-PSP Implementation Guidelines 2025 v1.0](https://www.europeanpaymentscouncil.eu/document-library/implementation-guidelines/sepa-credit-transfer-customer-psp-implementation-1).
- [EPC Inter-PSP Implementation Guidelines 2025 v1.0](https://www.europeanpaymentscouncil.eu/document-library/implementation-guidelines/sepa-credit-transfer-inter-psp-implementation-1).

## Next evidence required

Select a diverse sample of European banks and ERP connectors and record, for each:

- accepted payment-initiation format and ISO 20022 version;
- support for structured creditor references and ERI;
- beneficiary reporting formats and versions;
- preservation of repeated structured remittance elements;
- API/CSV/MT940 truncation or flattening;
- mapping into open-item matching and residual-item processing;
- treatment of returns, recalls, fees and partial payments.
