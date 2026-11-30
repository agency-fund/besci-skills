---
title: Governance
description: Who owns the library, who decides what, and how the rules change.
sidebar:
  order: 5
---

The Agency Fund and Irrational Labs co-own the library under a memorandum of understanding that runs from September 2026 to June 2027. Neither organization can relicense, rename, or shut down the library without the other's agreement. This page summarizes [`GOVERNANCE.md`](https://github.com/agency-fund/besci-skills/blob/main/GOVERNANCE.md), which is the formal version.

## Roles

| Role | What they do |
|---|---|
| Admins | Hold repository admin rights and manage branch protection, labels, secrets, and deployments. At least one from each organization. |
| Maintainers | Review and merge pull requests, triage issues, run the quarterly review, and keep the meta-skills and tools working. |
| Contributors | Write skills and workflows. Who can contribute depends on the phase. |
| Authors | Are credited in a skill's metadata and changelog, and can revise or retire their own skills at any time. |

Current admins and maintainers are listed in [`MAINTAINERS.md`](https://github.com/agency-fund/besci-skills/blob/main/MAINTAINERS.md). New maintainers are added by agreement of the existing maintainers from both organizations.

## Contribution phases

| Phase | When | Who can contribute |
|---|---|---|
| 1 | October to November 2026 | Staff at The Agency Fund and Irrational Labs, testing the process on their own work. |
| 2 | Early 2027 | Invited experts and organizations, who can contribute single skills, sets of skills, or whole workflows. |
| 3 | Later | Anyone. Maintainers review against the spec and check that the skill fits the catalog. |

## Review and merge

Every change to `skills/`, `workflows/`, or `taxonomy.yaml` goes through a pull request, and `main` requires green CI plus one approving review from a maintainer. The reviewer checks the content as well as the structure. On merge, they mark the skill `published` and fill in `reviewed_by`.

The norm is that a reviewer comes from the other organization than the author. Who reviews what is decided at the monthly maintainers' meeting. If no reviewer is free, a skill can be merged as a `draft`; the site flags it until it's reviewed.

## Changing the rules

- Changes to the [skill spec](https://github.com/agency-fund/besci-skills/blob/main/docs/skill-spec.md) or the validator need agreement from maintainers of both organizations, recorded in the pull request.
- Changes to `taxonomy.yaml` (a new stage, verb, or input type) go in the same pull request as the skill that needs them.
- A decision that changes the spec, the validator, or what the library carries gets its own pull request, which records the reasons.

## Retiring skills

Skills are retired, not deleted. A retired skill leaves the catalog and the plugin but stays in git history, so projects that cited a version can still find it.

## Meetings

Maintainers meet every month to triage issues, assign reviews, go through open expert reviews, and settle taxonomy questions.

Once a quarter, they check every published skill against the current spec and run it through `besci-eval` on the latest flagship model. Skills that have fallen behind get flagged or updated.

Conduct expectations are in [`CODE_OF_CONDUCT.md`](https://github.com/agency-fund/besci-skills/blob/main/CODE_OF_CONDUCT.md).
