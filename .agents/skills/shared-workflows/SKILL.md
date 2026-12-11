---
name: shared-workflows
description: Change a shared workflow in datalab-to/.github (release-plan, release-finish, changelog-check, labels-sync, issue-triage, issue-stale, pr-title) or a workflow template, test it from a calling repo before merge, and move the template pins after merge. Use for any edit under .github/workflows/ or workflow-templates/.
---

# Changing a shared workflow

Other repos call the workflows in `.github/workflows/` at a pinned commit, so merging a change
here affects callers when they move their pins. Templates that call a shared workflow carry the
pin for new adoptions.

## 1. Make the change

- Keep every caller working. A new input gets a default. Don't rename or remove an input, output
  or secret unless you also update every caller (search the org:
  `gh search code --owner datalab-to "<workflow>.yml@" --filename .yml`).
- Keep the header comment true: it is the documentation callers read.
- Some rules are written twice and must stay in step; the comments say where. For example,
  `release-plan.yml` and `changelog-check.yml` share the changelog heading and empty-section
  rules.
- Run the checks in `AGENTS.md`.

## 2. Test it before merge

Lints don't run a workflow. For a change in behavior, run it from a real caller:

1. Push your branch here and copy its head commit SHA.
2. In one calling repo, open a draft PR that changes only the pin to that SHA. Pick a repo where
   a test run is harmless: use a throwaway PR, and use `dry-run` inputs where the workflow has
   them.
3. Trigger the event the workflow handles (a PR for `changelog-check`, `workflow_dispatch` for
   `labels-sync` or the issue bots), and read the log.
4. Close the draft PR and delete its branch.

Never run `release-plan` or `release-finish` this way against a version that has no tag: it
publishes to PyPI.

## 3. After merge: move the pins

1. Get the PR's merge commit: `gh pr view <number> --json mergeCommit -q .mergeCommit.oid`. Don't
   use the tip of `main`: another PR may have merged since.
2. In a second PR, point the matching template in `workflow-templates/` at that SHA. Keep the
   trailing comment (`# main`) where the template has one.
3. Calling repos then move their own pins. Dependabot's monthly `github-actions` update is meant
   to do this; until it has been seen doing so, open the pin PRs by hand in the repos that need
   the change.

## 4. Templates only

A change only to `workflow-templates/` (not a shared workflow) is one PR. Update the
`.properties.json` beside it if the name, description or file patterns change. Existing repos
keep their own copy and don't pick up template changes; say in the PR which repos should copy
the change.
