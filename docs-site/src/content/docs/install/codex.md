---
title: Codex
description: Install the skills in Codex with two commands, and keep them up to date.
---

Codex and the ChatGPT desktop app share one set of plugins on your computer. Install in either one and both have the skills. If you'd rather use menus, follow [ChatGPT](/install/chatgpt/).

## Install

Run these in a terminal:

```sh title="1. Add the library (once)"
codex plugin marketplace add agency-fund/besci-skills
```

```sh title="2. Install it"
codex plugin add besci-skills@besci-skills
```

Start a new session to use the skills.

## Get updates

### Automatic

There's nothing to turn on. Codex refreshes the library when it starts, and new sessions use the new versions.

### Manual

If a skill looks out of date, run:

```sh
codex plugin marketplace upgrade besci-skills
```

## Try it

Type `$besci-navigator` and describe what you're working on. `/skills` lists every skill you have. See [Run the navigator](/getting-started/#run-the-navigator-meta-skill).
