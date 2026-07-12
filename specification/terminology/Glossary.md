# Research Glossary

**Status:** non-normative terminology for research and test fixtures

Terms intentionally describe existing concepts without asserting that Vericorvia should standardise them.

## Commercial obligation

An amount or performance owed by one party to another arising from a commercial event or agreement. An invoice may evidence or request settlement of an obligation but is not synonymous with the obligation in every legal or business context.

## Commercial document

A document used in a commercial process, such as an order, despatch advice, receipt advice, invoice, credit note or receipt. Its legal effect varies by type and jurisdiction.

## Financial transaction

A payment, refund, return, reversal, fee or other movement/status in a financial system. A financial transaction reference identifies that transaction; it does not inherently identify an invoice or item.

## External reference

An identifier issued in one system and carried into another. “External” is relative to the receiving system. Its meaning, issuer and namespace must remain known.

## Typed relationship

An explicit assertion that one identified object relates to another in a stated way—for example, `settles`, `partially_settles`, `credits`, `refunds` or `supersedes`. A shared text value without defined semantics is not a typed relationship.

## Allocation

The portion of a payment, credit or other value assigned to an obligation or document. An allocation is different from the total amount of the financial transaction.

## Cardinality

The permitted number of source and target objects in a relationship. Important cases include one invoice to many payments and many invoices to one payment.

## Remittance information

Information supplied with or separately from a payment to help the beneficiary identify its commercial purpose and apply it. Remittance can be unstructured or structured and may contain one or more referenced documents.

## Payment transaction reference

An identifier for a payment transaction, such as the originator's reference or a PSP reference. It must not be described as an invoice identifier unless an explicit mapping exists.

## Settlement evidence

Evidence from a payment or banking layer that funds were settled, returned or otherwise processed. Buyer-declared “payment initiated” or “paid” status is useful process information but is not independent settlement evidence.

## Commercial evidence

Information supporting the existence, content, parties or status of a commercial event. Payment evidence alone normally does not prove item-level purchase content.

## Evidence graph

A set of records and typed relationships sufficient to reconstruct a scoped transaction history. This research term does not imply a graph database or central repository.

## Authoritative source

The system or actor recognised for a particular assertion. Authority is claim-specific: a bank may be authoritative for settlement while a seller is authoritative for an invoice it issued.

## Provenance

Information describing who or what produced an assertion, when, under which role and from which source or transformation.

## Supersession

An explicit relationship stating that a later record replaces an earlier record for a defined purpose without deleting the historical record.

## Correction

A change or new record that rectifies an earlier value or assertion. Corrections should be distinguishable from cancellation and supersession.

## Reversal

A financial event that negates or unwinds an earlier financial transaction under the applicable scheme or ledger process. It is distinct from a new commercial refund unless explicitly related.

## Refund

A payment from merchant/seller to customer/buyer intended to return value associated with a prior commercial transaction. Its link to a purchase or item must be explicit to support item-level traceability.

## Credit note

A commercial/fiscal document reducing or adjusting an amount previously invoiced. It is not itself proof that funds were refunded.

## Open amount

The portion of an obligation remaining after valid allocations and credits in the scoped scenario. The research fixtures calculate this value; legal/accounting treatment can be more complex.

## Transformation boundary

A point where data changes representation, version, product or organisation—for example, bank XML to ERP staging. Each boundary can preserve, flatten, truncate, reinterpret or drop information.

## Lossless propagation

Preservation of every value, occurrence, type and association required by a use case across a boundary. Displaying concatenated text may preserve characters while losing structure and therefore is not necessarily lossless.

## Conformance fixture

A synthetic input and expected result used to test mappings or implementations. The current Vericorvia research fixtures validate hypotheses and are not normative protocol examples.

## Permission

An operational instruction or authorisation allowing a data holder to make data available under a sectoral framework. In FIDA-related discussion it must not be equated automatically with consent or another legal basis under GDPR.

## Selective disclosure

Revealing only the claims or fields needed for a purpose rather than the full source document or history.
