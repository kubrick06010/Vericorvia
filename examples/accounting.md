# Accounting Use Case: Partial Payment, Deduction and Residual Item

**Status:** research scenario, not an Vericorvia design

## Purpose

Test whether a buyer and supplier can preserve the relationship among an invoice, a partial payment, an agreed deduction and the remaining open balance across their independent accounting systems and banks.

## Scenario

A supplier issues an invoice for EUR 10,000. The buyer pays EUR 9,700, deducting EUR 300 under a disputed service-level clause. The supplier posts the receipt, clears EUR 9,700 and creates a residual item for EUR 300. Later, the parties agree to a EUR 200 credit note and a final EUR 100 payment.

## Required event chain

| Sequence | Event | Amount | Relationship required |
|---:|---|---:|---|
| 1 | Invoice issued | 10,000 | Contract/order/delivery → invoice. |
| 2 | Partial payment initiated and settled | 9,700 | Payment → invoice plus allocation. |
| 3 | Deduction/dispute recorded | 300 | Reason/evidence → invoice balance. |
| 4 | Residual item created | 300 | Residual ledger item → original invoice and payment. |
| 5 | Credit note issued | 200 | Credit note → disputed invoice/amount. |
| 6 | Final payment settled | 100 | Payment → residual item. |
| 7 | Account closed | 0 | All events → final state and audit trail. |

## Systems and boundaries

```text
Supplier billing/AR
  → e-invoice network
Buyer AP/workflow
  → payment initiation
Buyer PSP → SEPA → Supplier PSP
  → bank reporting
Supplier cash application/GL
  ↔ dispute and credit-note process
```

## Existing candidate mechanisms

- EN 16931 invoice, preceding-invoice and payment-reference terms.
- Peppol Invoice Response status and clarification codes.
- ISO 20022/SEPA remittance, end-to-end payment reference and return/inquiry datasets.
- ERP document numbers, clearing documents, reason codes and residual items.

## Failure points

1. Payment remittance may identify the invoice but not explain the EUR 300 difference.
2. A Peppol invoice response is buyer-originated and informative; it is not bank settlement evidence.
3. The deduction reason may travel in email or a supplier portal rather than a structured shared event.
4. ERP residual-item identifiers are internal and may not be returned to the buyer.
5. The credit note may reference the invoice but not the exact dispute event or residual item.
6. The final EUR 100 payment can clear the balance internally while leaving the counterparty's state inconsistent.

## Pass criteria

- Both ledgers calculate the same balance after every event.
- Payment settlement evidence is distinguishable from approval or initiation status.
- Deduction reason, dispute state and resolution are machine-readable or explicitly linked.
- Credit note and final payment point to the correct original obligation or residual state.
- Every correction supersedes rather than silently overwrites prior evidence.
- An auditor can reconstruct the sequence without relying on personal email.

## Metrics

- Automatic-match rate before and after using structured references.
- Number of manual touches and systems opened.
- Time from bank credit to correct clearing.
- Age and value of residual items.
- False-match and duplicate-clearing rate.
- Percentage of exceptions requiring free-text/email evidence.

## Falsification value

If current Peppol, ISO 20022/SEPA and common ERP interfaces preserve the complete sequence reproducibly, Vericorvia should document that implementation pattern instead of defining new events.
