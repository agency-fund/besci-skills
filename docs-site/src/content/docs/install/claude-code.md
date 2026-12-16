---
title: Claude Code
description: Install the skills in Claude Code with two commands, and turn on automatic updates.
sidebar:
  badge:
    text: Recommended
    variant: success
---

The steps are the same in the terminal, in the Claude app's **Code** tab, and in VS Code. They share one set of plugins on your computer, so you only do this once.

## Install

Run both commands inside Claude Code, in this order. The first tells Claude Code where the library is. The second installs every skill.

```text title="1. Add the library (once)"
/plugin marketplace add agency-fund/besci-skills
```

```text title="2. Install it"
/plugin install besci-skills@besci-skills
```

The second command opens a panel. Choose where to install (for yourself, the default, or for one project) and confirm.

From a regular terminal, outside Claude Code, the same two steps are:

```sh
claude plugin marketplace add agency-fund/besci-skills
claude plugin install besci-skills@besci-skills
```

## Get updates

### Automatic (recommended)

Automatic updates are off until you turn them on. You do this once:

1. Type `/plugin` and press Enter.
2. Press the right arrow key until you reach **Marketplaces**.
3. Pick **besci-skills**.
4. Pick **Turn on auto-update**.

Claude Code then checks for new versions in the background each time you use it. When it installs one, it tells you to run `/reload-plugins`. You can do that to switch right away, or just carry on: your next session uses the new version.

### Manual

```text
/plugin marketplace update besci-skills
```

## Try it

Type `/besci-navigator` and describe what you're working on. See [Run the navigator](/getting-started/#run-the-navigator-meta-skill).
