# Vericorvia pilot result and decision rubric

Freeze this rubric before confirmatory cases. A conclusion requires both observed evidence and normative analysis; neither alone is sufficient.

## Boundary scoring

For every expected relationship occurrence, score independently:

- representation at source;
- standards-defined transport;
- actual transport;
- structural/cardinality preservation;
- semantic/namespace preservation;
- availability to the authorised receiving user/system;
- retention/export;
- correct use in reconciliation or lifecycle action.

Use the classifications in the pilot roadmap. `Unknown` never counts as preserved.

## Hypothesis attribution

| Finding pattern | Attribution | Required proof |
|---|---|---|
| Required occurrence works in ordinary supported configurations at proportionate cost | H0 support | Reproduced in at least two independent implementations with endpoint evidence |
| No applicable standard field/structure can express or transport a validated requirement | H1 support | Current normative sources plus review by relevant standards expertise |
| Standard supports it but a product, mapping, channel or endpoint loses/hides it | H2 support | Source capability and actual before/after boundary artifacts |
| Common flow works but a validated actor/lifecycle/exception is out of scope | H3 support | Scope analysis and reproducible affected workflow |

Count evidence by use case and boundary; do not use a winner-takes-all vote.

## Intervention ladder

Choose the lowest intervention that satisfies the validated requirement:

1. stop—no material problem or benefit;
2. documentation/training;
3. configuration guidance;
4. open mapping and test tooling;
5. implementation profile/conformance agreement using existing extension points;
6. change request to an existing standard or scheme;
7. new Vericorvia normative component only for a residual requirement without a viable home.

## Minimum evidence for a normative Vericorvia component

All conditions must hold:

- H1 or residual H3 is reproduced across at least two jurisdictions and independent implementation families;
- the requirement is material, precisely bounded and not vendor-specific;
- existing standards owners cannot address it through reasonable profiling or extension;
- measurable benefit exceeds implementation and transition cost, including for SMEs;
- privacy, security, accessibility, competition and exit risks have acceptable mitigations;
- the proposal has an identified governance home and migration path;
- contrary evidence and a sunset/review condition are published.

Failure of any condition selects a lower intervention or keeps the result unresolved.
