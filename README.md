# Vericorvia

**European Commercial–Financial Traceability Initiative**

Vericorvia is an open research and standards-development initiative investigating whether Europe has an interoperability gap between commercial events, fiscal documents, accounting records and financial settlement.

Project website: [https://kubrick06010.github.io/Vericorvia/](https://kubrick06010.github.io/Vericorvia/)

> **Independent initiative:** Vericorvia is the project's adopted distinctive name following a preliminary availability review. This does not claim trademark registration, institutional endorsement or formal standards status. See the [name availability review](research/Naming_Clearance.md).

## Status

**Research phase — no standard has been proposed or endorsed.**

Vericorvia currently treats its central claim as a hypothesis to be tested:

> Existing European standards and infrastructures may not provide a portable, end-to-end way to link a commercial transaction across order, fulfilment, invoice, tax reporting, payment, reconciliation, adjustment and audit.

The project will first determine whether that gap exists, how much of it is already covered, and whether a new framework is justified. A negative or partial result is valid: Vericorvia could become a profile, implementation guide or recommendation rather than a new standard.

## Intended contribution

Vericorvia would not replace ViDA, EN 16931, Peppol, ISO 20022, eIDAS/EUDI, payment schemes, bank systems or ERP platforms. If the evidence supports proceeding, Vericorvia would define the smallest interoperable linking layer needed to preserve commercial context across those systems.

## Workstreams

1. **Evidence and gap analysis** — map current capabilities, boundaries and costs.
2. **Technical framework** — define principles, identifiers, events, data mappings, APIs, security and governance only after the gap is established.
3. **Technical white paper** — provide an evaluable explanation for architects, banks, ERP vendors and standards experts.
4. **Public-policy proposal** — explain citizen, SME, Single Market and environmental implications in non-technical language.
5. **Open participation** — publish decisions, sources, examples and revisions for public review.

## Research questions

- Which lifecycle stages are covered by ViDA, EN 16931, Peppol and ISO 20022, and under what conditions?
- Where is transaction context lost between commercial and financial flows?
- Are existing identifiers sufficient, consistently transported and retained by banks and ERPs?
- What comparable systems exist outside Europe?
- What measurable costs arise from locating, reconstructing and reconciling evidence?
- Would coordination or profiling of existing standards solve the problem more effectively than a new framework?

## Repository map

- `research/` — research protocol, standards landscape, international comparison, evidence register, normative coverage, costs, legislative tracking and threat model.
- `specification/` — future normative artifacts; currently gated by research.
- `whitepaper/` — technical narrative and architecture.
- `proposal/` — policy proposal and petition material.
- `examples/` — citizen, SME, accounting, audit and banking scenarios.
- `decisions/` — architecture and governance decision records.
- `roadmap/` — phase gates, pilot and rollout planning.
- `pilot/` — participant brief, study protocol, privacy/data controls, decision rubric and blank data instruments.
- `dissemination/` — publication sequence, official routing map and pilot/expert outreach templates.
- `website/` — source of the public project site.
- `experiments/` — reproducible tests on real software; bank statement import in [Odoo](experiments/odoo-camt053/README.md) and [Tryton](experiments/tryton-camt053/README.md).
- `scripts/` and `tests/` — validators, pilot analyser, PDF renderers and their regression tests.

## Evidence policy

Claims must identify a source, retrieval date, scope and confidence. Primary legal, standards-body and scheme-owner sources take precedence. Facts, interpretations and hypotheses must remain distinguishable. See [Research Plan](research/Research_Plan.md) and [Evidence Matrix](research/Evidence_Matrix.md).

## Reproducible research checks

Synthetic fixtures exercise simple settlement, aggregate payment, partial payment/credit, consumer refund and a deliberately lossy transformation:

```bash
python3 scripts/validate_fixtures.py
python3 scripts/validate_pilot_templates.py
python3 scripts/analyse_pilot.py examples/pilot_analysis --expect examples/pilot_analysis/expected.json
python3 -m unittest discover -s tests
```

The fixture envelope and terminology are non-normative research tools. Passing them does not imply Vericorvia conformance or market-wide interoperability.

Current completion and evidence gaps are tracked in the [requirement-by-requirement completion audit](roadmap/Completion_Audit.md).

## Contributing

The project welcomes corrections, counter-evidence, use cases and implementation experience. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [GOVERNANCE.md](GOVERNANCE.md) before proposing changes.

## Licensing

Documentation is offered under CC BY 4.0. Code and machine-readable schemas are offered under Apache-2.0. See [LICENSE](LICENSE).

## Independence

Vericorvia is an independent project. It is not affiliated with or endorsed by the European Union, the European Central Bank, the European Payments Council, CEN, ISO or OpenPeppol.
