# Privacy and Security Threat Model

**Status:** preliminary research control baseline; not a DPIA or legal opinion

**Date:** 2026-07-12

## Protected objective

Enable authorised actors to verify necessary relationships among commercial and financial records without creating a comprehensive central ledger of what every person or business buys, sells and pays.

## Architectural presumption

Vericorvia should be a **linking and conformance framework**, not a transaction-content database.

Default pattern:

```text
authoritative source A          authoritative source B
(invoice/receipt/ERP)           (bank/payment/ERP)
        │                              │
        └── typed opaque references ───┘
                 + provenance
                 + status
                 + selective retrieval
```

Content remains with actors that already have a legitimate operational or legal reason to hold it. Verification should use references, signed assertions, hashes or narrowly scoped retrieval where appropriate. A hash does not make personal data anonymous when it remains linkable or guessable.

## Assets

- Commercial documents and line-item details.
- Payment account, amount, payer/payee and remittance data.
- Party and representative identities.
- Tax and accounting records.
- Relationship graph and transaction timeline.
- Permission, authorisation and delegation records.
- Integrity proofs, signatures, seals and timestamps.
- Credentials, API keys and signing material.
- Audit logs and evidence exports.

The relationship graph can be more sensitive than any individual document because it reveals behavior, counterparties, cash flow and inferred circumstances.

## Actors and trust boundaries

| Actor | Legitimate need | Boundary/risk |
|---|---|---|
| Consumer or business customer | Retrieve, share and correct their evidence | Coercive permission, confusing scope, device/account compromise. |
| Seller/buyer | Process transaction, accounting, legal duties | Excessive reuse, insider access, supplier/customer surveillance. |
| Bank/PSP | Execute/report payments and regulated duties | Commercial-purpose creep, interface truncation, fraud. |
| ERP/accounting provider | Store/process operational records | Tenant isolation, privileged support access, mapping loss. |
| E-invoice/access-point provider | Validate and transport documents | Metadata concentration, routing compromise, retention beyond purpose. |
| Tax/public authority | Statutory reporting/control | Function creep or access outside legal mandate. |
| Auditor/adviser | Scoped assurance/service | Overbroad exports, uncontrolled local copies. |
| EUDI/FIDA service actor | Identity or customer-directed data access | Permission confused with legal basis; credential correlation. |
| Vericorvia conformance service | Validate schemas/mappings | Must not become a hidden transaction collector. |

## Threat catalogue

| ID | Threat | Example harm | Required design response |
|---|---|---|---|
| T01 | Central correlation | One breach reveals a person's or firm's commercial life | No central content repository; distributed authority and scoped resolution. |
| T02 | Identifier tracking | Stable global ID correlates unrelated contexts | Context-bound identifiers, pairwise/purpose-bound references where feasible. |
| T03 | Enumeration | Attacker guesses sequential invoice/payment IDs | High-entropy opaque external references; rate limiting and authorisation. |
| T04 | Link substitution | Payment is falsely linked to an attacker's invoice | Issuer authentication, typed link signatures and counterparty validation. |
| T05 | Replay/duplicate use | Same payment evidence clears multiple obligations | Idempotency, status/version checks and duplicate detection. |
| T06 | Silent mutation | Document or mapping changes after approval | Immutable versions, explicit supersession, integrity proof and timestamps. |
| T07 | Excessive disclosure | Warranty check exposes bank history or entire basket | Purpose-specific claims and selective field disclosure. |
| T08 | Permission laundering | Broad processing justified only as “customer permission” | Record separate GDPR legal basis, purpose, controller and necessity. |
| T09 | Inference/discrimination | Transaction graph used for pricing or exclusion | Purpose restrictions, derived-data controls, fairness assessment and audit. |
| T10 | Endpoint compromise | ERP, merchant or consumer account leaks evidence | Strong authentication, least privilege, tenant isolation and recovery. |
| T11 | API abuse | Bulk scraping through lookup/resolution service | Object-level authorisation, quotas, anomaly detection and minimal responses. |
| T12 | Metadata leakage | Access point reveals counterparties and timing | Minimise logs/headers, encrypt transport and restrict operational access. |
| T13 | Key compromise | Fraudulent signatures or links appear valid | Managed keys, rotation, revocation, timestamping and incident procedures. |
| T14 | Orphaned evidence | Provider failure makes proof unavailable | Portability, escrow only where justified, export and continuity requirements. |
| T15 | Over-retention | Data persists beyond operational/legal need | Per-purpose retention schedules and deletion/review controls. |
| T16 | Premature deletion | Evidence needed for tax, warranty or litigation disappears | Legal-hold and statutory-retention mapping; preserve minimum required evidence. |
| T17 | Cross-border mismatch | Different duties cause unlawful access/retention | Jurisdiction metadata, controller assessment and transfer safeguards. |
| T18 | Conformance oracle | Validator leaks whether a transaction/reference exists | Offline/local validation by default; privacy-preserving error behavior. |
| T19 | Transformation loss | Security-relevant status or reference is flattened | Signed test fixtures, mapping conformance and loss reporting. |
| T20 | Malicious attachments | Invoice evidence carries active content/malware | Media allowlist, size limits, scanning, sandboxing and detached references. |

## GDPR control mapping

| Principle / duty | Vericorvia research requirement |
|---|---|
| Lawfulness, fairness, transparency | Identify controller, processor, purpose and Article 6 basis for each flow; do not treat framework participation as a blanket basis. |
| Purpose limitation | Type each disclosure purpose and prevent unrelated reuse by default. |
| Data minimisation | Exchange references or specific claims instead of complete documents whenever sufficient. |
| Accuracy | Support correction, dispute and explicit supersession without erasing historical accountability. |
| Storage limitation | Define retention by actor, evidence type and legal purpose; avoid Vericorvia-owned copies. |
| Integrity/confidentiality | Authenticate issuers, protect transport/storage, detect tampering and manage keys. |
| Accountability | Log decisions and access proportionately; publish governance and conformance evidence. |
| Data protection by design/default | Make the minimal flow the default profile; optional enrichment requires an explicit purpose. |
| Data-subject rights | Provide discovery, access, correction routes and explanations of retained legal records. |
| DPIA | Require assessment where graph correlation, large-scale financial data or systematic monitoring creates high risk. |

Primary legal source: [GDPR, Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), particularly Articles 5, 6, 25, 30, 32 and 35.

## Security properties for any future profile

1. **Authenticity:** verifier can identify who asserted a link and under what role.
2. **Integrity:** changes to referenced values or relationship type are detectable.
3. **Freshness/status:** verifier can distinguish current, corrected, cancelled and superseded evidence.
4. **Authorisation:** access is checked at object and relationship level.
5. **Confidentiality:** data is visible only to required actors and purposes.
6. **Availability/portability:** authorised actors can retrieve evidence despite provider change or failure.
7. **Non-equivocation:** an issuer cannot present incompatible histories without detection where legally appropriate.
8. **Unlinkability by default:** unrelated transactions should not become correlatable merely by adopting Vericorvia.

## Prohibited defaults

- Publicly resolvable transaction identifiers.
- Sequential cross-domain identifiers.
- A central EU database of commercial documents and payments.
- Indefinite retention “for future use.”
- Uploading raw production evidence to public conformance services.
- Requiring consumers to disclose full bank statements.
- Treating hashes, pseudonyms or encryption as automatic anonymisation.
- Inferring consent from payment, invoice receipt or Vericorvia compatibility.
- Reusing tax-reporting access for unrelated commercial analytics.

## Pilot security and privacy gates

Before a live pilot:

- [ ] define actors, controllers/processors and data flows;
- [ ] document legal basis and necessity per purpose;
- [ ] complete a DPIA screening and full DPIA if indicated;
- [ ] use synthetic data first;
- [ ] minimise and pseudonymise test evidence;
- [ ] define retention, deletion and legal-hold handling;
- [ ] threat-model APIs, files, identifiers, transformations and endpoints;
- [ ] establish incident, revocation and key-rotation procedures;
- [ ] verify access and audit logging without excessive metadata collection;
- [ ] prohibit production evidence in the public Git repository;
- [ ] obtain participant and legal/security approvals.

## Open questions

- Which relationship types require a signature/seal versus ordinary authenticated transport?
- Can existing Peppol, ISO 20022 and EUDI trust mechanisms provide needed authenticity without a new trust anchor?
- Which external references can be context-bound without breaking reconciliation?
- How should legal retention conflicts be represented across counterparties?
- Can selective-disclosure credentials help consumer proof without creating new correlation risk?
- What minimum metadata must survive bank and ERP transformations for security and audit?
