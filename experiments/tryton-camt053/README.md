# Experiment: does Tryton keep invoice allocations from a camt.053 statement?

**Status:** synthetic laboratory test, non-normative

**Date:** 2026-12-23

## Question

The [Odoo experiment](../odoo-camt053/README.md) found that structured invoice references are lost when a bank statement is imported. Is that particular to Odoo, or does an independent ERP lose them too?

## Method

The same 14 statement files are imported into Tryton 8.2 with its official modules for SEPA statements and statement rules, against the same four open invoices. Tryton has no predefined matching rules, so each file is run in four ways:

- without rules;
- with a rule that requires the remittance text to be exactly one invoice number;
- with a rule that takes the first invoice number in the text;
- with a user who already knows the invoices, selects them in the stated order and keeps the amounts that Tryton fills in.

A Tryton rule can identify one invoice only, so no rule configuration can split a payment between several invoices.

## Findings

Full table: [results/summary.md](results/summary.md). Both message versions behave identically.

1. **All structured remittance is discarded.** Neither `RfrdDocInf` nor `CdtrRefInf` reaches the statement, in any field. Odoo kept creditor references at least as text.
2. **Free text is kept, but only a payment of one invoice is allocated by a rule.** With several numbers in the text, the user has to select the invoices.
3. **Wrong allocations by a rule are stopped.** The rule that takes the first number assigns the whole payment to one invoice, and Tryton refuses to post more than the invoice amount.
4. **A partial payment is still split wrongly by default.** When the user selects the invoices, Tryton fills them in order: 100.00 and 200.00, with nothing for the fourth. The customer paid 100.00, 150.50 and 49.50. This is posted without a warning, and the structured message that states the right split was not read.
5. **The evidence is not destroyed.** The original file is kept with the statement.

## Comparison

| | Odoo 18 with OCA modules | Tryton 8.2 |
|---|---|---|
| Invoice numbers in free text | Kept | Kept |
| Creditor references (`CdtrRefInf`) | Kept as text, amounts lost | Lost |
| Invoice references (`RfrdDocInf`) | Lost | Lost |
| Amount per invoice | Lost | Lost |
| Several invoices in free text | Matched automatically | Manual selection |
| Partial payment of several invoices | Wrong proposal | Wrong amounts filled in |
| Allocates more than was paid | Yes, if the proposal is accepted | No |
| Original file kept | Yes | Yes |

Two independent implementations lose the same relationship at the same boundary, although the message standard can represent it. This supports H2, an implementation gap, over a missing standard. The [overview](../README.md) compares more products.

## Cause

`account_statement_sepa` reads `RmtInf/Ustrd` and nothing under `RmtInf/Strd`. The development branch did the same when checked on 2026-12-23.

## Other defects seen

These were checked with modified copies of the inputs and are not part of `results/`:

- In `camt.053.001.08`, an entry of 400.00 with two transactions of 100.00 and 300.00 is imported as two transactions of 400.00. The importer does not read `TxDtls/Amt`. Version `.02` with `AmtDtls/TxAmt` is imported correctly.
- A statement whose booking date is given as `BookgDt/DtTm` cannot be imported.

## Limits

- One configuration of one version. The rules were written for this test; a custom module could do more.
- The statements are synthetic. It does not show that banks deliver these fields; see the [remittance trace](../../research/SEPA_Remittance_Trace.md).
- It does not measure how often this happens or what it costs.
- It runs on SQLite in memory, not on PostgreSQL.

## Reproduce

Requires Docker, and Python 3.9 or later. The image digest and the Tryton packages are pinned. The container has no network access when it runs and nothing is stored in it.

```bash
experiments/tryton-camt053/run.sh
```

| File | Purpose |
|---|---|
| `../odoo-camt053/scenarios.json`, `../odoo-camt053/inputs/` | Shared scenarios and statements |
| `tryton_probe.py` | Runs inside the container and records what Tryton stored and did |
| `summarise.py` | Compares observations with the correct allocations |
| `results/` | Raw observations and generated summary |
