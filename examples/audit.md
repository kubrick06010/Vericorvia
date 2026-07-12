# Audit Use Case: Reconstructing Procure-to-Pay Evidence

**Status:** research scenario, not an Vericorvia design

## Purpose

Test whether an auditor can reconstruct one procure-to-pay transaction across purchasing, warehouse, invoicing, payment and general-ledger systems while verifying provenance and changes.

## Control objective

Demonstrate that a valid obligation was authorised, goods or services were received, the invoice was correctly processed, payment reached the intended beneficiary, accounting was complete and subsequent adjustments remained traceable.

## Evidence graph required

```text
approved supplier
  └── contract
      └── purchase order + approval
          └── receipt/service entry
              └── invoice + validation/approval
                  └── payment proposal + approval
                      └── payment instruction
                          └── bank settlement/report
                              └── clearing document + GL posting
                                  └── later credit/refund, if any
```

## Assertions

| Assertion | Evidence needed | Typical failure mode |
|---|---|---|
| Occurrence | Supplier, receipt, invoice and payment are genuine | Individually plausible records cannot be linked. |
| Completeness | All obligations, payments and adjustments are represented | Refund or credit remains in a separate system. |
| Accuracy | Quantities, prices, tax, allocation and settlement agree | Aggregation or rounding breaks automated matching. |
| Cut-off | Events are recorded in the correct period | Document, posting and settlement dates are conflated. |
| Authorisation | Required approvals occurred before commitment/payment | Workflow history is overwritten or inaccessible. |
| Rights and obligations | Payee was entitled to receive funds | Supplier and factor/payee identities are not connected. |
| Classification | Expense, asset, tax and cost objects are correct | Portable commercial reference is lost at GL posting. |

## Current-system test

For each node record:

- native identifier and issuing system;
- external references received and emitted;
- actor and authority;
- timestamp semantics;
- hash/signature or other integrity control, if any;
- correction/supersession behavior;
- retention and access policy;
- personal or commercially sensitive data;
- evidence needed to map it to adjacent nodes.

## Failure points

- ERP document flow may be strong internally but stop at the bank boundary.
- Bank reports may prove settlement while omitting commercial allocation detail.
- Attachments can be present without durable integrity or access guarantees.
- Extracted audit files may flatten relationships and omit workflow history.
- Cross-system identifiers may be stored only in free text.
- Manual journal entries may preserve amount and account but not transaction provenance.
- Organisational changes, migrations and archive policies can break historical lookup.

## Pass criteria

- Every edge in the graph is supported by an explicit, typed reference or reproducible mapping.
- The auditor can distinguish source evidence from derived assertions.
- The graph retains prior states and corrections.
- Completeness controls detect missing nodes and orphaned payments.
- Access is least-privilege and audit queries do not expose unnecessary personal data.
- Export is portable enough to be independently checked.
- Sampling and retrieval time can be measured against the existing process.

## Falsification value

If representative ERP, Peppol and bank configurations already export this graph with adequate integrity and portability, the Vericorvia intervention should be limited to profiling, conformance tests or guidance.
