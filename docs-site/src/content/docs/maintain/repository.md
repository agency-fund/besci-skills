---
title: Repository and commands
description: How the repository is laid out, how to set it up, and what CI checks.
sidebar:
  order: 1
---

Everything lives in one repository, [`agency-fund/besci-skills`](https://github.com/agency-fund/besci-skills): the skills, the tools that check and package them, the library site, its server functions, and these docs.

## Layout

| Path | What's in it |
|---|---|
| `skills/<name>/` | One folder per skill: `SKILL.md`, `evals/`, `CHANGELOG.md`, and optional `references/`, `scripts/`, `assets/`. |
| `skills/besci-*` | The three meta-skills: navigator, eval, and skill creator. Each carries a copy of the validator or templates. |
| `workflows/` | One Markdown file per workflow, plus the template. |
| `template/skill-template/` | The starting point for writing a skill by hand. |
| `taxonomy.yaml` | Stages, types, statuses, verbs, input and output types, and suggested tags. |
| `docs/` | The skill spec, canonical sources, taxonomy notes, citing, and expert reviews. |
| `scripts/` | Validator, sync check, site builder, catalog snapshot, packager, zip safety, inbox unpacker, and tests. |
| `site/src/` | Assets for the library site. `scripts/build_site.py` generates its pages. |
| `api/` | The library site's server functions on Vercel, and the database schema. |
| `docs-site/` | These docs (Starlight). |
| `inbox/` | Drop zone for `.skill` files uploaded through GitHub's website. |
| `.claude-plugin/` | The marketplace and plugin manifests. |
| `.github/` | CI and other automation, plus issue and pull request templates. |

Words like *skill*, *atomic skill*, *meta-skill*, *workflow*, and *stage* have fixed meanings here. [`CONTEXT.md`](https://github.com/agency-fund/besci-skills/blob/main/CONTEXT.md) defines them.

## Setup

The Python tools use [uv](https://docs.astral.sh/uv/). The docs site needs Node 24.

```sh
git clone https://github.com/agency-fund/besci-skills
cd besci-skills
uv sync
```

## Commands

```sh
uv run scripts/besci_validate.py           # check every skill, or pass a skill folder
uv run scripts/check_sync.py [--fix]       # bundled copies match their sources
uv run scripts/snapshot_catalog.py         # refresh the navigator's catalog
uv run scripts/build_site.py               # build the library site into site/dist/
uv run scripts/package_skills.py           # build .skill files into dist/
uv run python scripts/test_skillzip.py      # .skill packing and unpacking tests
uv run python scripts/test_feedback.py     # sign-in and review tests, no network
```

For the docs:

```sh
cd docs-site
npm ci           # once
npm run dev      # live preview at http://localhost:4321
npm run build    # what CI and Vercel run
```

Never edit generated files by hand: `skills/besci-navigator/references/catalog.md`, anything under `site/dist/`, `dist/`, or `docs-site/dist/`, and the bundled copies listed in `scripts/check_sync.py`.

## Automation

| Workflow | When it runs | What it does |
|---|---|---|
| `ci.yml` | Every pull request and push to `main` | Runs the validator, the sync check, the site build, packaging, and the sign-in tests, and posts the validator's report on the pull request. A second job builds the docs. |
| `inbox.yml` | Pull requests that touch `inbox/` | Unpacks an uploaded `.skill` file into `skills/<name>/`, commits it to the branch, and posts the validator's report. |
| `snapshot.yml` | Pushes to `main` that change skills, workflows, or the taxonomy | Regenerates the navigator's catalog snapshot and commits it if it changed. |
| `release.yml` | Pushing a `v*` tag | Validates, packages every skill, and attaches the `.skill` files to a GitHub release. |
| `keepalive.yml` | Every three days | Calls the site's health check so the free database doesn't pause. |

`main` is protected: every change needs green CI and one approving review from a maintainer.

## Working with AI agents

AI coding agents working in the repository should read [`AGENTS.md`](https://github.com/agency-fund/besci-skills/blob/main/AGENTS.md) first. It lists the rules the validator can't check, such as never inventing a citation and keeping validation rules in one place.
