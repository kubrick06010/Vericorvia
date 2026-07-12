# Banking Use Case: Beneficiary Data Availability

**Status:** research scenario, not an Vericorvia design

## Purpose

Measure which SCT identifiers and remittance structures a beneficiary can actually obtain through bank channels and import into accounting software.

## Test payloads

1. Single invoice using an ISO 11649 structured creditor reference.
2. Single invoice using unstructured remittance.
3. Twenty invoices using ERI structured remittance and allocated amounts.
4. Partial payment with a stated remaining balance and reason.
5. Returned payment and later replacement payment.
6. Payment involving agreed fees or an FX-related difference where applicable.

## Channels to compare

- Online banking screen and downloadable receipt.
- ISO 20022 camt.052, camt.053 and camt.054 where offered.
- Bank API under the relevant customer contract.
- CSV and spreadsheet export.
- Legacy MT940 or local statement format.
- Direct ERP or treasury-management connector.

## Capture template

| Field | Payer input | Inter-PSP support | Bank received | UI | camt/API | CSV/legacy | ERP stored | Match usable |
|---|---|---|---|---|---|---|---|---|
| Invoice/reference document ID |  |  |  |  |  |  |  |  |
| Allocated amount |  |  |  |  |  |  |  |  |
| AT-T014 / EndToEndId |  |  |  |  |  |  |  |  |
| Structured creditor reference |  |  |  |  |  |  |  |  |
| Unstructured remittance |  |  |  |  |  |  |  |  |
| Return/reversal reference |  |  |  |  |  |  |  |  |
| Settlement date |  |  |  |  |  |  |  |  |
| PSP transaction reference |  |  |  |  |  |  |  |  |

## Evidence discipline

No bank is classified as supporting a field merely because its documentation names ISO 20022. The test must identify message version, element path, cardinality, actual populated payload and any transformation between channels. Screenshots alone are insufficient when machine-readable output is claimed.

## Pass criteria

- Ordinary remittance is exposed completely as required by the scheme.
- Structured content remains structured and repeated occurrences remain repeated.
- Transaction, commercial and PSP references are not conflated.
- Return and replacement flows preserve a link to the original payment.
- The ERP import retains all fields needed by a deterministic matching rule.
- Product prerequisites, fees and bilateral arrangements are disclosed.

## Result classification

- **Supported:** verified in an actual payload and usable after ERP import.
- **Transported only:** present at PSP boundary but unavailable downstream.
- **Flattened:** content survives but structure/cardinality is lost.
- **Truncated:** only part of the content survives.
- **Conditional:** depends on product, channel, arrangement or counterparty reachability.
- **Unsupported:** rejected or omitted.
- **Unknown:** documentation or test evidence is insufficient.
