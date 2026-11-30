---
title: Keep skills up to date
description: How each AI tool gets new versions of the skills, and how to update right away.
---

Skills get better over time as authors and reviewers revise them. Each tool picks up new versions in its own way.

| Tool | Updates on its own? | Tells you? | Update right now |
|---|---|---|---|
| [Claude Code](#claude-code) | Once you turn it on | Yes | `/plugin marketplace update besci-skills` |
| [Claude app and claude.ai](#claude-app-and-claudeai) | Yes, with **Sync automatically** on | No | No button for this yet |
| [Codex](#codex) | Yes, each time Codex starts | No | **Refresh** on the Plugins page |
| [Other AI tools](#other-ai-tools) | No | No | `npx skills update` |

## Claude Code

Automatic updates are off until you turn them on. You only do this once:

1. Run `/plugin` in Claude Code.
2. Open the **Marketplaces** tab.
3. Pick **besci-skills** and turn on auto-update.

Claude Code then checks for updates in each session. When it installs one, it shows:

```text
Plugin updated: besci-skills · Run /reload-plugins to apply
```

Run `/reload-plugins` to switch to the new version, or start a new session.

To update right away:

```text
/plugin marketplace update besci-skills
```

## Claude app and claude.ai

If you left **Sync automatically** on when you added the library, the skills update on their own. The app doesn't tell you when. To check, open **Customize → Plugins** and click **Behavioral Science Skills**; its page shows when it last updated.

There's no button to update right away yet.

## Codex

This covers both the ChatGPT app and the Codex CLI. Codex checks for updates each time it starts and reinstalls the skills when they've changed. New chats get the new versions. It doesn't tell you when this happens.

To update right away, click **Refresh** (↻) on the Plugins page in the ChatGPT app, or run:

```sh
codex plugin marketplace upgrade besci-skills
```

## Other AI tools

The `skills` tool never updates on its own. To see which skills have a newer version:

```sh
npx skills check
```

To update them:

```sh
npx skills update
```

## See what changed

[What's new](https://besci-skills.vercel.app/whats-new/) lists every new and changed skill with its version. The [RSS feed](https://besci-skills.vercel.app/feed.xml) sends the same list to a feed reader or a Slack channel. Each skill's page on the library site shows its current version.
