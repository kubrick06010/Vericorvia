# ERP–Bank Interface Sample

**Status:** desk-research baseline; no live payload validation yet

**Date:** 2026-07-12

## Objective

Determine whether mainstream ERP products can import ISO 20022 bank reporting and reconcile payments, then identify what the documentation does **not** prove about preservation of commercial references.

## Interpretation rule

Support for `camt.053`, `camt.054`, “ISO 20022” or automatic reconciliation proves a product capability at a broad level. It does not prove that every ISO element, repeated remittance occurrence or source-to-invoice allocation is retained. Exact mapping requires a sample payload, transformation/configuration inspection and resulting database/application evidence.

## Initial product sample

| Product / baseline | Documented input or process | Documented reconciliation behavior | Configuration boundary | What remains unproven |
|---|---|---|---|---|
| SAP ERP 6.0 EHP8 | Electronic Bank Statement supports SWIFT MT940, MultiCash, BAI and XML; documentation covers note-to-payee interpretation | Can automatically post/assign incoming payments and manually reprocess unmatched items | Format, interpretation algorithms and enhancements; bank-specific quality matters | Exact XML versions in each ECC deployment; preservation of repeated structured remittance; field-to-table mapping. |
| SAP S/4HANA on-premise 2025 FPS01 | MBC import supports MT940/942, BAI and CGI-aligned `camt.053.001.02` / `camt.054.001.02`; transformations can be copied and adapted | Imported statements are processed using configured electronic-bank-statement logic | Delivered transformation plus bank-specific adaptations | Whether adaptation flattens ERI; compatibility with newer bank message versions; export of complete evidence graph. |
| SAP S/4HANA Cloud | Documents `camt.053.001.02`, `camt.054.001.02` and MT940 bank statement processing | Unmatched lines can be reprocessed or cleared manually | Supported file type/version and processing configuration | Full mapping/cardinality and treatment of repeated document references. |
| Microsoft Dynamics 365 Finance | EU functionality documents `camt.053` statement and `camt.054` notification imports; advanced reconciliation supports ISO 20022, MT940 and BAI2 | Imported bank statements can be reconciled against transactions; payment notifications and returns update or create journal information depending on flow | Electronic Reporting/transformation configuration; Microsoft warns banks may diverge and transformations may require updates | Which ISO elements survive the transformation into reconciliation entities; repeated remittance and ERI behavior. |
| Oracle Fusion Cloud Financials | Current embedded-banking documentation states use of ISO 20022 `camt.053` for bank statements | Reconciliation configuration is generated during bank onboarding/statement processing | Embedded-banking provider and onboarding configuration | General availability by bank/country, field mapping and structured-remittance preservation. |

## Primary product documentation

### SAP ERP / ECC

- [SAP ERP — Electronic Bank Statement](https://help.sap.com/docs/SAP_ERP/daf0f4e552e248d0bf0db2bb5f322192/94c6440a9b80427d9292651d32634b0d.html)
- [SAP — Importing Bank Statements](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cb1182b4a184bdd93f8d62e3f1f0741/4db73e226f795e98e10000000a15822b.html)

The second source states that note-to-payee entries are often decisive for assignment and identifies document-number search, interpretation algorithms, enhancements and manual reprocessing. This is direct evidence that data presence and matching success are separate.

### SAP S/4HANA

- [SAP — Automatic Import and Forwarding](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c5e66d2df826499d9b8c76b8355601c3/1e44639767de4d13b6a28004e26c1efd.html)
- [SAP S/4HANA Cloud — Processing Bank Statements](https://help.sap.com/docs/SAP_S4HANA_CLOUD/ddd685ebd8614e7b8d8eaf4d001e7c40/82dc201d347f454091b988bb07c8d329.html)

The on-premise documentation explicitly permits copies of transformations to be adapted for bank requirements. This is operationally useful but creates a mapping boundary that must be included in conformance evidence.

### Microsoft Dynamics 365 Finance

- [Microsoft — EU bank statement and payment reconciliation](https://learn.microsoft.com/en-us/dynamics365/finance/localizations/europe/emea-bank-reconciliation)
- [Microsoft — Advanced bank reconciliation using Electronic Reporting](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/import-bai2-er)
- [Microsoft — Advanced reconciliation import process](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/set-up-advanced-bank-reconciliation-import-process)

Microsoft's documentation notes that banks often diverge from the expected format and that the transformation may require adjustment. A claim of ISO 20022 support therefore needs a versioned mapping artifact.

### Oracle Fusion Cloud Financials

- [Oracle — Configure Embedded Banking Services](https://docs.oracle.com/en/cloud/saas/financials/faiib/configure-embedded-banking-services.pdf)

This establishes a `camt.053`-based integration in the documented embedded-banking flow, but is insufficient to infer universal Oracle-bank compatibility.

## Cross-product findings

### Established

- Mainstream ERP products document electronic bank-statement import and reconciliation.
- ISO 20022 `camt.053` is a supported route in the sampled modern products.
- `camt.054`, payment-status and return flows are supported in at least some products/configurations.
- Transformations, format versions, bank dialects and configuration affect processing.
- Manual reprocessing remains an explicit part of the documented operating model.

### Not established

- Universal use of the same ISO 20022 message version.
- Lossless import of all remittance occurrences.
- Direct preservation of EN 16931 or Peppol invoice identifiers as typed relationships.
- Consistent treatment of ERI, partial payments, deductions, returns and fees.
- Portability of the resulting linkage when changing ERP or bank.
- Comparable availability to microbusiness accounting products.

## Candidate interoperability breakpoints

```text
bank's ISO 20022 payload
  ↓ bank-specific variant
transport/download/API
  ↓ product entitlement or channel transformation
ERP format transformation
  ↓ configured mapping/version
bank statement staging
  ↓ interpretation/matching rule
open-item clearing
  ↓ internal-only document relationship
audit/export layer
```

Each arrow is a separately testable boundary. A successful automatic clearing result does not prove the original structured payload remains available for audit or export.

## Live-test protocol

For each sampled configuration:

1. Generate a controlled payment using the scenarios in `examples/banking.md`.
2. Retain the payer instruction and beneficiary-side raw file/API response.
3. Record ISO message namespace/version and element paths.
4. Hash the raw artifact and store it outside the ERP import process.
5. Export or inspect the configured transformation.
6. Record staging fields, bank-statement line fields and clearing result.
7. Export the final audit evidence using supported product functions.
8. Compare every source value and occurrence through all layers.
9. Classify each field as preserved, flattened, truncated, conditional, unsupported or unknown.

## Preliminary implication for Vericorvia

The sampled ERPs already solve significant portions of bank-statement ingestion and cash application. A future Vericorvia should not prescribe another bank-statement format. If live tests confirm a gap, the smaller intervention is more likely to be a conformance profile and typed cross-domain mapping—plus test fixtures—than a replacement for `camt` messages or ERP clearing engines.
