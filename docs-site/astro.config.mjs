// The docs site, built with Starlight and the Nova theme. Pages are Markdown files in
// src/content/docs/; the sidebar below sets their groups and order.
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightThemeNova from 'starlight-theme-nova';

export default defineConfig({
  site: 'https://besci-skills-docs.vercel.app',
  trailingSlash: 'always',
  // The docs open on Getting started. The old install overview now lives there too.
  redirects: {
    '/': '/getting-started/',
    '/install/': '/getting-started/#install-the-skills',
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
          label: 'Start here',
          items: ['getting-started', 'about'],
        },
        {
          label: 'Install',
          items: [
            'install/claude-code',
            'install/claude-desktop',
            'install/codex-app',
            'install/codex-cli',
            'install/other-tools',
            'update',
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
