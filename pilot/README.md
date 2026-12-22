# Vericorvia pilot kit

**Status:** non-normative research instruments; no participant is currently enrolled.

This directory turns the [pilot roadmap](../roadmap/Pilot.md) into a reproducible study package. It must be adapted and approved by the participating organisations before any real data is processed.

## Package

- [Participation Brief](Participation_Brief.md) — invitation, expectations and eligibility.
- [Study Protocol](Study_Protocol.md) — design, roles, execution and evidence controls.
- [Data Management Plan](Data_Management_Plan.md) — minimisation, custody, retention and publication rules.
- [DPIA Screening](DPIA_Screening.md) — mandatory privacy screening questions and escalation gate.
- [Result Rubric](Result_Rubric.md) — pre-registered scoring for H0–H3 and intervention choice.
- `templates/` — machine-readable blank registers for systems, cases, boundaries, events, incidents and aggregate results.

## Safe operating rule

Only synthetic fixtures may be placed in this public repository. Real payloads, invoices, account details, personal data and internal configurations remain in participant-controlled evidence stores. A public case identifier is not proof of anonymisation.

## Execution sequence

1. Assign a study owner, independent reviewer and evidence custodian.
2. Freeze the protocol version, systems, message versions and decision thresholds.
3. Complete legal, security, DPIA and accessibility review.
4. Run the existing synthetic fixtures through every proposed implementation.
5. Enrol participants and document withdrawal/contact routes.
6. Execute control and intervention cases using the blank registers.
7. Lock the dataset, reproduce selected cases and score H0–H3.
8. Publish methodology, aggregated results, limitations and negative findings.

Passing a synthetic dry run does not authorise production testing.

## Controlled values used by the analyser

`scripts/analyse_pilot.py` rejects any other value:

- `confirmatory_or_exploratory`: `confirmatory` or `exploratory`; the two sets are never pooled.
- `status`: `planned`, `in_progress`, `complete` or `excluded`. Only `complete` cases are analysed, and `excluded` requires an `exclusion_reason`. False matches in other cases are still reported, as `false_matches_not_analysed`.
- `expected_occurrences`: the number of distinct `occurrence_id` values expected in the case. Record a lost occurrence explicitly, for example as `unsupported` or `unknown`; do not omit it.
- `classification`: `preserved` requires `true` for source presence, actual transport, structure, semantics, endpoint availability and operational use.
- `outcome`: `auto_resolved`, `manually_resolved`, `unresolved`, `error_write_off` or `false_match`.
