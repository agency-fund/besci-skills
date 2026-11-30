// The docs site: install, update, contribute, and about pages, written in Markdown.
// Pages live in src/content/docs/. The sidebar below lists the groups; inside a group,
// pages appear in the order set by `sidebar.order` in each page's frontmatter.
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

const MAIN_SITE = 'https://besci-skills.vercel.app';

export default defineConfig({
  site: 'https://besci-skills-docs.vercel.app',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'Behavioral Science Skills Docs',
      description: 'How to install, update, and contribute to the Behavioral Science Skills Library.',
      favicon: '/favicon.svg',
      customCss: ['./src/styles/custom.css'],
      social: [
        { icon: 'github', label: 'GitHub', href: 'https://github.com/agency-fund/besci-skills' },
      ],
      editLink: {
        baseUrl: 'https://github.com/agency-fund/besci-skills/edit/main/docs-site/',
      },
      lastUpdated: true,
      sidebar: [
        { label: 'Skill library', link: MAIN_SITE, attrs: { target: '_self' } },
        { label: 'Install the skills', items: [{ autogenerate: { directory: 'install' } }] },
        { label: 'Update the skills', items: [{ autogenerate: { directory: 'update' } }] },
        { label: 'Contribute', items: [{ autogenerate: { directory: 'contribute' } }] },
        { label: 'About', slug: 'about' },
      ],
    }),
  ],
});
