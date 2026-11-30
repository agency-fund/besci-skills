# Docs site

The docs for the Behavioral Science Skills Library, built with [Starlight](https://starlight.astro.build) and the [Nova theme](https://starlight-theme-nova.pages.dev). It deploys as its own Vercel project at https://besci-skills-docs.vercel.app. The skill catalog stays on the library site, built by `scripts/build_site.py`.

## Edit a page

Every page is a Markdown file under `src/content/docs/`. The file's path is its address:

| File | Address |
|---|---|
| `getting-started.mdx` | `/getting-started/` |
| `install/claude-code.md` | `/install/claude-code/` |
| `use/cite.md` | `/use/cite/` |

Each file starts with a short header:

```md
---
title: Claude Code
description: One sentence for search results and link previews.
---
```

## Add a page

1. Create the Markdown file in the folder of the section it belongs to.
2. Add its path, without the extension, to `sidebar` in `astro.config.mjs`, where you want it to appear. For example, `'use/my-new-page'`.

A page that isn't listed in `sidebar` still builds but doesn't appear in the menu.

## Screenshots

Put images in `src/assets/`. In a plain `.md` page, use ordinary Markdown:

```md
![What the image shows](../../../assets/install/claude-2-add-menu.webp)
```

To draw yellow rings around buttons, name the file `.mdx` and use the `Screenshot` component. `install/claude-desktop.mdx` shows how. Each ring is `[left, top, width, height]` in percent of the image.

Starlight also has ready-made pieces such as numbered steps, cards, and callouts (`:::note`, `:::caution`). See [its components page](https://starlight.astro.build/components/using-components/).

## Preview

Needs Node 24 (`nvm use 24`).

```sh
cd docs-site
npm ci          # once
npm run dev     # opens a live preview at http://localhost:4321
npm run build   # what CI and Vercel run
```
