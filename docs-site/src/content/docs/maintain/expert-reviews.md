---
title: Expert reviews
description: How maintainers find, answer, and close expert reviews.
sidebar:
  order: 4
---

Expert reviews arrive as GitHub issues, filed from a skill's page or by hand. This page is for the people who answer them. To write one, see [Review a skill](/contribute/review/).

Each review is read against the exact version it was written for; the issue links to the skill's text at that commit. A review doesn't change a skill's `status` or `reviewed_by`. Only a maintainer's review of a pull request does that.

## Finding reviews

Each issue is titled `[Expert review] <skill> v<version> by <name> (<org>)` and has the labels `expert-review`, `skill:<name>`, `stage:<stage>`, `verdict:<verdict>`, and `org:<org>`.

```sh
gh issue list --label expert-review --state open                       # everything waiting
gh issue list --label expert-review --label skill:define-key-behavior  # one skill
gh issue list --label expert-review --label verdict:needs-revision     # the serious ones
```

Maintainers go through open reviews at the monthly meeting.

## Answering a review

Each review ends one of two ways.

**A new version answers it.**

1. Revise the skill and raise `metadata.version`.
2. Cite the issue in the new `CHANGELOG.md` entry: `Addresses expert review #42 (Jane Doe): added a cost column to the scoring table.`
3. Put `Closes #42` in the pull request description, so merging closes the issue.

The library site reads the changelog when it builds. From then on, the skill's **Reviews** tab shows the review as **Answered in v0.2.0**, with that sentence. One entry can answer several reviews; cite each number.

**No change.** Reply on the issue with the reason, add the label `review:declined`, and close it as "not planned". The skill's page shows it as **Closed without changes**.

## Working through reviews with an AI agent

The format is fixed so an agent can do the clerical work. Give Claude Code, or a similar agent working in the repository, a prompt like this:

```text
Read the open expert reviews of <skill-name>:
gh issue list --label expert-review --label skill:<skill-name> --state open --json number,title,body
List each review's points, grouped by the part of the skill it concerns. For each point,
say whether you would change the skill and how, quoting the line it affects. Wait for my
decisions, one review at a time. Then revise the skill with besci-skill-creator, bump the
version, write a CHANGELOG entry that cites every review it answers ("Addresses expert
review #N (reviewer): ..."), run the validator, and open a pull request whose description
says "Closes #N" for each. For points we decline, draft a reply for each issue instead.
```

Keep a person on every decision. A review is expert judgment; the agent organizes it but doesn't settle it.

The full reference is [`docs/expert-reviews.md`](https://github.com/agency-fund/besci-skills/blob/main/docs/expert-reviews.md) in the repository.
