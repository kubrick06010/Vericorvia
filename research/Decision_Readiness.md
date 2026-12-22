# H0–H3 Decision Readiness

**Status:** not ready for framework design

**Date:** 2026-07-12; FIDA status revised 2026-12-23

| Decision requirement | Evidence available | Status | Missing proof |
|---|---|---|---|
| Current standards/law mapped | ViDA, EN 16931, Peppol, ISO 20022/SEPA, EUDI and FIDA legislative status | Partial | FIDA withdrawal outcome, EN 16931:2026 normative detail, national CIUS coverage. |
| Reference/cardinality matrix | Initial mapping plus executable synthetic allocation/cardinality fixtures | Partial | Full field-level 2026 mapping and validation through real transformations. |
| Scheme transport traced | Ordinary SCT and ERI rulebook trace | Strong normative evidence | Actual bank-channel and endpoint behavior. |
| ERP behavior sampled | Official SAP, Dynamics and Oracle documentation | Desk evidence only | Raw payload → transformation → staging → clearing → export tests. |
| Three representative workflows | Five protocols and five synthetic fixtures with automated invariant checks | Synthetic validation only | Reproducible real-system evidence bundles. |
| International alternatives | Singapore, AU/NZ, Brazil and US baseline | Initial landscape | Deeper payment/ERP linkage and adoption evidence. |
| Costs quantified | Measurement protocol and external benchmarks | Not Vericorvia-specific | Direct observations and controlled comparisons. |
| Privacy/security model | Preliminary threat model, prohibited defaults and pilot gates | Partial | Flow-specific controller/legal-basis analysis, retention law and DPIA with real pilot design. |
| Naming collision checked | Preliminary exact-name and acronym review documented | Weak | Interactive EUIPO/TMview and WIPO searches, relevant classes, company/project/domain checks and professional review. |
| Pilot protocol operationalised | Participation brief, protocol, data plan, DPIA screen, scoring rubric and validated blank instruments | Instrument-ready | Approved participants, frozen registration, real-system execution and independent reproduction. |

## Current hypothesis weighting

- **H0 — no material gap:** remains plausible for simple one-invoice/one-payment cases because Peppol/EN 16931 and SCT already define strong references and transport.
- **H1 — material gap:** not established.
- **H2 — implementation gap:** currently the leading hypothesis; transformations, optional ERI participation and endpoint exposure are documented boundaries.
- **H3 — coverage gap:** also plausible for consumers, complex allocation, dispute and cross-provider portability.

This weighting is an inference from current evidence, not a formal result.

## Gate decision

Do not begin a normative Vericorvia data model yet. It is reasonable to prepare non-normative terminology and test fixtures, but any new identifier, event or API would currently risk encoding an unproven solution.
