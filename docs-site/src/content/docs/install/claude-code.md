---
title: Claude Code
description: Install the skills in Claude Code with two commands.
sidebar:
  order: 1
  badge:
    text: Recommended
    variant: success
---

Run both commands inside Claude Code, in this order. The first tells Claude Code where the library is. The second installs every skill.

```text title="1. Add the library (once)"
/plugin marketplace add agency-fund/besci-skills
```

```text title="2. Install it"
/plugin install besci-skills@besci-skills
```

The second command opens a panel. Choose where to install (for yourself, the default, or for one project) and confirm. If you've added the library before, run only the second command.

From a regular terminal, outside Claude Code, the same two steps are:

```sh
claude plugin marketplace add agency-fund/besci-skills
claude plugin install besci-skills@besci-skills
```

## Turn on updates

Claude Code doesn't update this library until you tell it to. Run `/plugin`, open the **Marketplaces** tab, pick **besci-skills**, and turn on auto-update. [Keep skills up to date](/update/#claude-code) has the details.

## Try it

Describe what you're working on, or type `/besci-navigator` to have the navigator help you pick a skill.

Plugins you install in Claude Code are also available in the Claude app's Code tab on the same computer, so you don't need to install them twice.
