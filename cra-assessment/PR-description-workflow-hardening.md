**Title:** Harden GitHub Actions workflows

### What does this Pull Request accomplish?

Aligns the GitHub Actions workflows with the Public Repository Security Requirements (Dangerous Workflows and Token Permissions).

- **Permissions:** every workflow now defaults to `contents: read`. Write access is granted only to jobs that need it:
  - `create_release`: `contents: write`
  - `validate_linux_rt`: `issues: write`
  - issue sync: `issues: write`
- **Release:** `create_release` stays in `ci.yml` with the same trigger, condition and dependencies. Its write permission is now explicit in `ci.yml`. `pr.yml` allows `contents: write` on its single calling job because a called workflow cannot request more permission than its caller; every other job it runs stays read-only, and `create_release` is skipped for pull requests.
- **`trigger_azdo_ci.yml`:** reads the version from `CMakeLists.txt` through the GitHub API instead of a checkout, and accepts only this repository's non-PR runs.
- **`validate_linux_rt.yml`:** passes ref and tag values through environment variables.
- **`sync_github_issues_to_azdo.yml`:** uses `GITHUB_TOKEN` instead of the stored `GH_REPO_TOKEN`.

### Why should this Pull Request be merged?

It applies least privilege to workflow tokens and keeps pull request build and test jobs read-only.

**Behavior change to review:**

- `AB#` links are added to issues by `github-actions[bot]`, and that edit no longer re-triggers the sync.

**Not changed:** required check names on pull requests, runner selection, build and test steps, and when Azure DevOps builds start for this repository's `main` and `releases/**` runs.

**Existing release branches** keep their own copies of these workflows. Maintainers to decide which supported branches need a cherry-pick.

### What testing has been done?

- Parsed all 14 workflows as YAML and checked that every `needs` target exists.
- Checked that no called workflow requests more permission than its caller. The same check fails if the `pr.yml` grant is removed, as expected.
- Checked the effective permission of every job `pr.yml` reaches: all read-only except `create_release`, which is skipped for pull requests.
- Checked that the API content of `CMakeLists.txt` matches the version pattern (2.21.0).

**Not yet run on GitHub. To verify:**

- [ ] CI passes on this pull request
- [ ] After merge: `Trigger AzDO CIs` queues the main build with the correct version
- [ ] After merge: a test issue creates a work item and shows the `AB#` link
- [ ] Next release branch: `CI` creates the draft release and triggers the Azure DevOps release build
- [ ] Next version tag: `validate_linux_rt` can create its issue

Keep the `GH_REPO_TOKEN` secret until the issue sync check passes.

**Rollback:** revert this pull request. To restore only the previous issue sync token, revert the issue sync commit.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
