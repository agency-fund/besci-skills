---
title: How skills work
description: What happens when a skill runs, how to find the right one, and how to read a skill's page.
sidebar:
  order: 1
---

A skill is a set of instructions your AI assistant loads when a request calls for it. Until then, the assistant only knows each skill's name and a one-line description. When your request matches, it reads the full instructions and follows them. [About](/about/#whats-in-a-skill) explains the idea in more depth.

## Calling a skill

There are two ways a skill can start. You call it by name, or you describe your problem and the assistant picks a skill whose description fits. When the assistant chooses, it sometimes answers without using a skill at all.

We recommend calling the navigator yourself: type `/besci-navigator` in Claude Code or Claude. It asks about your problem one question at a time and recommends skills in the order to use them. You can start with it, or ask your question first and call it later in the same conversation. [Getting started](/getting-started/#run-the-navigator-meta-skill) shows what to type in other tools.

If you already know which skill you need, call it the same way, with `/draft-survey-items`, or in a sentence: "use `draft-survey-items` for our baseline survey".

## What a skill does in the conversation

A skill starts with a short plain opening: what it will help with, an everyday example, and the steps. Then it tells you what it rests on: the published sources behind its method, how settled that evidence is, and a link to its page on the library site, where you can read the method and every source before you go on. The first time a skill runs in a conversation, it also tells you its version and when it was last updated, so you know which one you're using. Then it asks about your program, one question at a time, starting with what you already have. Short answers are fine. It gives you the answer first, and the full working when you ask.

What you get back follows the skill's output template, so you know what to expect and can compare one run with another. At the end, the skill tells you which situations need a specialist, what kind, and what to hand them.

Skills that do calculations, such as [estimate-sample-size](https://besci-skills.ai/skills/estimate-sample-size/), run a small script for the numbers instead of having the AI work them out.

## Finding a skill

Skills are grouped by the stage of a project where you'd use them. Each stage links to its skills in the catalog.

| Stage | Use it to |
|---|---|
| [Define](https://besci-skills.ai/skills/?stage=define) | Turn a goal, population, or outcome into something specific enough to work on. |
| [Diagnose](https://besci-skills.ai/skills/?stage=diagnose) | Explain why people behave the way they do now: barriers, drivers, context. |
| [Design](https://besci-skills.ai/skills/?stage=design) | Write intervention content, messages, incentives, or strategy. |
| [Measure](https://besci-skills.ai/skills/?stage=measure) | Choose, adapt, or build survey questions and other measures. |
| [Test](https://besci-skills.ai/skills/?stage=test) | Plan a pilot, experiment, or evaluation. |
| [Analyze](https://besci-skills.ai/skills/?stage=analyze) | Analyze the data from a test and interpret the result. |
| [Implement](https://besci-skills.ai/skills/?stage=implement) | Roll out, adapt, or scale what worked, and report what you did. |

Many skills produce something another skill takes in. A barrier diagnosis, for example, is what lever selection starts from. The [skill map](https://besci-skills.ai/map/) draws these links for every skill, and [workflows](/use/workflows/) put them in order for common jobs.

## Reading a skill's page

Every skill has a page on the [library site](https://besci-skills.ai/skills/), and you can read it without installing anything. The tabs are:

| Tab | What's in it |
|---|---|
| Skill | The instructions the AI follows, plus how to install and cite the skill. |
| Test cases | Realistic requests the skill was checked against, and what a good answer looks like. |
| References | Longer material the skill opens only when a step needs it, such as a worked example and the evidence behind it. |
| Scripts | Code the skill runs for calculations. Only some skills have these. |
| Version history | What changed in each version. |
| Reviews | Expert reviews and ratings from other users. |

The badges at the top show the skill's stage, version, and status. A **draft** skill works but hasn't been reviewed by a maintainer yet.

## Using a skill without AI

Each skill is written so a person can follow it. If you can't put your data into an AI product, read the skill as a methods guide and apply the steps yourself, or practice with the AI on a made-up example first.
