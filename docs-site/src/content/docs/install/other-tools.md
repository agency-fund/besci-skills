---
title: Cursor, GitHub Copilot, and other AI agents
description: Install the skills in other AI agents with the skills command-line tool, and keep them up to date.
sidebar:
  label: Other AI agents
---

The `skills` tool installs the library into Cursor, GitHub Copilot, OpenCode, and many other agents. It needs [Node.js](https://nodejs.org) 22.20 or newer.

## Install

Run this in a terminal. It asks which agents to install into. `-g` makes the skills available in every project; leave it off to install into the current project only.

```sh title="Every skill"
npx skills add agency-fund/besci-skills --skill '*' -g
```

```sh title="Just the navigator"
npx skills add agency-fund/besci-skills --skill besci-navigator -g
```

:::caution
Don't use `--all`. It installs into every agent the `skills` tool knows about, not only yours.
:::

## Get updates

The `skills` tool doesn't update on its own. To see whether any skill has a newer version:

```sh
npx skills check
```

To update the skills you installed with `-g`:

```sh
npx skills update -g
```

## Try it

Ask your agent to "use besci-navigator" and describe what you're working on. See [Run the navigator](/getting-started/#run-the-navigator-meta-skill).
