# datalab-to/.github

Org-wide defaults and shared automation for Datalab's public repositories (marker, surya,
chandra, lift, indra, pdftext and the others under [datalab-to](https://github.com/datalab-to)).
The issue triage tests run the embedded Python with a mocked GitHub API.

## What lives here

| Path | What it is | What a change affects |
| --- | --- | --- |
| `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` | Default community files | Every public repo without its own copy, as soon as the change merges |
| `.github/workflows/` | Shared workflows (`on: workflow_call`): release, changelog check, labels, issue bots, PR titles | Only repos that move their pin to the new commit |
| `workflow-templates/` | Starter workflows for other repos (Actions → New workflow). Calls to shared workflows are pinned to this repo. | New adoptions only |
| `repo-templates/` | Files other repos copy: `AGENTS.md`, `CLAUDE.md`, shared skills, and the model repos' README, `MODEL_CARD.md` and self-hosting doc | Repos that copy them |
| `.github/dependabot.yml` | Dependabot for this repo, and the reference config other repos copy | This repo |
| `profile/` | The org's profile page | github.com/datalab-to |

## Rules

- Everything here is public. No internal links, hostnames, issue trackers, customer names or
  secrets.
- A community-file change reaches every repo at once. Keep the text generic; anything specific to
  one repo goes in that repo.
- Pin every action to a full commit SHA with its version as a comment
  (`actions/checkout@<sha> # v7`), never a `@vN` tag.
- Pin shared workflows, in templates and in callers, to a commit already merged to `main`, never
  to a branch. Changing a shared workflow is two PRs: the change, then the template pins. Load
  the `shared-workflows` skill for the steps.
- Keep shared workflows compatible with every caller: new inputs get defaults, and inputs and
  outputs are not renamed or removed without updating the callers.
- Start each workflow with `permissions: {}` (or read-only) and grant each job only what it needs.
  Check out with `persist-credentials: false`.
- Don't add `pull_request_target`. Another risky trigger needs an inline
  `# zizmor: ignore[...]` comment that gives the reason, as in `workflow-templates/issues.yml`.
- Templates write `$default-branch`, not `main`, and each has a `.properties.json` beside it.
- Change things through pull requests; don't push to `main`. Title them as Conventional Commits
  with a scope naming what you changed (`ci(pr-title): ...`, `docs(templates): ...`); leave it
  out only when no single part fits. `title.yml` checks them with `pr-title.yml`.

## Checks

Run these before opening a PR:

```bash
python3 -B -m unittest discover -s tests
actionlint .github/workflows/*.yml workflow-templates/*.yml
uvx zizmor .github/workflows/*.yml workflow-templates/*.yml
uvx check-jsonschema --builtin-schema vendor.dependabot .github/dependabot.yml
for f in workflow-templates/*.properties.json; do python3 -m json.tool "$f" >/dev/null || echo "$f"; done
```

actionlint reports `concurrency.queue` in `workflow-templates/release.yml` as unknown. GitHub accepts
it, so ignore that one finding. Self-hosted runner labels go in `.github/actionlint.yaml`.
`zizmor` reports an informational finding for token-based PyPI publishing in the release template.
`check-jsonschema` doesn't check per-ecosystem rules (for example, `pip` rejects
`versioning-strategy: widen`); GitHub's Dependabot check on the PR does.

## Skills

Skills live in `.agents/skills/`; `.claude/skills` is a link to the same folder.

- `shared-workflows`: change a shared workflow, test it from a caller, then move the pins.
