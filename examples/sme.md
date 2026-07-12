# SME Use Case: One Payment Settles Multiple Invoices

**Status:** research scenario, not an Vericorvia design

## Purpose

Test whether existing standards allow a small supplier to automatically reconcile one incoming SEPA payment against several electronic invoices without a proprietary side channel or manual lookup.

## Actors

- Buyer using an accounting or ERP system.
- Buyer payment service provider.
- Clearing and settlement mechanism.
- Supplier payment service provider.
- Supplier using SME accounting software.
- E-invoicing/access-point providers where applicable.

## Scenario

The supplier issues twenty EN 16931/Peppol invoices. The buyer approves them and sends one consolidated SEPA Credit Transfer. The payment amount equals the sum of all invoices, and no discount, fee or foreign exchange difference applies.

## Required relationship

```text
PAYMENT-001
├── INVOICE-001 → allocated amount
├── INVOICE-002 → allocated amount
├── …
└── INVOICE-020 → allocated amount
```

## Existing candidate mechanisms

- Each invoice carries its invoice identifier and may carry a payment reference.
- ISO 20022 structured remittance can express referenced documents and amounts.
- The SCT Extended Remittance Information option offers repeated structured remittance capacity.
- PSPs must preserve applicable remittance through the scheme under the EPC rules.

## Failure points to test

1. The buyer's ERP may flatten twenty invoice allocations into one text field.
2. The buyer's bank product may not offer ERI or may accept only ordinary 140-character remittance.
3. The beneficiary PSP may not participate in ERI.
4. The parties may lack the arrangements required for structured ERI delivery.
5. A non-XML customer interface may omit or flatten extended information.
6. The supplier's bank connector may expose only CSV or legacy statement data.
7. The accounting package may store the bank entry but discard repeated document references.
8. Matching may fail when identifiers use formatting variants or invoices were already partially cleared.

## Pass criteria

- All twenty invoice identifiers and allocated amounts are generated from the buyer ledger.
- They reach the beneficiary PSP in valid scheme messages.
- They are made available to the supplier in a structured, machine-readable channel.
- The accounting software imports every relationship without truncation or re-keying.
- The payment clears the correct twenty open items reproducibly.
- The resulting audit trail links the bank transaction and each cleared item.

## Evidence bundle

For a conformance test retain redacted copies of:

- invoice identifiers and source documents;
- payer payment file;
- inter-PSP evidence where an authorised participant can provide it;
- beneficiary camt/API/file payload;
- import log and matching result;
- exception and manual-intervention log;
- timing and labour measurements.

## Falsification value

If this scenario works across representative banks and SME accounting systems using existing standards and ordinary commercial arrangements, Vericorvia should not introduce a new mechanism for multi-invoice reconciliation. If it fails, the exact boundary—not a general claim about “fragmentation”—becomes the candidate intervention point.
