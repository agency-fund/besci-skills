# Docs site

The install, update, contribute, and about pages for the Behavioral Science Skills Library, built with [Starlight](https://starlight.astro.build). It deploys as its own Vercel project at https://besci-skills-docs.vercel.app. The skill catalog stays on the main site, built by `scripts/build_site.py`.

## Edit a page

Every page is a Markdown file under `src/content/docs/`. The folder decides the sidebar group and the file name decides the address:

| File | Address |
|---|---|
| `install/claude-code.md` | `/install/claude-code/` |
| `update/codex.md` | `/update/codex/` |
| `about.mdx` | `/about/` |

Each file starts with a short header:

```md
---
title: Claude Code
description: One sentence for search results and link previews.
sidebar:
  order: 3
---
```

`sidebar.order` sets the position inside its group. To add a page, copy one next to it and change the header. To add a new group, make a folder and add it to `sidebar` in `astro.config.mjs`.

## Screenshots

Put images in `src/assets/`. In a plain `.md` page, use ordinary Markdown:

```md
![What the image shows](../../../assets/install/claude-2-add-menu.webp)
```

To draw yellow rings around buttons, name the file `.mdx` and use the `Screenshot` component. `install/claude-desktop.mdx` shows how. Each ring is `[left, top, width, height]` in percent of the image.

Starlight also has ready-made pieces such as numbered steps, tabs, cards, and callouts. See [its components page](https://starlight.astro.build/components/using-components/).

## Preview

Needs Node 24 (`nvm use 24`).

```sh
cd docs-site
npm ci          # once
npm run dev     # opens a live preview at http://localhost:4321
npm run build   # what CI and Vercel run
```
