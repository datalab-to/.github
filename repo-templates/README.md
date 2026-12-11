# Templates for Datalab's public repos

Files that each public repo copies and fills in. Unlike the community files in this repo's root,
GitHub doesn't apply these anywhere by itself. Copy them, replace every `<placeholder>`, and delete
the template comments and the parts that don't apply.

| Template | Copy to | For |
| --- | --- | --- |
| [`agents/AGENTS.md`](agents/AGENTS.md) | `AGENTS.md` | Every repo. Instructions for coding agents: what the repo is, layout, commands, rules. |
| [`agents/CLAUDE.md`](agents/CLAUDE.md) | `CLAUDE.md` | Every repo. One line, `@AGENTS.md`, so Claude Code reads the same file. |
| [`agents/skills/release/`](agents/skills/release/SKILL.md) | `.agents/skills/release/` | Repos that publish releases. Bump the version and write the changelog section. |
| [`model-repo/README.md`](model-repo/README.md) | `README.md` | Model repos (surya, chandra, indra, lift). Landing to first result; long material goes in `docs/`. |
| [`model-repo/MODEL_CARD.md`](model-repo/MODEL_CARD.md) | `MODEL_CARD.md` | Model repos. The source of the Hugging Face card, about the weights. |
| [`model-repo/docs/self-hosting.md`](model-repo/docs/self-hosting.md) | `docs/self-hosting.md` | Models served by vLLM, llama.cpp or MLX. Serving without the package. |
| [`../workflow-templates/model-card.yml`](../workflow-templates/model-card.yml) | `.github/workflows/model-card.yml` | Model repos. Uploads `MODEL_CARD.md` to the Hub with trusted publishing. |

The model-repo templates come from the pilots in indra (`MODEL_CARD.md`, the card workflow, the
README layout) and surya (`docs/self-hosting.md`, serving without the package).

## Agent files and skills

Each repo keeps its skills in `.agents/skills/`, and `.claude/skills` is a symlink to it:

- `.agents/skills/release/`: copied from `agents/skills/release/`.
- `.agents/skills/<package>`: a symlink to `<package>/skills`, the skill shipped in the package,
  so the two can't drift.
- `.claude/skills`: a symlink to `../.agents/skills`.

`.agents/skills/` is the real folder because `--install-skill` already installs there and most
agents read it. Claude Code reads `.claude/skills/`, hence the link. This repo uses the same layout;
see the root [`AGENTS.md`](../AGENTS.md).

```bash
T=path/to/datalab-to/.github/repo-templates
cp "$T/agents/AGENTS.md" "$T/agents/CLAUDE.md" .
mkdir -p .agents/skills .claude
cp -R "$T/agents/skills/release" .agents/skills/        # repos that publish releases
ln -s ../../<package>/skills .agents/skills/<package>   # repos that ship a skill
ln -s ../.agents/skills .claude/skills
```

Fill in `AGENTS.md` from the README, `pyproject.toml` and the CI workflows, and run every command
in it. On a Windows checkout without symlink support, each link becomes a text file: the skills
still load from `.agents/skills/`, and only Claude Code misses them.

## Keeping copies in step

A skill must be inside the repo that uses it, so `release` is copied, not linked. Change a template
here first, then copy the change into each repo that uses it.
