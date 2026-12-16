# <repo>

<One or two sentences: what the package does and who uses it.> Published to PyPI as
`<distribution-name>`. User documentation: <README section or docs link>.

## Layout

| Path | What it is |
| --- | --- |
| `<package>/` | <the library> |
| `<package>/scripts/` | <the CLI entry points> |
| `<package>/skills/SKILL.md` | The agent skill shipped with the package |
| `tests/` | <what the tests cover; which need a GPU> |
| `benchmarks/` | <if any> |

## Setup and checks

```bash
uv sync --frozen --group dev         # <or the repo's install command; match CI>
uv run pytest <CPU test selection>   # what CI runs on every PR
uv run ruff check . && uv run ruff format --check .   # <if the repo uses ruff>
```

<GPU tests: the command, and that on pull requests they run only from `gpu.yml` after a
maintainer starts them. Delete this paragraph if the repo has none.>

## Rules

- Follow the repo's `CONTRIBUTING.md`, or the
  [org guide](https://github.com/datalab-to/.github/blob/main/CONTRIBUTING.md) if it has none.
  Write PR descriptions with the headings in the PR template.
- Title PRs as Conventional Commits, `<type>(<scope>): <description>`; the guide lists the types.
  Add a scope naming the part of the repo you changed, usually a package or top-level folder
  (`fix(cli): ...`); leave it out only when no single part fits. PRs are squash-merged, so the
  title becomes the commit message.
- Keep each PR to one change. Match the patterns and tests near the code you change, and don't
  reformat unrelated files.
- Run the smallest relevant checks first, and say in the PR which checks you didn't run and why.
- Don't bump the version or edit `CHANGELOG.md` unless a maintainer asks: merging a version bump
  publishes to PyPI. When asked, load the `release` skill.
- When you change a CLI flag, Python API or output format, update `<package>/skills/SKILL.md` and
  the README to match.
- Don't commit model weights, API keys, or sample documents you don't have the rights to share.
<!-- Model repos only: keep the two rules below. Delete them in every other repo. -->
- `MODEL_CARD.md` is the source of the Hugging Face card. Edit it there, never on the Hub; a
  maintainer uploads it with the "Model card" workflow. When you change a tested version (a bound
  in `pyproject.toml`, a server image or build), update the Tested versions tables in the README,
  `MODEL_CARD.md` and `docs/self-hosting.md` in the same PR.
- Take prompts, image sizes and sampling settings from the package's code, never from the Hub's
  generated "Use this model" snippets.
- <Repo-specific rules, for example "Commits must be signed" or "Keep the vLLM and transformers
  versions inside the tested ranges in pyproject.toml".>

## Skills

Skills live in `.agents/skills/`; `.claude/skills` is a link to the same folder.

- `<package>`: how to use the package. A link to the `<package>/skills/` folder, the skill the
  package ships.
- `release`: bump the version and write the changelog section.
