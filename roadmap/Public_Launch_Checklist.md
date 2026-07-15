# Public repository launch checklist

The repository content is technically ready for an initial research publication when the owner resolves the identity and hosting choices below. Publication does not open the normative design gate.

## Required owner decisions

- [x] Select `kubrick06010` as the GitHub owner.
- [x] Confirm repository name `Vericorvia` and private initial visibility.
- [ ] Confirm the public maintainer contact route before public visibility.
- [x] Configure local Git identity as `Humberto Amador A. <370368+kubrick06010@users.noreply.github.com>`.
- [ ] Decide whether the provisional Vericorvia name is acceptable for research publication.

## Replace placeholders

- [x] Replace the owner placeholder in `CITATION.cff`.
- [x] Replace the owner placeholder in `.github/ISSUE_TEMPLATE/config.yml`.
- [ ] Add the private security and conduct-reporting contact or enable GitHub private vulnerability reporting.
- [ ] Add the definitive website and repository URLs where applicable.

## Repository controls

- [x] Create private repository `kubrick06010/Vericorvia` without generated starter files.
- [x] Push `main` and confirm it as the default branch.
- [ ] Enable branch protection or rulesets appropriate to the maintainer model.
- [ ] Enable issue templates and Discussions only if maintainers can moderate them.
- [ ] Enable secret scanning and dependency/security features available to the repository.
- [x] Run the fixture, pilot-instrument and synthetic-analysis workflow successfully on GitHub Actions (run `29388850217`).
- [ ] Create a draft `0.1.0-research` release only after links and citation metadata are correct.

## Publication review

- [ ] Confirm that no personal, confidential or commercially sensitive data is present.
- [ ] Check external links and source access dates.
- [ ] Confirm that “research”, “non-normative”, “synthetic” and independence disclaimers remain visible.
- [ ] Confirm that the policy proposal does not overstate the current H0–H3 evidence.
- [ ] Confirm that the website works from the chosen hosting base path.
- [ ] Record the publication decision and exact commit.

## Separate research gates

Public repository launch is not approval to define a new standard. Real pilot evidence, cost measurement and the H0–H3 decision remain pending under [Decision Readiness](../research/Decision_Readiness.md).
