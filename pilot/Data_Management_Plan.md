# Vericorvia pilot data management plan

**Template status:** requires participant-specific legal and security approval.

## Data zones

| Zone | Content | Location | Public |
|---|---|---|---|
| Z0 | Synthetic fixtures and blank instruments | Vericorvia repository | Yes |
| Z1 | De-identified classifications and aggregate metrics | Approved research workspace | After disclosure review |
| Z2 | Pseudonymous event logs and local evidence manifests | Participant/research restricted store | No |
| Z3 | Raw payloads, invoices, bank records, system logs and configurations | Participant-controlled evidence store | Never by default |
| Z4 | Credentials, secrets and special-category/high-risk data | Outside study scope | No; do not collect |

## Identifier separation

The public `study_case_id` must not contain an organisation, person, account, invoice or transaction identifier. Any lookup between study and operational identifiers remains with the authorised participant custodian, separately encrypted and access logged. Hashing a low-entropy operational identifier is not anonymisation.

## Minimisation

Collect controlled fields from the templates. Free text is disabled by default. Monetary exposure should be banded or normalised for public results unless exact values are indispensable and disclosure-safe. Screenshots and payload copies require a documented reason; prefer observer classifications and participant-held evidence references.

## Legal roles and purpose

Before collection, identify controllers, joint controllers and processors; document purpose, lawful basis, participant/employee information duties, international transfers, rights handling and any applicable employment or communications rules. Research convenience is not a lawful basis.

## Access and security

Apply least privilege, MFA, encryption in transit and at rest, managed devices where required, access logging, tested recovery and a named incident route. Vendors receive no competitor evidence. Repository automation must never ingest Z2–Z4.

## Retention

Set participant-specific periods before collection. Suggested starting points for review—not defaults—are: contact/enrolment records until close plus 90 days; Z2 until verification/appeal closes; Z3 for the shortest period needed for local verification; published Z1 aggregates indefinitely with version history. Legal, audit and research obligations may require different periods and must be recorded.

## Withdrawal and deletion

State what can be withdrawn before dataset lock, what must be retained for integrity or legal obligations, and whether already published anonymous aggregates can be reversed. Withdrawal must not require public explanation.

## Publication disclosure review

Before release, test small-cell risk, linkage across tables, rare product/jurisdiction combinations, quotations and metadata. Suppress or combine cells where participants may be inferred. Publish the aggregation rules and suppression decisions.

## Destruction record

At closure, custodians record dataset, zone, method, date, authoriser and exceptions. A declaration is preferable to uploading proof that could expose system details.
