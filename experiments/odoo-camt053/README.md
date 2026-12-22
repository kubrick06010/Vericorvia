# Experiment: does Odoo keep invoice allocations from a camt.053 statement?

**Status:** synthetic laboratory test, non-normative

**Date:** 2026-12-23

## Question

When a bank statement states which invoices a payment settles, and how much of each, does that information survive the import into an ERP and reach reconciliation?

## Method

Seven synthetic payments from one customer are written as `camt.053.001.02` and `camt.053.001.08` statements. They cover free text, structured creditor references (`CdtrRefInf`) and structured invoice references (`RfrdDocInf`), always with the amount per invoice in the structured cases. Each statement is imported into Odoo 18 Community with the OCA import and reconciliation modules, and the result is compared with what the statement said.

Every payment is imported against the same four open invoices, one of which is older and never mentioned. Each case runs with the default matching rules and again with rules that also search the notes and the reference.

## Findings

Full table: [results/summary.md](results/summary.md). Both message versions behave identically.

1. **Invoice numbers in `RfrdDocInf` are discarded.** Neither the number nor the amount appears on the statement line, in any field. No matching rule can recover them.
2. **The amount per invoice is discarded in every aggregated structured case.** Repeated creditor references survive only as one line of text in the notes, except the first.
3. **The least structured message works best by default.** Three invoice numbers in free text are matched automatically; the same payment with structured data is not matched. Creditor references are matched once the rules also search the notes and the reference.
4. **A partial payment can be allocated wrongly.** With numbers in free text, Odoo does not reconcile automatically, but it proposes settling the second invoice in full and leaving out the fourth. If a user validates that proposal, 250.50 EUR is applied where the customer paid 150.50, and 50.50 EUR is left on a payable account. The structured message states the right split, but Odoo does not read it.
5. **The evidence is not destroyed.** The original file stays attached to the statement, so an auditor can still recover the allocation by hand.

In the vocabulary of the [pilot roadmap](../../roadmap/Pilot.md), these occurrences are *unsupported* or *flattened* at the statement-to-ERP boundary. The message standard can represent the relationship and this implementation loses it, which is the H2 pattern.

## Cause

`account_statement_import_camt` reads `RmtInf/Ustrd` and `RmtInf/Strd/CdtrRefInf/Ref` only. It has no code for `RfrdDocInf` or `RfrdDocAmt`; the 16.0, 17.0 and 19.0 branches did not either when checked on 2026-12-23.

The excess in finding 4 has a separate cause in `account_reconcile_oca`: after each matched invoice, the amount still available grows instead of shrinking, so the second invoice is not capped. A rule without payment tolerance and with automatic reconciliation applies the excess without any user validation.

## Effect of correcting both causes

The experiment was repeated on 2026-12-23 with corrections proposed upstream for [reconciliation](https://github.com/OCA/account-reconcile/pull/1125) and [import](https://github.com/OCA/bank-statement-import/pull/1105), not yet reviewed. These runs are not part of `results/`.

| Scenario | Published modules | Corrected modules |
|---|---|---|
| `aggregate-referred-document` | Not matched | Matched automatically and correctly |
| `partial-referred-document` | Numbers and amounts lost; no proposal | Numbers and amounts shown in the notes; the proposal is still wrong |
| `partial-unstructured` | Proposal applies 350.50 EUR of a 300.00 EUR payment | Proposal stays within 300.00 EUR, but the split is still wrong |

Showing the amounts is not enough for partial payments: reconciliation would also have to use them.

## Limits

- One importer and one configuration; the [Tryton experiment](../tryton-camt053/README.md) repeats the test on a second ERP. This says nothing about Odoo Enterprise, which has its own importer, or about other products.
- The statements were written for this test. It does not show that banks deliver these fields. In SEPA, repeated structured remittance needs the optional ERI service and an arrangement with the beneficiary's bank; see the [remittance trace](../../research/SEPA_Remittance_Trace.md).
- It does not measure how often this happens or what it costs.
- The 18-month age limit of the matching rules is disabled so that results do not depend on the current date.

## Reproduce

Requires Docker with Compose, and Python 3.9 or later. Image digests and module commits are pinned. No port is published and the database is discarded.

```bash
experiments/odoo-camt053/run.sh
```

| File | Purpose |
|---|---|
| `scenarios.json` | Invoices, payments and correct allocations |
| `make_inputs.py`, `inputs/` | Statement generator and its output, checked against the official ISO 20022 schemas |
| `odoo_probe.py` | Runs inside Odoo and records what it stored and did |
| `evaluate.py` | Compares observations with the correct allocations |
| `results/` | Raw observations and generated summary |
