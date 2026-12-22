# Standards and Regulatory Landscape

**Status:** versioned baseline  
**As of:** 2026-07-12; SEPA SCT and FIDA rows rechecked 2026-12-23

| Component | Authority / owner | Baseline used | Primary concern | Relationship to Vericorvia research |
|---|---|---|---|---|
| ViDA | European Union | Directive (EU) 2025/516 and implementation programme | VAT e-invoicing and digital reporting | Establishes legal/fiscal scope and deadlines, not presumed commercial lifecycle coverage. |
| EN 16931 | CEN / EU implementation ecosystem | EN 16931-1:2026; migration from 2017 edition pending | Semantic core of e-invoices | Source of invoice business terms and allowed extension/profile mechanisms. |
| Peppol BIS Billing | OpenPeppol | November 2025 release; May 2026 material monitored | EN 16931 CIUS and document exchange | Tests invoice references, validation and actual process constraints. |
| Peppol procurement BIS | OpenPeppol | Upgrade-3 profiles currently published | Ordering, fulfilment and responses | Tests commercial process continuity before and after invoice exchange. |
| Peppol Invoice Response | OpenPeppol | BIS Invoice Response 3.2 page / current published transaction rules | Buyer-to-seller invoice status | Provides informative statuses, with explicit process boundaries. |
| ISO 20022 | ISO 20022 Registration Authority | Current message definitions plus scheme usage | Payment and cash-management message semantics | Tests remittance, end-to-end identifiers, returns and bank reporting. |
| SEPA SCT | European Payments Council | 2025 SCT Rulebook v1.2, effective 2026-09-30; analysis performed on v1.1, which v1.2 changes only in the address element | Euro credit-transfer scheme | Determines which ISO data crosses the scheme and under what obligations. |
| Verification of Payee | EPC / EU Instant Payments Regulation context | EPC VOP rulebook in force from 2025-10-05 | Payee-name/account verification | Security control; does not establish invoice or commercial entitlement. |
| eIDAS/EUDI | European Union | Regulation (EU) 2024/1183 and implementing acts | Identity, attributes and trust services | Candidate trust layer, not a commercial event model. |
| FIDA / Open Finance | European Union legislative process | Commission proposal only; listed on 2026-11-04 for intended withdrawal within six months (COM(2026) 710, Annex III, item 5) | Access to financial data | Not an available data-access channel; track formal withdrawal or a successor. |

## Version-control rule

Each conclusion must name the version examined. “Supports ISO 20022,” “Peppol compliant” or “EN 16931 compliant” is insufficient because message versions, CIUS restrictions, national rules and scheme implementation guidelines can change the outcome.

## ViDA boundary

Council Directive (EU) 2025/516 makes electronic invoicing and transaction-level digital reporting central to the VAT reform. Cross-border B2B digital reporting requirements apply from 1 July 2030, while alignment of qualifying pre-existing domestic real-time reporting systems is staged to 1 January 2035. Its purpose includes VAT control, cross-matching and reduced compliance fragmentation. Those aims do not, without further evidence, imply a shared order-to-settlement evidence model for businesses or citizens.

Primary sources:

- [Council Directive (EU) 2025/516](https://eur-lex.europa.eu/eli/dir/2025/516/oj/eng)
- [European Commission ViDA implementation page](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en)
- [European Commission 2026 Work Programme](https://taxation-customs.ec.europa.eu/news/vat-digital-age-2026-work-programme-available-2026-05-22_en)

## EN 16931 transition warning

The Commission's implementation resource states that a 2026 edition of EN 16931-1 was published in May 2026 and that the 2017 edition was withdrawn, with migration planning under development. Current Peppol public documentation may still identify its CIUS against EN 16931:2017. The research must therefore distinguish:

1. the new normative EN baseline;
2. current deployed Peppol validation artifacts;
3. future Peppol migration behavior;
4. national CIUS and extensions.

This is a compatibility risk and research item, not evidence of a gap by itself.
