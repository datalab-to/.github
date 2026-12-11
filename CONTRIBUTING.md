# Contributing to Datalab open source

Thanks for helping. This guide applies to every public repository in the
[datalab-to](https://github.com/datalab-to) organization unless the repository has its own
`CONTRIBUTING.md`.

## Before you start

- **Questions** go to the [Datalab Slack community](https://www.datalab.to/community?utm_source=gh-issues&utm_medium=contributing), not to issues.
- **Bugs:** search the open issues first, then open one with the bug report form. A bug we can
  reproduce, with a sample file and the raw output, gets fixed much faster.
- **Larger changes:** open an issue or ask in Slack before writing a lot of code, so we can agree
  on the approach.

### Filing from the command line or an agent

`gh issue create` and the API skip the issue forms. Pass `--title` and `--body`, and write the body
with the same `###` headings the form produces, in this order, so the issue reads like one filed
from the web:

- **Bug:** What kind of bug is it?, What happened?, Package and version, Inference backend, Backend
  version, Hardware and OS, Command or code, Sample input, Raw output, Anything else?
- **Feature request:** What problem are you trying to solve?, What would you like to happen?,
  Alternatives and workarounds, Anything else?

Put commands and output in code blocks, and remove API keys and anything confidential. Maintainers
also add `--label bug` or `--label enhancement`, which the forms would apply.

## Pull requests

1. Fork the repository and branch from the default branch.
2. Keep each PR to one change. Follow the repository's README for setup, tests and linting.
3. Add or update tests where practical, and describe how you tested in the PR.
4. Don't bump the version unless a maintainer asks; maintainers usually do that when they release.
5. Title the PR as a [Conventional Commit](https://www.conventionalcommits.org/):
   `<type>(<scope>): <description>`, such as `fix(cli): keep table cells that span two pages`.
   Types: `feat`, `fix`, `perf`, `refactor`, `docs`, `test`, `build`, `ci`, `chore`, `revert`. The
   scope is optional; add `!` before the colon for a breaking change (`feat(api)!: ...`). PRs are
   squash-merged with the title as the commit message, and a check fails any other title. A
   maintainer can fix the title for you.

Some tests need a GPU and run on our own runners, so they don't run automatically on pull requests
from forks. Maintainers run them before merging.

### License

Contributions are accepted under the repository's license.

## Changelog

Repositories that publish releases keep a `CHANGELOG.md` at their root, in this format:

```markdown
# Changelog

## 1.4.0 - 2026-11-27

New:

- `convert` accepts a folder and processes every file in it.

Fixed:

- Tables that span two pages are no longer split in two.
```

- Newest release first, one `## <version> - <date>` section per release. The date is the day the
  release ships, as `YYYY-MM-DD`. [Keep a Changelog](https://keepachangelog.com)'s bracketed form,
  `## [1.4.0] - 2026-11-27` with compare links at the end of the file, is fine too.
- Entries are grouped under short headings such as "New:", "Changed:" and "Fixed:". Use
  "Breaking:" for anything that needs users to change their code, config or install.
- Write for users, not as commit messages: say what changed and what they need to do.
- The section is written in the pull request that bumps the version.
- The release's GitHub notes are copied from that section, followed by GitHub's list of the pull
  requests merged since the previous release.

## Code of conduct

Everyone taking part follows our [Code of Conduct](https://github.com/datalab-to/.github/blob/main/CODE_OF_CONDUCT.md).

## Security

Don't report vulnerabilities in public issues. See [SECURITY.md](https://github.com/datalab-to/.github/blob/main/SECURITY.md).
