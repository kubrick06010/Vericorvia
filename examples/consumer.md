# Consumer Use Case: Purchase Evidence and Refund

**Status:** research scenario, not an Vericorvia design

## Purpose

Test whether a consumer can retrieve and prove the relationship among a purchase, merchant receipt or invoice, card or account payment, return and refund without exposing a complete bank history or relying indefinitely on one merchant application.

## Actors

- Consumer.
- Merchant and point-of-sale/e-commerce system.
- Acquirer, issuer and payment scheme, or account-to-account PSPs.
- Receipt/invoice delivery service where used.
- Warranty, insurer, tax authority or dispute-resolution body where applicable.

## Scenario

A consumer buys an appliance, loses the paper receipt, and returns the item six months later under the applicable merchant and legal conditions. The merchant can locate the sale from a payment token and approximate date, but the bank transaction contains only merchant, date and total amount. The original basket contained three items. The merchant issues a partial refund for one item.

## Required relationship

```text
COMMERCIAL-SALE-001
├── merchant receipt/invoice
│   ├── ITEM-A → retained
│   ├── ITEM-B → returned
│   └── ITEM-C → retained
├── original payment → aggregate amount
├── return event → ITEM-B
└── refund payment → ITEM-B amount
```

The consumer needs a verifiable relationship, not a public universal dossier containing the basket.

## Existing candidate mechanisms

- Merchant order and receipt identifiers.
- Card/acquirer/issuer transaction references or account-payment identifiers.
- E-commerce account history and emailed receipts.
- Structured electronic invoices where one is issued.
- EUDI Wallet identity, signature and attribute capabilities as a possible trust dependency—not assumed to be a receipt repository.

## Questions to test

1. Does the bank or payment interface expose a stable reference that the merchant can map back to the sale?
2. Can the merchant return only the evidence needed for the claim, rather than a complete customer profile?
3. Does the receipt remain retrievable if the merchant app, email address or service provider changes?
4. Can a partial refund be linked to the specific returned line rather than only to the original total?
5. Can the consumer export the evidence in a portable format?
6. Can a verifier confirm issuer, integrity and status without learning unrelated purchases?
7. What retention, erasure and legal-record duties apply in the relevant jurisdiction?

## Failure points

- A bank entry proves that money moved but not which goods were purchased.
- A receipt describes the basket but may not contain a durable payment reference.
- Card transaction references may be PSP-facing and not available to the consumer.
- Merchant lookup may depend on a proprietary token or full card details.
- A refund may appear as a new transaction with no consumer-visible reference to the sale.
- Email/PDF evidence may be human-readable but difficult to validate or reconcile automatically.
- Centralising line-item purchase data would create disproportionate privacy and security risks.

## Pass criteria

- The consumer can discover and retrieve the commercial evidence using data already available to them.
- The merchant can resolve the payment-to-sale link without receiving unnecessary account history.
- Returned item and refund are explicitly linked to the relevant sale line.
- Evidence is portable and independently verifiable for a defined period.
- Revocation, correction and supersession are visible.
- The flow works without requiring every purchase detail to enter a central registry.

## Minimum disclosure test

| Verifier | Necessary disclosure | Data that should normally remain hidden |
|---|---|---|
| Merchant processing return | Sale, item, buyer entitlement where required, payment/refund reference | Other bank transactions and unrelated identity attributes. |
| Warranty provider | Product, purchase date, seller and applicable entitlement | Payment account, other basket lines and full address unless required. |
| Auditor or tax authority | Records required by applicable law and audit scope | Unrelated consumer activity. |
| Consumer | Full evidence relating to their transaction | Other customers' or internal merchant data. |

## Evidence bundle for a pilot

- Redacted receipt/invoice payload and rendered copy.
- Merchant order/transaction record.
- Consumer-visible bank or card record.
- Acquirer/issuer reference mapping where legally and contractually accessible.
- Return and refund records.
- Retrieval attempts after account/email/provider change.
- Privacy threat model and data-retention schedule.

## Falsification value

If existing merchant, payment and portable-wallet mechanisms already satisfy these criteria across representative providers, Vericorvia should publish implementation guidance rather than define a new consumer evidence mechanism.
