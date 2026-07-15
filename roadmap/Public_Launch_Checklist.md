# Public repository launch checklist

The repository content is technically ready for an initial research publication when the owner resolves the identity and hosting choices below. Publication does not open the normative design gate.

## Required owner decisions

- [x] Select `kubrick06010` as the GitHub owner.
- [x] Confirm repository name `Vericorvia`; publish publicly on 2026-07-15 after private staging.
- [ ] Confirm the public maintainer contact route before public visibility.
- [x] Configure local Git identity as `Humberto Amador A. <370368+kubrick06010@users.noreply.github.com>`.
- [ ] Decide whether the provisional Vericorvia name is acceptable for research publication.

## Replace placeholders

- [x] Replace the owner placeholder in `CITATION.cff`.
- [x] Replace the owner placeholder in `.github/ISSUE_TEMPLATE/config.yml`.
- [x] Enable GitHub private vulnerability reporting before public launch.
- [x] Add the public repository and GitHub Pages URLs where applicable.

## Repository controls

- [x] Create private repository `kubrick06010/Vericorvia` without generated starter files.
- [x] Push `main` and confirm it as the default branch.
- [ ] Enable branch protection or rulesets appropriate to the maintainer model.
- [ ] Enable issue templates and Discussions only if maintainers can moderate them.
- [x] Enable secret scanning, push protection and Dependabot security updates.
- [x] Run the fixture, pilot-instrument and synthetic-analysis workflow successfully on GitHub Actions (run `29388850217`).
- [ ] Create a draft `0.1.0-research` release only after links and citation metadata are correct.

## Publication review

- [ ] Confirm that no personal, confidential or commercially sensitive data is present.
- [ ] Check external links and source access dates.
- [ ] Confirm that “research”, “non-normative”, “synthetic” and independence disclaimers remain visible.
- [ ] Confirm that the policy proposal does not overstate the current H0–H3 evidence.
- [x] Confirm that the website works from `https://kubrick06010.github.io/Vericorvia/`; the page and its CSS, JavaScript and favicon returned HTTP 200 on 2026-07-15.
- [x] Record the public website deployment at commit `91be697` and GitHub Actions run `29391770515`.

## Separate research gates

Public repository launch is not approval to define a new standard. Real pilot evidence, cost measurement and the H0–H3 decision remain pending under [Decision Readiness](../research/Decision_Readiness.md).
