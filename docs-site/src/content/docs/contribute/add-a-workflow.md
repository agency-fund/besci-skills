---
title: Add a workflow
description: Contribute a sequence of skills for a job too big for one skill.
sidebar:
  order: 5
---

A workflow is a recommended set of existing skills for a job too big for one skill. It states how the skills relate: which comes after which, which can run side by side, and where a person has to decide before the next step. Even "use these three, in any order, but A before B" counts. See [Workflows](/use/workflows/) for the ones the library has.

Workflows aren't skills. Each one is a single Markdown file in [`workflows/`](https://github.com/agency-fund/besci-skills/tree/main/workflows), never in `skills/`.

## Draft one

The quickest way is on the library site. Choose skills with their **Add** buttons, put them in order in the [workflow builder](https://besci-skills.vercel.app/workflows/build/), and use it to start a proposal.

The navigator can also do it: after it recommends a set of skills, ask it to save them as a workflow file. Or write one by hand by copying [`workflows/WORKFLOW-TEMPLATE.md`](https://github.com/agency-fund/besci-skills/blob/main/workflows/WORKFLOW-TEMPLATE.md) to `workflows/<name>.md`.

## What a workflow file has

- A header with a name, title, description, version, status, authors, and the stages it covers.
- **What it is for**: the job and the situation it fits.
- **When to use it**, including when not to and what to use instead.
- **Skills in this workflow**: a table with each step's skill and version, its relationship to the other steps, what it passes on, and the decision a person makes there.

Relationships are one of `start`, `after N`, `parallel with N`, `independent`, or `optional`. Every skill a workflow names must exist; the validator checks this.

## Submit it

Open a pull request with the new file. A maintainer reviews it like a skill. From 2027, invited expert organizations will be asked to contribute the workflows they actually use.
