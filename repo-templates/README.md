# Templates for Datalab's public repos

Start with the agent files in each public repo. GitHub applies the org's community files by default,
but each repo owns its copy of these templates.

| Template | Destination | When to use it |
| --- | --- | --- |
| [Agent instructions](agents/AGENTS.md) | `AGENTS.md` | Every repo. Keep project facts, commands and rules here. |
| [Claude Code import](agents/CLAUDE.md) | `CLAUDE.md` | Every repo. One line, `@AGENTS.md`, so Claude Code reads the same instructions as other agents. |
| [Release skill](agents/skills/release/SKILL.md) | `.agents/skills/release/SKILL.md` | Repos using the shared PyPI release workflow. |
| [Model README](model-repo/README.md) | `README.md` | Model repos. Take readers from installation to a first result. |
| [Model card](model-repo/MODEL_CARD.md) | `MODEL_CARD.md` | Model repos. Describes the weights and serves as the source of the Hugging Face card. |
| [Self-hosting guide](model-repo/docs/self-hosting.md) | `docs/self-hosting.md` | Model repos that support serving outside the package. |
| [Model card workflow](../workflow-templates/model-card.yml) | `.github/workflows/model-card.yml` | Model repos that publish the card from GitHub to Hugging Face. |
| [Release notes groups](github/release.yml) | `.github/release.yml` | Repos that publish GitHub releases. Groups the pull request list by the type label from the PR title check. |

## Adopt the agent files

1. Create or update `AGENTS.md` using the template. Keep existing project-specific instructions.
   Fill in the layout and commands from the repo's README, manifests and CI. Remove guidance that
   doesn't apply, such as package, model or GPU instructions in a docs-only repo.
2. Create `CLAUDE.md` with `@AGENTS.md` on its own line. If it already exists, move shared
   instructions to `AGENTS.md` and keep any Claude-specific instructions below the import.
3. Add the applicable skills. Run the documented checks and confirm that each listed skill's
   `SKILL.md` is reachable through the layout below. Remove template comments and fill in all
   placeholders before opening the adoption PR.

## Lay out the skills

Keep project skills under `.agents/skills/`. It is the real folder because most agents read it;
Claude Code reads `.claude/skills/`, which links to it. Copy the release skill there if the repo
uses it. If a package ships its own skill, link to the directory containing its `SKILL.md` so the
installed and repo versions come from the same source. For example, from the root of a repo that
ships `surya/skills/SKILL.md`:

```bash
mkdir -p .agents/skills
ln -s ../../surya/skills .agents/skills/surya
```

Use the actual package path and preserve any existing skill at the destination. Move existing
skills from a real `.claude/skills/` directory into `.agents/skills/` before replacing the
directory with a link. Resolve name collisions and check relative links and companion files after
the move. Once `.claude/skills` is absent, run:

```bash
mkdir -p .claude
ln -s ../.agents/skills .claude/skills
```

A Git checkout with symlinks disabled writes the link targets as text files. A skill reached
through one of those links requires a symlink-enabled checkout. Real directories under
`.agents/skills/` are still available to tools that read that path.

## Adopt the model-card workflow

Add it from GitHub Actions or copy the template into `.github/workflows/model-card.yml`. If
copying by hand, replace every `$default-branch` with the destination repo's default branch.
Set `HF_REPO`, configure the trusted publisher in the Hub repository as described in the
workflow, then run it on the default branch with **upload** unchecked to review the comparison.
Run with **upload** checked when the card is ready to publish.

## Keep copies in step

Use a separate adoption PR in each repo. Record the template revision in the PR so the next update
can be compared with what the repo originally adopted. For later updates, carry over the shared
changes and preserve repo-specific commands, rules and skills.
