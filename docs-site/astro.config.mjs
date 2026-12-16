// The docs site, built with Starlight and the Nova theme. Pages are Markdown files in
// src/content/docs/; the sidebar below sets their groups and order.
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightThemeNova from 'starlight-theme-nova';

export default defineConfig({
  site: 'https://docs.besci-skills.ai',
  trailingSlash: 'always',
  // The docs open on Getting started. The rest are old addresses, so links to them keep working.
  redirects: {
    '/': '/getting-started/',
    '/install/': '/getting-started/#install-the-skills',
    '/update/': '/getting-started/#install-the-skills',
    '/install/claude-desktop/': '/install/claude/',
    '/install/codex-app/': '/install/chatgpt/',
    '/install/codex-cli/': '/install/codex/',
  },
  integrations: [
    starlight({
      title: 'Behavioral Science Skills Docs',
      description: 'How to install, use, and contribute to the Behavioral Science Skills Library.',
      favicon: '/favicon.svg',
      logo: {
        light: './src/assets/logo-light.svg',
        dark: './src/assets/logo-dark.svg',
        alt: 'besci-skills',
        replacesTitle: true,
      },
      plugins: [starlightThemeNova()],
      routeMiddleware: './src/starlightRouteData.ts',
      customCss: ['./src/styles/custom.css'],
      social: [
        { icon: 'github', label: 'GitHub', href: 'https://github.com/agency-fund/besci-skills' },
      ],
      editLink: {
        baseUrl: 'https://github.com/agency-fund/besci-skills/edit/main/docs-site/',
      },
      lastUpdated: true,
      sidebar: [
        {
          label: 'Introduction',
          items: ['getting-started', 'about', 'about/team'],
        },
        {
          label: 'Installation',
          items: [
            'install/claude-code',
            'install/claude',
            'install/codex',
            'install/chatgpt',
            'install/antigravity',
            'install/gemini',
            'install/other-tools',
          ],
        },
        {
          label: 'Use the skills',
          items: ['use/how-skills-work', 'use/workflows', 'use/cite', 'use/privacy'],
        },
        {
          label: 'Contribute',
          items: [
            'contribute',
            'contribute/review',
            'contribute/rate',
            'contribute/propose',
            'contribute/write-a-skill',
            'contribute/add-a-workflow',
          ],
        },
        {
          label: 'For maintainers',
          collapsed: true,
          items: [
            'maintain/repository',
            'maintain/sites',
            'maintain/plugin',
            'maintain/expert-reviews',
            'maintain/governance',
          ],
        },
      ],
    }),
  ],
});
