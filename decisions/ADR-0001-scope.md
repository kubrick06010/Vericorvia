# ADR-0001: Research before specification

- **Status:** accepted
- **Date:** 2026-07-12

## Context

Vericorvia could overlap with active European legal, invoicing, payment, identity and data-sharing frameworks. Beginning with a data model or identifier would risk duplicating existing mechanisms and biasing the research.

## Decision

Vericorvia will treat the interoperability gap as a falsifiable hypothesis. Normative design is gated by the phase-one exit criteria in `research/Research_Plan.md`.

## Consequences

- The `specification/` tree remains non-normative until the gate is passed.
- Contrary evidence is a first-class contribution.
- The final intervention may be no new standard, an implementation profile, mappings, tooling, an extension, or a framework.
- Advocacy documents must not present the gap as established before the research supports it.
