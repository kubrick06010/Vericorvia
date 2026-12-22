# FIDA and Open Finance

**Status:** legislative-tracking research note

**As of:** 2026-12-23

## Current legal status

FIDA is **not an enacted regulation, and the Commission has announced that it intends to withdraw the proposal**.

The authoritative procedure is 2023/0205(COD). The Commission proposed the Regulation in June 2023; the Council agreed its negotiating mandate on 4 December 2024. The Council's June 2026 state-of-play note records no later step for this file.

On 4 November 2026 the Commission adopted its 2027 work programme, COM(2026) 710. Annex III, item 5, lists COM(2023) 360 among the pending proposals it intends to withdraw within six months. The stated reason is that no trilogues have taken place since June 2025 and that the file is unlikely to secure support in the Council within a reasonable timeframe. This is an announced intention: no formal withdrawal decision had been verified on the date of this note.

Any architecture that depends on COM(2023) 360 would therefore rely on provisions that may never apply.

> **Correction, 2026-12-23:** earlier versions of this note reported a provisional agreement on 18 December 2025 and COREPER confirmation on 5 June 2026. Those entries in Council document ST 9814/26 belong to the retail investment files, not to FIDA.

## Proposed function

The Commission proposal creates a framework for customer-requested access and use of specified financial data beyond payment-account access already addressed under the payment-services framework. Its proposed machinery includes:

- data holders and authorised data users;
- customer access and permission dashboards;
- financial-data-sharing schemes;
- common data and interface standards;
- APIs, contractual rules, compensation, liability and dispute resolution;
- authorisation and supervision of financial information service providers.

The proposal covers individuals and businesses. “Permission” to access data is an operational authorisation under the sectoral framework; it is not automatically consent or another legal basis under GDPR.

## Relevance to Vericorvia

| Vericorvia need | Potential FIDA contribution | Boundary |
|---|---|---|
| Customer-directed access to financial records | If enacted, permission dashboards and standardised APIs could provide a governed access channel | The proposal is listed for withdrawal; no such channel can be assumed. |
| Bank/financial-provider portability | Scheme-based sharing may reduce provider lock-in | FIDA does not inherently define order, invoice or fulfilment semantics. |
| Consumer and SME access | Proposal explicitly addresses both | Access to data does not prove linkage to merchant documents or accounting entries. |
| Identity and authorisation | Regulated roles and permission management | Authentication, legal basis and purpose limitation remain separate controls. |
| Common interfaces | Financial-data-sharing schemes may standardise APIs | Vericorvia should reuse them if applicable, not create a competing financial-data API. |

## What FIDA does not currently prove

- That commercial invoice or order identifiers are present in the shared financial datasets.
- That a transaction can be resolved to item-level purchase evidence.
- That bank-to-ERP transformation preserves structured remittance.
- That customer permission makes all processing lawful under GDPR.
- That historic records remain available across retention periods and provider changes.
- That final rules will apply to every actor or dataset relevant to Vericorvia.

## Data-protection findings

The EDPB's 2024 statement on the financial-data and payments package highlights several constraints directly relevant to Vericorvia:

1. data minimisation must be implemented technically, not left to user-interface language;
2. derived or inferred data can create exclusion and profiling risk;
3. financial-data “permission” must be distinguished from GDPR consent and legal basis;
4. account access should technically restrict retrieval to data necessary for the requested service;
5. a permission dashboard improves control but does not replace controller obligations.

Vericorvia must therefore avoid language such as “the user consented, so the complete transaction history can be linked.”

## Vericorvia compatibility rule

If FIDA or a successor framework is enacted and exposes data needed for traceability, Vericorvia should define mappings and conformance tests against those APIs. It should not:

- establish a parallel permission dashboard;
- copy financial data into a Vericorvia repository;
- create a new category of unregulated financial-data intermediary;
- infer purchase content from payment behavior without a specific purpose and lawful basis;
- make FIDA access mandatory for the simple B2B invoice/payment case.

## Tracking checklist

- [ ] Formal withdrawal decision, or a decision to keep the proposal, expected by about May 2027.
- [ ] Any successor open-finance proposal.

Only if the file proceeds:

- [ ] Final Parliament and Council adoption.
- [ ] Official Journal publication and ELI/CELEX identifier.
- [ ] Final scope, exclusions and role definitions.
- [ ] Final meaning and withdrawal of customer permission.
- [ ] Application and transition dates.
- [ ] Financial-data-sharing scheme deadlines.
- [ ] Technical standards, delegated acts and ESA guidance.
- [ ] Relationship to PSD3/PSR final texts.
- [ ] Data-protection safeguards and supervisory guidance.
- [ ] Availability to SMEs and non-bank ERP/accounting providers.

## Primary sources

- [EUR-Lex — COM(2023) 360 proposal](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=COM%3A2023%3A0360%3AFIN)
- [EUR-Lex — procedure 2023/0205(COD), ongoing](https://eur-lex.europa.eu/legal-content/EN/HIS/?uri=consil%3AST_6958_2025_INIT)
- [Council — December 2024 negotiating mandate](https://www.consilium.europa.eu/en/press/press-releases/2024/12/04/capital-markets-union-council-agrees-to-make-consumers-financial-data-more-accessible/)
- [Council — ST 9814/26, June 2026 state of play, item 4](https://data.consilium.europa.eu/doc/document/ST-9814-2026-INIT/en/pdf)
- [European Commission — 2027 work programme and annexes, COM(2026) 710, Annex III, item 5](https://commission.europa.eu/publications/2027-commission-work-programme-and-annexes_en)
- [EDPB — Statement 2/2024](https://www.edpb.europa.eu/system/files/2024-05/edpb_statement_20230523_financialdatapaymentpackage_en.pdf)
- [EDPS — Opinion 38/2023](https://www.edps.europa.eu/data-protection/our-work/publications/opinions/2023-08-22-edps-opinion-382023-regulation-framework-financial-data-access_en)
