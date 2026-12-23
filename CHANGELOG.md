# Changelog

All notable changes to Vericorvia will be recorded here.

## Unreleased

- Added a reproducible Docker experiment on how Odoo 18 with the OCA modules imports invoice allocations from synthetic camt.053 statements. Structured invoice references and amounts per invoice are lost at import.
- Repeated the experiment on Tryton 8.2 with the same statements. It also loses structured invoice references and amounts per invoice, which supports H2.
- Ran the bgERP importer on the same statements and compared six open-source ERPs. bgERP keeps structured invoice numbers; no product checked keeps the amount per invoice.
- Tested a partial payment in SAP ECC with and without the amount per invoice. With it, the split is exact; without it, SAP refuses to post.
- Corrected the FIDA status: a provisional agreement and COREPER confirmation had been attributed to FIDA, but the cited Council document records them for the retail investment files. Recorded the Commission's November 2026 intention to withdraw the FIDA proposal.
- Recorded SCT Rulebook v1.2, effective 2026-09-30, which changes only the address element.
- Pilot analyser 0.2: analyses only complete cases, separates confirmatory from exploratory cases, and rejects uncontrolled outcomes, missing occurrences and contradictory `preserved` classifications.
- Fixture validator: rejects non-finite amounts, over-allocation, self-references and implausible record pairings, and no longer crashes on malformed input.
- Added `transported_only_count` to the aggregate results template and regression tests for the scripts, run in CI.
- Fixed text damaged by the project rename, pre-launch wording, a dead source link and unprintable diagram characters in the white paper PDF.
- Selected `kubrick06010` as repository owner, private initial visibility and a GitHub no-reply identity for publication.
- Published the private repository, confirmed `main` as default and verified the initial GitHub Actions workflow successfully.
- Changed the repository to public visibility after a tracked-content review; enabled private vulnerability reporting, secret scanning, push protection and Dependabot security updates.
- Deployed the public project website through GitHub Pages and verified the page and static assets from the public base path.
- Adopted the coined name Vericorvia after preliminary web, TMview, namespace, package and domain checks; removed the former acronym from current files, artifacts and the local project path.
- Added a reproducible synthetic pilot-analysis fixture that keeps scenarios and evidence grades separate.
- Added an official-channel routing map, controlled publication sequence, pilot outreach templates and an admissibility-gated Parliament petition draft.
- Added a requirement-by-requirement completion audit separating proved artifacts from empirical, public-deployment and owner-decision gaps.
- Added a reproducibly generated and visually reviewed 15-page PDF edition of the complete institutional policy proposal.
- Added a reproducibly generated 56-page technical research edition compiling the white paper with versioned evidence and pilot annexes.
- Established the research-first project structure.
- Added the central hypothesis, evidence policy and initial governance.
- Added the research protocol, evidence matrix and preliminary gap analysis.
- Added a versioned standards landscape and lifecycle/reference coverage matrix.
- Added difficult-case conformance scenarios and primary ViDA, Peppol and EPC sources.
- Traced SEPA remittance from payer instruction through beneficiary availability.
- Identified ERI participation, bilateral-arrangement and customer-interface boundaries.
- Added an SME multi-invoice reconciliation conformance scenario.
- Added consumer refund, accounting exception, audit reconstruction and banking-interface test protocols.
- Added a use-case register with explicit maturity and validation rules.
- Added an official-documentation sample of SAP ERP/S/4HANA, Dynamics 365 Finance and Oracle Fusion bank interfaces.
- Defined ERP transformation and clearing as separate conformance boundaries.
- Added a common-rubric comparison of Singapore, Australia/New Zealand, Brazil and the United States.
- Recorded international evidence against creating a new invoice network, tax-clearance platform or payment rail.
- Added a direct-observation cost protocol separating format, relationship, exception and integration costs.
- Added an explicit H0–H3 readiness gate; H2 currently leads but framework design remains unapproved.
- Recorded FIDA's provisional legislative status and guarded against treating the 2023 proposal as final law.
- Added a preliminary privacy/security threat model that prohibits central transaction storage and public resolvability by default.
- Added non-normative research terminology and five synthetic relationship fixtures.
- Added a standard-library validator for cardinality, allocation, balance and expected-loss checks.
- Added White Paper v0.1.0-research, integrating the evidence base into a gated technical narrative.
- Added a selected primary-source BibTeX bibliography.
- Added policy proposal v0.1.0-policy-research and a concise institutional executive summary.
- Framed the immediate policy request as a time-limited research/pilot programme with an explicit no-action outcome.
- Added a polished, reproducibly generated PDF edition of the institutional executive summary.
- Added gated pilot and conditional EU rollout roadmaps with stop, rollback and sunset criteria.
- Added a responsive static project website with evidence, hypothesis, roadmap and contribution views.
- Added the generated visual concept and an explicit website design system.
