---
title: Cite a skill
description: How to cite a skill, a workflow, or the library, and how to record what the AI did.
sidebar:
  order: 3
---

Every skill has a version number, and each version is fixed. So a project can record exactly which skills it used, much like registering analysis code. It also gives the skill's authors credit.

## A skill

Name the skill, its version, its authors, and the library. Each skill's page on the [library site](https://besci-skills.vercel.app/skills/) has a ready-made **Cite this skill** block you can copy.

In APA style:

> Wu, Z. (2026). *Test whether people understand your survey questions* (Version 0.3.0) [AI skill]. Behavioral Science Skills Library, The Agency Fund and Irrational Labs. https://github.com/agency-fund/besci-skills/tree/main/skills/draft-cognitive-interview-script

In a methods section:

> Interview scripts were drafted with the `draft-cognitive-interview-script` skill (v0.3.0, Behavioral Science Skills Library) in Claude and revised by the research team.

To point at the exact version, link to a git tag or commit instead of `main`: `https://github.com/agency-fund/besci-skills/tree/<tag>/skills/<name>`.

## A workflow

> Author(s) (Year). *Workflow title* (Version x.y.z) [AI skill workflow]. Behavioral Science Skills Library. URL

List the skills the workflow ran, with their versions, in a supplement.

## The library

Use the **Cite this repository** button on the [GitHub repository](https://github.com/agency-fund/besci-skills). It reads the library's `CITATION.cff` file.

## Recording what the AI did

We encourage you to follow Busara's [SIFA framework](https://busara.global/our-works/the-sifa-tool-for-a-statement-of-intellectual-fellowship-and-accountability/) (Statement of Intellectual Fellowship and Accountability), which records how people and AI tools each contributed to a piece of work. The [`draft-sifa-declaration`](https://besci-skills.vercel.app/skills/draft-sifa-declaration/) skill writes one for you. A minimal statement looks like this:

> *AI contribution.* The following skills from the Behavioral Science Skills Library were used: [list with versions]. The AI produced [drafts / analyses / code]. Human authors [reviewed, revised, decided X]. Responsibility for the final work rests with the human authors.

## For a pre-registration or OSF project

Record:

- the skill names and versions, or the git tag;
- which model and product you ran them in, and when;
- anything you did differently from the skill's steps;
- the expected output from the skill's test cases, if you used it as a quality check.
