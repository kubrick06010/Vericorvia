# Experiment: does bgERP keep invoice allocations from a camt.053 statement?

**Status:** synthetic laboratory test, non-normative; import stage only

**Date:** 2026-12-23

## Question

[Odoo](../odoo-camt053/README.md) and [Tryton](../tryton-camt053/README.md) lose structured invoice references. bgERP was chosen because its source code does read `RfrdDocInf`, so it could contradict that result.

## Method

bgERP's own statement parser, unchanged and at a pinned commit, reads the same 14 statement files. The rest of bgERP is not installed: the probe replaces only the lookups of the company's bank account, its currency and earlier imports. The output is the rows that bgERP would add to its bank register.

## Findings

Full table: [results/summary.md](results/summary.md). Both message versions behave identically.

1. **All invoice numbers survive.** Numbers in `RfrdDocInf` and `CdtrRefInf` are added to the payment reason, together with free text.
2. **The amount per invoice is lost in every aggregated structured case.**
3. **The two partial payments become the same record.** One file states the split between the invoices and the other does not. After the import they cannot be told apart.

The numbers show that reading structured references is practical. The amounts show that reading them is not enough.

## From reading the code

These points were not executed:

- The bank register has one field for the amount and one for the reason, and none for an amount per invoice.
- Matching looks for each document number in the reason and compares each document's total with the whole payment. It suggests documents; it does not state how much of the payment belongs to each.
- The register can keep a link to the source file.

## Limits

- Matching and posting were not run, so this does not show what a bgERP user obtains at the end.
- The statements are synthetic. It does not show that banks deliver these fields; see the [remittance trace](../../research/SEPA_Remittance_Trace.md).

## Reproduce

Requires Docker, and Python 3.9 or later. The image digest, the bgERP commit and the file checksums are pinned.

```bash
experiments/bgerp-camt053/run.sh
```
