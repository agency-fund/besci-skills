---
title: Plugin and releases
description: How the library is packaged as one plugin, how updates reach users, and how releases work.
sidebar:
  order: 3
---

Every install route on the [install pages](/getting-started/#install-the-skills) reads the same two files in `.claude-plugin/`. The repository root is both the marketplace and the one plugin it lists, so installing the plugin installs every skill in `skills/`.

| File | What it says |
|---|---|
| `.claude-plugin/marketplace.json` | The marketplace `besci-skills`, with one plugin, `besci-skills`, whose source is the repository root. |
| `.claude-plugin/plugin.json` | The plugin's name, display name ("Behavioral Science Skills"), description, author, and license. |

Claude Code and the Claude app read these files directly. Codex reads them too, so `codex plugin marketplace add` works without a separate Codex manifest. The `skills` tool reads the `skills/` folder.

## Why there's no version number

`plugin.json` has no `version` on purpose. With no version set, Claude Code uses the git commit as the version, so every merge to `main` counts as an update for anyone who updates or has auto-update on. A fixed version would hold every user on that version until someone remembered to change it. That's what happened while `plugin.json` said `0.1.0`: nobody who installed the plugin received any change.

Codex reinstalls the plugin whenever the marketplace's contents change, with or without a version.

Each skill still has its own version in its `SKILL.md`, and that's the number to cite.

## Testing the plugin locally

From the repository root:

```sh
claude plugin validate ./
```

It warns about two things on purpose: the missing `version`, and `CLAUDE.md` sitting at the plugin root. Neither blocks an install.

To try your working copy in Claude Code:

```text
/plugin marketplace add ./
/plugin install besci-skills@besci-skills
```

## Releases

Pushing a tag that starts with `v` (for example, `v1.0.0`) runs `release.yml`. It validates every skill, packages each one as a `.skill` file, and attaches them to a GitHub release with a `manifest.json` listing each file's version and checksum. Releases are optional; plugin installs follow `main` directly.

## The navigator's catalog

The navigator carries a snapshot of the whole catalog in `skills/besci-navigator/references/catalog.md`, so it can recommend skills without looking anything up. `snapshot.yml` regenerates it after every merge that changes a skill, a workflow, or the taxonomy. When you add a skill locally, run `uv run scripts/snapshot_catalog.py` so the navigator knows about it.
