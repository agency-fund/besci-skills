---
title: Cursor, GitHub Copilot, Gemini CLI, and others
description: Install the skills in other AI tools with the skills command-line tool.
sidebar:
  label: Other AI tools
  order: 5
---

The `skills` tool installs the skills into the AI tools you pick. It asks which ones. `-g` makes the skills available in every project.

```sh title="Every skill"
npx skills add agency-fund/besci-skills --skill '*' -g
```

```sh title="Just the navigator and the evaluator"
npx skills add agency-fund/besci-skills --skill besci-navigator --skill besci-eval -g
```

Leave off `-g` to install into the current project only.

:::caution
Don't use `--all`. It installs into every tool the `skills` tool knows about, not only yours.
:::

Next: [how to update](/update/#other-ai-tools).
