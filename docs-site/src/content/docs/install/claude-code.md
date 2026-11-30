---
title: Claude Code
description: Install the skills in Claude Code with two commands.
sidebar:
  order: 3
  badge:
    text: Recommended
    variant: success
---

Run both commands in Claude Code, in this order. The first tells Claude Code where the skills are. The second installs them.

```text title="1. Add the library (once)"
/plugin marketplace add agency-fund/besci-skills
```

```text title="2. Install it"
/plugin install besci-skills@besci-skills
```

Already added the library before? Run only the second command.

In a regular terminal, outside Claude Code, use these instead:

```sh
claude plugin marketplace add agency-fund/besci-skills
claude plugin install besci-skills@besci-skills
```

Then describe what you're working on, or type `/besci-navigator`.

Next: [turn on updates](/update/claude-code/). They're off until you do.
