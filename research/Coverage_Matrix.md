# Normative Coverage Matrix

**Status:** research draft

**Baseline:** 2026-07-12

**Purpose:** distinguish defined semantics, transport/process support and implementation evidence.

## Reading rules

The symbols below are deliberately conservative:

- **D** — defined by the cited specification.
- **C** — conditional or constrained coverage.
- **O** — explicitly outside scope or requires an external process.
- **?** — not yet verified from a primary normative source.
- **N/A** — not a responsibility of that component.

`D` does not mean mandatory population, universal transport, persistence, market adoption or availability through bank/ERP interfaces. Those are separate tests.

## Layer separation

| Layer | Question | Typical evidence |
|---|---|---|
| Semantics | Can the relationship be expressed? | EN 16931 business terms, UBL/ISO 20022 message definitions. |
| Process | Is there a defined message and choreography? | Peppol BIS profiles, EPC scheme rulebooks. |
| Transport | Is it required to reach the next party unchanged? | Network and scheme implementation guidelines. |
| Return | Does status or settlement information come back? | Invoice Response, bank-to-customer reporting. |
| Exposure | Can an ERP/customer retrieve and use it? | Bank channel and ERP API/file documentation. |
| Evidence | Is provenance, integrity and retention established? | Law, trust services, archives and audit controls. |

## Lifecycle coverage

| Lifecycle capability | EN 16931 / Peppol Billing | Peppol procurement profiles | ISO 20022 / SEPA | ViDA | eIDAS/EUDI | Implementation proof | Current assessment |
|---|---:|---:|---:|---:|---:|---:|---|
| Identify parties | D | D | D for payment actors | D for reportable parties | D for identity/attributes | ? | Multiple identifiers exist; cross-domain equivalence is unproven. |
| Buyer/order routing reference | D/C | D | C as remittance data | C through invoice/report data | N/A | ? | Expressible in invoice/order flows; payment propagation requires testing. |
| Order and order-line relationship | C | D | N/A except carried references | N/A | N/A | ? | Peppol Ordering defines header and line references. Adoption is not established. |
| Despatch/receipt reference | D/C | D in relevant BIS | N/A except carried references | C if present in invoice data | N/A | ? | Invoice has document-level references; cardinality and multi-delivery cases need tests. |
| Invoice identifier | D | C | C as structured/unstructured remittance | D for reporting | N/A | ? | Strong semantic coverage; preservation into bank reporting is unproven. |
| Preceding invoice / credit relationship | D (0..n in current Peppol Billing) | N/A | C if referenced | D/C | N/A | ? | Expressible in billing; propagation outside the billing flow is unknown. |
| Payment reference requested by seller | D/C; Peppol restricts it to at most one | N/A | D/C | C | N/A | ? | Potential cardinality mismatch for complex settlement must be tested. |
| Payment initiation status to seller | N/A | D/C through Invoice Response | D at payment layer | N/A | N/A | ? | Peppol Invoice Response is informative, one-directional and optional in sequence. |
| Partial payment status | N/A | C through Invoice Response clarification | D/C in financial messages | N/A | N/A | ? | Expressible, but linkage to actual settlement and balances is unverified. |
| Final settlement confirmation | N/A | C; buyer-originated “Paid” status | D in payment/bank reporting layers | N/A | N/A | ? | Buyer status is not independent bank settlement proof. |
| Refund/reversal relationship | C through credit/correction references | O/? | D/C at payment layer | C for fiscal data | N/A | ? | Cross-layer linkage is a priority difficult case. |
| Many invoices to one payment | C; single payment reference restriction is relevant | N/A | D/C through optional ERI structured remittance | N/A | N/A | ? | Up to 999 structured occurrences exist, but participation, arrangements and bank/ERP exposure constrain availability. |
| One invoice to multiple payments | C outside a single invoice snapshot | C through repeated responses | D/C | N/A | N/A | ? | No evidence yet of a shared durable state model across the layers. |
| Dispute dialogue | C through invoice status/reasons | O for bidirectional discussion in Invoice Response | Payment exceptions only | N/A | N/A | ? | Peppol explicitly sends some follow-up outside the profile. |
| Accounting entry reference | D/C via accounting cost/reference | N/A | C in customer reporting | N/A | N/A | ? | Internal posting semantics and portable ledger links are unverified. |
| Audit support documents | D/C through references or attachments | C | N/A | C for tax audit/reporting | D for signatures/seals/attributes | ? | Provenance and retention remain separate from mere attachment support. |
| Persistent end-to-end transaction graph | ? | ? | ? | O as stated policy purpose | O as identity purpose | ? | Central Vericorvia hypothesis; no conclusion yet. |

## Reference-level inventory

| Relationship / datum | Standard element or process | Cardinality / constraint observed | Source | Open test |
|---|---|---|---|---|
| Buyer reference | EN 16931 BT-10 / Peppol `cbc:BuyerReference` | Peppol requires buyer reference or purchase-order reference | [Peppol BIS Billing](https://docs.peppol.eu/poacc/billing/3.0/2025-Q2/bis/) | Is it preserved in downstream ERP exports and payment preparation? |
| Purchase order reference | EN 16931 BT-13 / `cac:OrderReference/cbc:ID` | 0..1 at invoice header in the examined Peppol syntax | [Peppol Billing syntax](https://docs.peppol.eu/poacc/billing/3.0/2023-Q4/syntax/ubl-invoice/) | How are invoices covering multiple purchase orders represented? |
| Order-line reference | Peppol invoice line / ordering profiles | At most one referenced PO line per invoice line under Peppol restriction | [Peppol BIS Billing](https://docs.peppol.eu/poacc/billing/3.0/2025-Q2/bis/) | Can splitting/merging line relationships be represented without extensions? |
| Preceding invoice reference | EN 16931 billing reference | 0..n in examined Peppol syntax | [Peppol Billing syntax](https://docs.peppol.eu/poacc/billing/3.0/2023-Q4/syntax/ubl-invoice/) | Test credit, correction, cancellation and chain depth. |
| Despatch advice reference | EN 16931 / UBL document reference | 0..1 at document level in examined Peppol syntax | [Peppol Billing syntax](https://docs.peppol.eu/poacc/billing/3.0/2023-Q4/syntax/ubl-invoice/) | Test multiple deliveries per invoice. |
| Receipt advice reference | EN 16931 / UBL document reference | 0..1 at document level in examined Peppol syntax | [Peppol Billing syntax](https://docs.peppol.eu/poacc/billing/3.0/2023-Q4/syntax/ubl-invoice/) | Test multiple receipts and acceptance exceptions. |
| Supporting document | EN 16931 BG-24 / additional document reference | 0..n; ID mandatory per group; external or embedded content possible | [Peppol syntax](https://docs.peppol.eu/poacc/billing/3.0/2025-Q2/syntax/ubl-invoice/cac-AdditionalDocumentReference/) | Integrity, access lifetime and privacy controls are not proven by attachment support. |
| Payment reference | EN 16931 BT-83 / UBL payment ID | Peppol UBL restriction: maximum one | [Peppol BIS Billing](https://docs.peppol.eu/poacc/billing/3.0/2025-Q2/bis/) | Map to ISO 20022 structured and unstructured remittance and EPC ERI option. |
| Invoice-processing status | Peppol BIS Invoice Response | One status per message; statuses may be omitted; seller cannot request automatically | [Peppol Invoice Response 3.2](https://docs.peppol.eu/poacc/upgrade-3/profiles/63-invoiceresponse/) | Measure support by access points, buyers and ERP products. |
| Partial-payment indication | Peppol Invoice Response `PD` + `PPD` clarification | Repeatable response; informative buyer message | [Peppol Invoice Response 3.2](https://docs.peppol.eu/poacc/upgrade-3/profiles/63-invoiceresponse/) | Reconcile against authoritative bank settlement and remaining balance. |
| Payment end-to-end identifier | ISO 20022 / EPC SCT AT-T014 | Originator payment-transaction reference; default “Not provided” when absent | [EPC 2025 SCT rulebook v1.1](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/2025-sepa-credit-transfer-rulebook-version-11) | Do not confuse the payment transaction reference with an invoice identifier. |
| Ordinary remittance information | EPC SCT AT-T009 | Unstructured content max. 140 characters; full-and-unaltered forwarding/delivery required | [EPC 2025 SCT rulebook v1.1](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/2025-sepa-credit-transfer-rulebook-version-11) | Sample beneficiary interfaces and ERP imports. |
| Extended structured remittance | EPC SCT ERI AT-T011 | Up to 999 × 280-character structured occurrences; optional participation and delivery arrangements | [EPC 2025 SCT rulebook v1.1, Annex V](https://www.europeanpaymentscouncil.eu/document-library/rulebooks/2025-sepa-credit-transfer-rulebook-version-11) | Test multi-invoice allocation across participating and non-participating PSPs. |

## Difficult-case conformance scenarios

| ID | Scenario | Relationship that must survive | Pass evidence |
|---|---|---|---|
| DC-01 | One invoice paid in three instalments | invoice ↔ each payment ↔ remaining balance | Payer initiation, scheme messages, payee report and both ERP ledgers agree. |
| DC-02 | One payment settles twenty invoices | payment ↔ all invoices and allocated amounts | All references and allocations reach beneficiary without proprietary side channel. |
| DC-03 | Invoice spans three purchase orders and five deliveries | invoice lines ↔ PO lines ↔ delivery/receipt lines | Standard-valid messages preserve all relationships. |
| DC-04 | Credit note after partial payment | original invoice ↔ payment ↔ credit ↔ refund/netting | Accounting and bank evidence reconstruct the sequence without manual inference. |
| DC-05 | Factored invoice | order/invoice ↔ supplier ↔ payee/factor ↔ settlement | Identity and entitlement remain explicit without exposing unnecessary data. |
| DC-06 | Fee and FX deduction | gross invoice ↔ payment ↔ fee/FX ↔ net receipt | Reconciliation explains the difference in structured form. |
| DC-07 | Rejected invoice later corrected | original ↔ response/dispute ↔ corrected invoice ↔ payment | Status history and replacement relationship remain unambiguous. |
| DC-08 | Consumer purchase and refund | merchant evidence ↔ payment ↔ receipt/invoice ↔ refund | Consumer can retrieve proof with proportionate privacy and no ERP dependency. |

## Provisional result

Current sources demonstrate substantial semantic and process coverage. The strongest candidate gap is therefore **not absence of references**, but possible failure of consistent cardinality, propagation, return, implementation exposure and evidentiary continuity across independently governed layers. This remains a hypothesis until the difficult-case tests and implementation sample are completed.
