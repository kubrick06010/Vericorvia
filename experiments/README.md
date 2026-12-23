# Experiments

**Date:** 2026-12-23

A `camt.053` bank statement can state which invoices a payment settles (`RfrdDocInf/Nb`) and how much of each (`RfrdDocAmt`). These experiments check whether open-source ERPs keep that information.

| Product | How it was checked | Free text | Creditor reference | Invoice number | Amount per invoice |
|---|---|---|---|---|---|
| [Odoo 18 with OCA modules](odoo-camt053/README.md) | Run, import to reconciliation | Kept | As text | **Lost** | **Lost** |
| [Tryton 8.2](tryton-camt053/README.md) | Run, import to posting | Kept | **Lost** | **Lost** | **Lost** |
| [bgERP](bgerp-camt053/README.md) | Run, import only | Kept | As text | As text | **Lost** |
| metasfresh | Code read | Kept | **Not read** | **Not read** | **Not read** |
| Axelor Open Suite | Code read | Kept | First one only | **Not read** | **Not read** |
| LedgerSMB | Code read | **Not read** | **Not read** | **Not read** | **Not read** |

## What this suggests

- **No product checked keeps the amount per invoice.** Without it, a partial payment of several invoices has to be split by hand or by guessing.
- **Reading the invoice numbers is feasible.** One of six products does it.
- The message standard already has a place for both, which supports H2, an implementation gap.

## When the amount is available

[SAP ECC](sap-ecc-payment-advice/README.md) cannot read `camt.053` in the installation tested, but it has a payment advice with one line per invoice and amount. With that advice, the partial payment that Odoo and Tryton split wrongly was split exactly. Without it, SAP refused to post.

## What it does not show

- Six products chosen because they are open source and import `camt.053` are not a sample of the market. The import of `camt.053` into commercial ERPs was not checked.
- The statements are synthetic. If banks rarely deliver these fields, there is little reason for an ERP to read them, and the gap would begin earlier in the chain. Evidence from real statements is needed to tell.

## Code read

Checked on 2026-12-23. These products were not run.

| Product | Commit | Where |
|---|---|---|
| metasfresh | `e546fe58efa9` | `de.metas.banking.camt53`, wrappers for versions 02, 04 and 08: only `getUstrd` |
| Axelor Open Suite | `e7cbea53bae8` | `CAMT53ToolServiceImpl.constructDescriptionFromNtry`: `Ustrd` and the first `CdtrRefInf/Ref` |
| LedgerSMB | `933acfd9ab99` | `FileFormats/ISO20022/CAMT053.pm`: amount, dates and bank references only |
