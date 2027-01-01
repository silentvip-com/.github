# silentVIP — organization profile and GitHub defaults

Organization profile for silentVIP, with default issue templates and pull request template for every [silentvip-com](https://github.com/silentvip-com) repository without its own.

## Overview

The special `.github` repository of the [silentvip-com](https://github.com/silentvip-com) organization. GitHub reads it in two ways:

- `profile/README.md` is shown on the organization's page at https://github.com/silentvip-com. Edit it to change that page.
- Files under `.github/` are the **defaults** for every repository in the organization that has no files of its own: issue templates, the pull request template, the security policy and the support file.

## Features

- Organization profile (`profile/README.md`).
- Default issue templates, each setting an organization issue type (Initiative > Epic > Feature / Task / Bug):
  - **Bug** (type Bug), **Work item** and **Decision needed** (type Task): Markdown templates.
  - **Feature** (type Feature), **Epic** (type Epic) and **Initiative** (type Initiative): issue forms (YAML).
  - Every template adds the `needs-triage` label; blank issues start with no label.
- Issue chooser links (`config.yml`): silentVIP website (https://www.silentvip.com); Urgent help with a trip that's underway (https://www.silentvip.com/travel-support); Report a security vulnerability (https://www.silentvip.com/trust#disclosure). Blank issues are allowed.
- Default pull request template (`.github/pull_request_template.md`).
- Organization security policy (`.github/SECURITY.md`), the default for every repository without its own.
- Organization support file (`.github/SUPPORT.md`), linked from every repository's New issue page: issues are for the software; urgent trip help at https://www.silentvip.com/travel-support; everything else at support@silentvip.com; vulnerabilities through the security policy.
- Repository ruleset (`rulesets/main-no-deletion.json`): `main` cannot be deleted. It blocks nothing else, so force pushes and API merges still work.
- Branch protection for `main` (`protection/main.json`): both jobs of the `check` workflow, **Issue forms are valid** and **Links work**, must pass before anything merges to `main`. Strict is off, so a branch need not be up to date with `main`.

## Tech stack

Markdown, Markdown issue templates and GitHub issue-form YAML. No build or runtime.

## Repository structure

```
profile/README.md                           the organization profile shown on github.com/silentvip-com
.github/ISSUE_TEMPLATE/bug.md               Bug template (type Bug)
.github/ISSUE_TEMPLATE/config.yml           issue chooser: blank issues allowed; contact links
.github/ISSUE_TEMPLATE/decision-needed.md   Decision needed template (type Task)
.github/ISSUE_TEMPLATE/epic.yml             Epic form (type Epic)
.github/ISSUE_TEMPLATE/feature.yml          Feature request form (type Feature)
.github/ISSUE_TEMPLATE/initiative.yml       Initiative form (type Initiative)
.github/ISSUE_TEMPLATE/work-item.md         Work item template (type Task)
.github/SECURITY.md                         organization security policy (the default for every repository)
.github/SUPPORT.md                          where to get help: trip support, support email, security (the default for every repository)
.github/dependabot.yml                      Dependabot: weekly updates for the pinned GitHub Actions and PyYAML
.github/scripts/check-issue-forms.py        validates the issue forms (run by the check workflow)
.github/scripts/requirements.txt           the check's Python dependency (PyYAML), pinned; updated by Dependabot
.github/workflows/check.yml                 check workflow: issue forms and links, on pull requests, pushes to main and weekly
.github/pull_request_template.md            default pull request template
README.md                                   this file
.gitignore                                  ignores .venv/, the local virtual environment for the check
protection/main.json                        branch protection for main: the check workflow's jobs are required (applied with gh api, see Deployment)
rulesets/main-no-deletion.json              repository ruleset: main cannot be deleted (applied with gh api, see Deployment)
```

## Getting started

Prerequisites: write access to `silentvip-com/.github` and the GitHub CLI (`gh`) or a browser.

```sh
gh repo clone silentvip-com/.github
cd .github
# edit profile/README.md or a file under .github/, then open a pull request
```

Nothing to build. No environment variables or secrets.

### Run the issue-form check locally

The check (`.github/scripts/check-issue-forms.py`) needs Python 3.10+ and PyYAML, pinned in `.github/scripts/requirements.txt`. With [uv](https://docs.astral.sh/uv/) installed, one command from the repository root installs nothing globally:

```sh
uv run --no-project --with-requirements .github/scripts/requirements.txt python3 .github/scripts/check-issue-forms.py
```

Without uv, in a virtual environment:

```sh
python3 -m venv .venv && .venv/bin/pip install -r .github/scripts/requirements.txt
.venv/bin/python .github/scripts/check-issue-forms.py
```

The workflow installs the same pinned PyYAML in a virtual environment before it runs the check.

## Deployment

Changes take effect as soon as they reach `main`: the profile on https://github.com/silentvip-com updates at once, and the default templates apply to every repository without its own. This repository must stay **public** for GitHub to use it and show the profile. A repository with its own `.github/ISSUE_TEMPLATE/` folder or pull request template uses those instead.

Every repository in the organization uses `main` right away, so `main` is protected by the repository ruleset in `rulesets/main-no-deletion.json`. The ruleset only blocks deleting `main`. Force pushes and merges by API still work. It has no bypass actors. GitHub does not read this file by itself, so an admin or the organization's GitHub App applies it (once; use PUT on `rulesets/<id>` after a change):

```sh
gh api -X POST repos/silentvip-com/.github/rulesets --input rulesets/main-no-deletion.json
gh api repos/silentvip-com/.github/rulesets   # lists "main: block deletion"
```

A broken issue form or link on `main` reaches every repository in the organization at once, so `main`'s branch protection in `protection/main.json` requires both jobs of `.github/workflows/check.yml` by the names they show on a pull request: **Issue forms are valid** and **Links work**. Strict is off; every other setting matches what `main` already had. GitHub does not read this file by itself either, so an admin or the organization's GitHub App applies it, again after renaming or adding a job in `check.yml`:

```sh
gh api -X PUT repos/silentvip-com/.github/branches/main/protection --input protection/main.json
gh api repos/silentvip-com/.github/branches/main/protection -q '.required_status_checks.contexts'   # ["Issue forms are valid","Links work"]
```

## Related repositories

- [All silentvip-com repositories](https://github.com/orgs/silentvip-com/repositories) (the profile describes them).
- `silentvip-com/.github-private` (private): the members-only organization profile.

## Security

Please do not report a vulnerability in a public issue. Report it privately:

- Email **support@silentvip.com** with the subject "Security". This is the contact published in [www.silentvip.com/.well-known/security.txt](https://www.silentvip.com/.well-known/security.txt).
- silentVIP's disclosure policy: [www.silentvip.com/trust#disclosure](https://www.silentvip.com/trust#disclosure).

The full policy is [.github/SECURITY.md](.github/SECURITY.md).

## License / ownership

Proprietary — © silentVIP LLC. All rights reserved.
