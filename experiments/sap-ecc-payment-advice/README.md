# Experiment: does SAP ECC split a partial payment correctly when it knows the amount per invoice?

**Status:** synthetic laboratory test, non-normative; not reproducible from this repository

**Date:** 2026-12-23

## Question

The [open-source ERPs](../README.md) lose the amount per invoice when they import a `camt.053` statement. Does an ERP allocate a partial payment correctly when it does receive that amount?

## Why the statements were not imported

The system is a demonstration installation of SAP ECC 6.0 EHP6 (`SAP_APPL` 606, support package 2). Its standard statement program, `RFEBKA00`, offers twelve formats and none is `camt` or XML. The transformations that SAP names for this format (`FIEB_CAMT053_V2_TO_FEB`, `FIEB_CAMT053_V8_TO_FEB`) are not installed either. This is a matter of version: SAP documents `camt.053` import for ERP and S/4HANA, for example in [KBA 3485355](https://userapps.support.sap.com/sap/support/knowledge/en/3485355).

## Method

A fictitious customer has open invoices of 100.00, 250.50 and 49.50 EUR and pays 300.00 EUR: 100.00, 150.50 and 49.50. An older invoice of 75.25 is never mentioned. The payment is posted with `POSTING_INTERFACE_CLEARING`, the function that SAP's statement posting uses, in two ways:

1. **Without a payment advice.** Only the three invoice references are given, as if they had been found in the remittance text.
2. **With a payment advice.** Each advice line (table `AVIP`) has an invoice reference and the amount paid.

Each payment had its own set of four identical invoices. All documents were reversed afterwards.

## Findings

| | Without advice | With advice |
|---|---|---|
| Invoices found | 3 | 3 |
| Result | Refused: "The difference is too large for clearing" | Posted |
| Invoice of 100.00 | Open | Settled |
| Invoice of 250.50 | Open | Replaced by a residual item of 100.00, linked to the invoice |
| Invoice of 49.50 | Open | Settled |
| Unmentioned invoice | Open | Open |

1. **With the amount per invoice, the split is exactly right** and needs no manual work.
2. **Without it, SAP did not guess in this configuration.** The same error is documented for bank statements in [KBA 1676001](https://userapps.support.sap.com/sap/support/knowledge/en/1676001). Other SAP products can be set to guess: S/4HANA Cloud has an [algorithm](https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/e06a7925f954416793cd34e0e9c667a1.html) that pays the oldest items first and the last one in part. Odoo proposes a wrong split and Tryton fills in wrong amounts for the same payment.

The missing piece is therefore the path from the statement to the allocation, not the ability to allocate. `RfrdDocInf/Nb` and `RfrdDocAmt/RmtdAmt` hold the same two values as an advice line.

## Limits

- No source was found that says whether SAP's standard `camt.053` import uses `RfrdDocInf` or `RfrdDocAmt`, or creates a payment advice from them.
- The advice was written directly for this test. It was not created from a bank statement, so this does not show that SAP reads these fields from `camt.053`.
- Statement import, its search algorithms and its posting rules were not run. Only the posting function was.
- One release, one company code and one tolerance setting.
- A first attempt failed because the advice lines had no account (`ABWBU`, `ABWKA`, `ABWKO`). An advice without them is not matched.
