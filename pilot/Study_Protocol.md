# Vericorvia pilot study protocol

**Protocol ID:** Vericorvia-PILOT-001
**Version:** 0.1-draft
**Registration status:** not registered; freeze and timestamp before enrolment

## Research question

Under documented real-world configurations, are typed commercial-to-financial relationships preserved, transported and exposed sufficiently for correct reconciliation, exception handling, refund and audit without disproportionate manual work or disclosure?

## Hypotheses

- **H0:** existing standards and ordinary configurations solve the scoped problem at proportionate cost.
- **H1:** a structural standards gap prevents required relationships from being represented or transported.
- **H2:** standards can represent the relationships, but implementation, configuration or endpoint exposure breaks them.
- **H3:** existing standards cover common B2B settlement but leave material lifecycle actors or exception cases outside scope.

More than one hypothesis may apply to different use cases. The study must not force one EU-wide answer from heterogeneous results.

## Study design

Use controlled replay of the same authorised case through a control configuration and, where justified, a standards-compliant alternative configuration. When replay is impossible, use phased before/after or matched cases and downgrade causal confidence. Fix thresholds before observing outcomes.

The unit of analysis is a case-boundary occurrence: a relationship leaving one system/channel and becoming available to the next authorised actor. Record value preservation separately from meaning, cardinality, association and endpoint availability.

## Minimum roles

| Role | Responsibility | Independence constraint |
|---|---|---|
| Study owner | Protocol, approvals and execution | May not silently change thresholds after results |
| Participant lead | Authorises local systems and staff | Controls participant access |
| Evidence custodian | Holds restricted artifacts and provenance | Does not publish raw evidence |
| Observer | Records tasks and boundary outcomes | Trained on common classifications |
| Security/privacy lead | Reviews flow and incidents | Can stop a test |
| Independent reviewer | Reproduces sample and challenges conclusion | Must disclose product interests |

## Case selection

Include the simple baseline and, where applicable: aggregation, partial payment, credit/correction, dispute/deduction, factoring/different payee, refund, fee/FX difference and provider/account change. Record excluded scenarios and why. Selection after seeing a result is prohibited unless labelled exploratory.

## Procedure

1. Assign opaque local and public study identifiers.
2. Complete system inventory and draw the approved data flow.
3. Freeze standards, rulebooks, product versions and configurations.
4. Define the expected typed relationships and balances.
5. Execute a synthetic dry run; resolve safety failures, not substantive limitations.
6. Start the authorised observation and timestamp each boundary.
7. Capture whether each occurrence is preserved, transported only, flattened, truncated, reinterpreted, conditional, unsupported or unknown.
8. Record active time, elapsed time, touches, systems and outcome.
9. Verify balances and matches; a false automatic match is an immediate stop event.
10. Allow the participant to correct factual observations without suppressing adverse results.
11. Lock and hash the local evidence manifest; retain raw evidence locally.
12. Conduct independent reproduction on a preselected sample.

## Deviations

Every deviation records date, initiator, reason, affected cases and whether it was known before the outcome. Material deviations are excluded from confirmatory analysis or reported separately.

## Analysis

Report case and boundary denominators. For rates, provide counts and uncertainty intervals rather than percentages alone. Report median, p90 and p95 only when sample size supports them; otherwise publish individual de-identified values. Keep evidence grades A–D separate or provide sensitivity analysis.

Do not infer absence of a capability from an unconfigured product. Do not infer market availability from a laboratory capability. Do not infer EU-wide prevalence from the recruited sample.

## Registration and change control

Before enrolment, publish or timestamp a protocol digest containing version, commit, hypotheses, scenarios, primary outcomes, thresholds, exclusions and analysis plan. Later changes require a dated amendment and cannot overwrite the registered version.
