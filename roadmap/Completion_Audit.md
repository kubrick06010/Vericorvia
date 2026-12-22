# Vericorvia completion audit

**Audit date:** 2026-07-15

**Basis:** current `main` worktree, local runtime checks and hosting state

**Overall result:** initiative foundation and public deployment complete; empirical validation and final technical edition incomplete

## Evaluation states

- **Proved:** current authoritative artifact or runtime result satisfies the requirement.
- **Partial:** material work exists but scope, maturity or verification is incomplete.
- **Gated:** intentionally not started because an evidence or authority gate is unmet.
- **External:** completion requires a participant, owner decision or external action.

## Requirement audit

| Requirement | Evidence inspected | State | What remains |
|---|---|---|---|
| Open and versioned initiative | Public Git history; `LICENSE`, `GOVERNANCE.md`, `CONTRIBUTING.md`, conduct/security policies and issue templates | Proved publicly | First immutable research release remains pending |
| Evidence-first method | Research plan, evidence matrix, evidence grades, H0–H3 gate and contrary-evidence rules | Proved as methodology | Apply it to real-system observations |
| Identify interoperability boundaries | Standards landscape, coverage matrix, SEPA trace and ERP/bank documentation sample | Partial | Full 2026 field/version mapping, national CIUS sample and real endpoint evidence |
| Demonstrate a material gap | Synthetic difficult cases and invariant validator | Not proved | Synthetic loss demonstrates a test method, not market prevalence or causation |
| Avoid unnecessary duplication | Reuse-first ADR, ordered intervention ladder and stop/no-action criteria | Proved as a constraint | Re-test after pilots before any normative component |
| ViDA compatibility | Legislative/status mapping and compatibility chapter | Partial | Final/current implementing detail and national transition evidence |
| EN 16931 compatibility | Standards mapping and invoice-reference analysis | Partial | Licensed/current normative detail and CIUS/extension tests |
| Peppol compatibility | Transport/profile landscape and compatibility chapter | Partial | Access-point transformations and production-profile tests |
| ISO 20022/SEPA compatibility | Rulebook trace, ERI boundary and synthetic cardinality cases | Strong normative; empirical partial | Originator-bank-beneficiary-channel evidence across products |
| Open Finance/FIDA compatibility | Legislative tracker and minimal-access principles; Commission intention to withdraw the proposal recorded 2026-12-23 | Partial | Formal withdrawal decision or other outcome; no FIDA interface can currently be assumed |
| eIDAS/EUDI compatibility | Identity/trust role separated from transaction content | Conceptual | Real wallet/attribute use case only if justified by pilot requirements |
| Bank compatibility | Official documentation sample and banking case | Desk evidence | Raw-to-endpoint and bank-to-ERP observations |
| ERP compatibility | SAP/Dynamics/Oracle documentation sample and mapping boundaries | Desk evidence | Versioned transformations, clearing and export tests |
| Citizen, SME, accounting, audit and banking examples | Five narrative cases and five synthetic fixtures | Proved as non-normative examples | Validate with representative users/systems |
| Cost of document search and reconciliation | Direct-observation protocol, schema and external benchmarks | Instrument-ready | Vericorvia-specific observed data and controlled comparison |
| Privacy and GDPR | Threat model, data management plan and DPIA screen | Partial | Participant-specific roles, lawful basis, retention and DPIA |
| Security | Prohibited defaults, incident stops and repository policy | Partial | Flow-specific assessment and implementation testing |
| Governance | Research governance, maturity labels and future normative gate | Proved for research | A normative governance home only if the design gate opens |
| Technical white paper | 20-chapter source plus 11 versioned evidence/pilot annexes; reproducible 56-page A4 research PDF with all pages populated and visually sampled | Proved as non-normative research edition | Add empirical results after pilots and obtain technical peer review before any final/normative edition |
| Policy proposal | `proposal/Proposal_to_European_Commission.md`: 3,109 words; reproducible, visually reviewed 15-page A4 PDF | Proved as institutional draft | External policy/legal review and stable public release URL |
| Executive summary | Markdown source plus visually reviewed two-page PDF | Proved | Replace local paths with stable public release URLs |
| Parliament petition | Eligibility-gated draft and official-channel rules | Proved as template | Eligible petitioner, direct effect, personal submission and final-language review |
| MVP roadmap, pilot and EU rollout | Gated roadmap documents with stop, rollback and sunset criteria | Proved as plans | Execute rather than infer completion from plans |
| Pilot package | Protocol, participation brief, data/DPIA controls, rubric, CSV instruments and automated validation | Instrument-ready | Participants, approvals, pre-registration and execution |
| Reproducible pilot analysis | Synthetic input, expected JSON and standard-library analyser | Proved on synthetic fixture | Disclosure-safe real aggregate dataset |
| Public website | Responsive static implementation deployed at `https://kubrick06010.github.io/Vericorvia/`; page and static assets returned HTTP 200; Pages run `29391770515` succeeded | Proved publicly | Live rendered browser QA remains pending; first immutable release is separate |
| GitHub presence | Public `kubrick06010/Vericorvia`; `main` synchronised; GitHub Actions successful; private vulnerability reporting, secret scanning, push protection and Dependabot security updates enabled | Proved for public repository | First immutable release remains pending |
| Distinctive name | Vericorvia preliminary multi-surface availability review | Proved for provisional research use | Professional similarity/class search before registration/significant promotion |

## Automated verification commands

```bash
python3 scripts/validate_fixtures.py
python3 scripts/validate_pilot_templates.py
python3 scripts/analyse_pilot.py examples/pilot_analysis --expect examples/pilot_analysis/expected.json
python3 -m unittest discover -s tests
```

These commands prove only the stated fixture and instrument invariants. They do not prove EU-wide interoperability, product conformance, legal compliance or a material market gap.

## Blocking decisions and dependencies

### Owner decisions

1. Public maintainer contact route beyond GitHub issues/security reports, if desired.
2. Whether GitHub Pages remains the long-term host or a custom domain is adopted.
3. Whether and when to create the first immutable research release.

### External evidence

1. Recruit representative participants and evidence custodians.
2. Obtain participant-specific legal, DPIA, security and publication approvals.
3. Pre-register the protocol and thresholds.
4. Execute and independently reproduce real-system boundary cases.
5. Measure costs and score H0–H3.

## Completion rule

Vericorvia is not complete merely because all documents exist. The initiative reaches the requested end state only when it has a verified public repository and website, the empirical decision gate has produced a defensible H0–H3 result, and either:

- existing standards/configurations are shown sufficient and the project publishes a stop/guidance conclusion; or
- a residual gap is proved and the smallest compatible normative component is defined, reviewed and governed.
