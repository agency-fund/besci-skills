# Instructions for AI agents working in this repository

This is the Behavioral Science Skills Library: a content repository of AI skills plus the tooling that validates, catalogs, packages, and publishes them. Read these before changing anything.

## Read first

- `CONTEXT.md`: the vocabulary. Use its terms (skill, atomic skill, meta-skill, workflow, trigger rule, escalation point, stage, evidence base, test case) and avoid the terms it lists under "Avoid".
- `docs/skill-spec.md`: the contract every skill meets. `scripts/besci_validate.py` enforces it.
- `docs/canonical-sources.md`: the sources a skill's task must appear in to earn a place, and the frameworks the library carries by choice.
- `GOVERNANCE.md`: who decides what. The spec and the validator record the decisions in force; do not relitigate them inside another change. Propose a change to them in its own pull request.

## Commands

```
uv sync                                  # once
uv run scripts/besci_validate.py         # every skill; or pass a skill folder
uv run scripts/check_sync.py [--fix]     # bundled copies match their sources
uv run scripts/snapshot_catalog.py       # regenerates the navigator's catalog
uv run scripts/build_site.py             # site/dist/ (gitignored)
uv run scripts/package_skills.py         # dist/*.skill (gitignored)
uv run python scripts/test_submit.py     # upload-endpoint tests, no network
uv run python scripts/test_feedback.py   # sign-in and expert-review tests, no network
cd docs-site && npm ci && npm run build  # docs site (Node 24); npm run dev to preview
```

CI runs the validator, the sync check, the site build, packaging, test_feedback, and the docs build on every pull request. Run them all before you finish.

## Rules

1. **One validator.** Change validation rules only in `scripts/besci_validate.py`, then update `docs/skill-spec.md` and `skills/besci-skill-creator/references/checklist.md` to match, then `uv run scripts/check_sync.py --fix`.
2. **Never hand-edit generated files**: `skills/besci-navigator/references/catalog.md`, anything under `site/dist/`, `dist/`, or `docs-site/dist/`, the bundled copies listed in `scripts/check_sync.py`, or the version line at the top of each `SKILL.md` (`check_sync.py --fix` writes it from `metadata.version` and the top `CHANGELOG.md` entry).
3. **Frontmatter is spec-compliant.** Only `name`, `description`, `license`, `compatibility`, `allowed-tools`, `metadata`. Everything under `metadata` is a plain string; lists are comma-separated. No nested objects.
4. **Skill names are verb-first kebab-case** from the verb list in `taxonomy.yaml`; meta-skills use the `besci-` prefix. American spelling everywhere.
5. **Eight sections, fixed order**, in every atomic skill's `SKILL.md`. "Before you start" and "When to bring in a specialist" may be "Not applicable: <real reason>". Four named test cases, each with assertions. Atomic skills carry `references/worked-example.md` and `references/evidence.md`. Changelog top entry matches `metadata.version`.
6. **Never invent a citation.** Resolve the DOI or open the page before a source goes into a skill, and leave out anything that cannot be verified.
7. **Skills do not get a README.** Instructions go in `SKILL.md` or `references/`.
8. **`skills/` holds skills only.** Workflows go in `workflows/<name>.md`.
9. **Evals cost money.** Do not run `skills/besci-eval/scripts/run_evals.py` without the user's go-ahead; use `--dry-run` to show the plan.
10. **Do not commit** `site/dist/`, `dist/`, `docs-site/dist/`, `docs-site/node_modules/`, `.venv/`, `__pycache__/`, or `*-workspace/`.
11. **Keep `SKILL.md` under 500 lines.** Move detail to `references/`.
12. **Taxonomy changes** go in the same pull request as the skill that needs them.
13. **Supporting skills and meta-skills are the exception.** A skill with `type: supporting` in the stage `other` is a plain skill: rules 4 and 5 do not apply to it, and only its frontmatter and files are checked (`docs/skill-spec.md`, section 13). A meta-skill's body takes whatever shape serves its job: rule 5 does not apply to it, but it keeps a changelog and at least one test case (section 14).
14. **Answering an expert review**: cite the issue in the new version's CHANGELOG entry ("Addresses expert review #42 (Jane Doe): ...") and put "Closes #42" in the pull request. The site uses the CHANGELOG citation to mark the review answered. See `docs/expert-reviews.md`.

## Where things are

| Path | What |
|---|---|
| `skills/<name>/` | one skill: SKILL.md, evals/, CHANGELOG.md, optional references/ scripts/ assets/ |
| `skills/besci-*` | the three meta-skills; each bundles a copy of the validator or templates |
| `workflows/` | workflow files and template |
| `template/skill-template/` | the starting point for a new skill |
| `taxonomy.yaml` | stages, types, statuses, where-tested values, verbs, io types, suggested tags |
| `scripts/` | validator, sync check, site builder, snapshot, packager, zip safety, inbox unpacker, submit tests |
| `site/src/` | site assets; the builder generates pages from skills |
| `docs-site/` | the docs site (Starlight with the Nova theme): getting started, install, use, contribute, about, and maintainer pages in Markdown under `src/content/docs/`; its own Vercel project |
| `api/` | the site's server functions on Vercel: upload (`submit.py`), Google sign-in (`auth.py`), expert reviews (`review.py`, `reviews.py`), ratings (`ratings.py`), database check (`health.py`); `_common.py` and `_review_issue.py` are shared code; `schema.sql` is the Supabase schema |
| `.claude-plugin/` | marketplace and plugin manifests; one plugin, all skills |
| `.github/` | CI, inbox unpack, snapshot commit, release zips, PR and issue templates |
| `docs/` | the skill spec, canonical sources, taxonomy, and expert reviews (`citing.md` points to the docs site) |

## Adding a skill as an agent

Use `besci-skill-creator` if it is installed; otherwise copy `template/skill-template/`, follow the spec, run the validator, and run `scripts/snapshot_catalog.py` so the navigator knows about it. Set `status: draft`. Do not set `published` or `reviewed_by`; a human reviewer does that.
