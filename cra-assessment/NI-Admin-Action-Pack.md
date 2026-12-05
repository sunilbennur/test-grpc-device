# ni/grpc-device: NI admin action pack

These items cannot be done by pull request. They need an NI repository or organization admin.
Record a before and after screenshot or export for each one.

| # | Setting | Where | Value | Closes |
|:--|:--|:--|:--|:--|
| A1 | Fork PR approval | Settings > Actions > General | Require approval for all external contributors | G1 (urgent) |
| A2 | Runner group | Organization > Actions > Runner groups | Limit to needed repositories; confirm machines are disposable and isolated from internal networks | G1 (urgent) |
| A3 | Default workflow token | Settings > Actions > General | Read repository contents. Apply only after the workflow PR merges | Token Permissions |
| A4 | Dependabot alerts and dependency graph | Settings > Advanced Security | On; export open alerts | Vulnerabilities |
| A5 | Secret scanning and push protection | Settings > Advanced Security | On; export alerts | Secret Scanning |
| A6 | CodeQL alerts | Security > Code scanning | Keep default setup unless NI wants the repository build; export alerts | SAST |
| A7 | Ruleset | Settings > Rules > Rulesets > Import | Import `ruleset-main-and-releases.json`. It imports disabled; activate after CI is stable | Branch Protection, Code Reviews, CI Tests |
| A8 | Branch `releases_2.6_patch` | Branches | NI to decide: protect or delete | Branch Protection |
| A9 | Secrets `AZDO_WORK_ITEM_TOKEN`, `GH_REPO_TOKEN`, `AZDO_PIPELINE_TRIGGERS` | Settings > Secrets | NI to review scope and expiry | Dangerous Workflows |

## Ruleset tests (after activation)

1. Direct push to `main` by a maintainer, and by an admin: rejected.
2. Force push to and deletion of a test `releases/*` branch: rejected.
3. PR with no approval: cannot merge, including for an admin.
4. PR with a failed required check: cannot merge.
5. Creating a new `releases/x.y` branch still works, and the next release PR can merge.

Rollback: set the ruleset to Disabled. Keep the classic branch protection rules until all five tests pass.

## Decisions that change NI behaviour (not implemented)

| # | Decision | Why it was held |
|:--|:--|:--|
| D1 | Stop running self-hosted system tests on fork PRs | 86 of the last 100 PR runs came from forks, mostly NI staff. Skipping removes pre-merge hardware tests; A1 and A2 are the real control |
| D2 | Trigger Azure DevOps only when CI succeeds | 16 of the last 44 `main` CI runs failed, so this would hold back many builds |
| D3 | Make Windows system tests a required check | Depends on D1 and on runner stability |
| D4 | Require system tests before drafting a release | Changes release behaviour |
| D5 | Issue sync: drop `ado_bypassrules`, replace the PAT | Needs the Azure DevOps process owner |
