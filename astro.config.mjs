import { copyFileSync, globSync, rmSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { satteri } from '@astrojs/markdown-satteri';
import sitemap from '@astrojs/sitemap';
import starlight from '@astrojs/starlight';
import { defineConfig } from 'astro/config';
import starlightImageZoom from 'starlight-image-zoom';
import { wikiMarkdown } from './src/markdown.mjs';

// A pull request preview is served under a sub-path.
const base = process.env.BASE_PATH || '/';

/** The page of an app, then every page in its folder. */
const app = (label, slug) => ({
  label,
  collapsed: true,
  items: [slug, { autogenerate: { directory: `docs/${slug}`, collapsed: true } }],
});

export default defineConfig({
  site: 'https://servarrwiki.bakerflix.xyz',
  base,
  outDir: './site',
  // docs/ holds the pages and the images and scripts that they link to. The images
  // and scripts are served as they are.
  publicDir: './docs',
  markdown: {
    processor: satteri({
      features: { headingAttributes: true, smartPunctuation: false },
      mdastPlugins: [wikiMarkdown(base)],
    }),
  },
  integrations: [
    starlight({
      title: 'Community Wiki for Servarr Apps',
      description:
        'Community-maintained documentation for Lidarr, Prowlarr, Radarr, Readarr, and Sonarr. Not run by the Servarr team.',
      logo: { src: './docs/images/export/servarr_dark_icon_135.png', alt: '' },
      favicon: '/images/export/servarr_dark_favicon.ico',
      social: [
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/bakerboy448/servarr-wiki-mkdocs',
        },
      ],
      editLink: { baseUrl: 'https://github.com/bakerboy448/servarr-wiki-mkdocs/edit/main/' },
      // The pages use level 1 headings for their sections.
      tableOfContents: { minHeadingLevel: 1, maxHeadingLevel: 3 },
      markdown: { processedDirs: ['./docs'] },
      expressiveCode: {
        // Keep a first line such as "# /etc/systemd/system/x.service" in the code.
        frames: { extractFileNameFromCode: false },
        shiki: {
          langAlias: {
            none: 'txt',
            JSON: 'json',
            SQL: 'sql',
            XML: 'xml',
            apache2: 'apache',
            dotnet: 'csharp',
            postgres: 'sql',
          },
        },
      },
      customCss: ['./src/custom.css'],
      routeMiddleware: './src/route-middleware.ts',
      head: [
        {
          // Dark until the reader picks another theme.
          tag: 'script',
          content:
            "try { if (localStorage.getItem('starlight-theme') === null) localStorage.setItem('starlight-theme', 'dark'); } catch {}",
        },
      ],
      plugins: [starlightImageZoom()],
      sidebar: [
        { label: 'Home', link: '/' },
        app('Sonarr', 'sonarr'),
        app('Radarr', 'radarr'),
        app('Lidarr', 'lidarr'),
        app('Readarr', 'readarr'),
        app('Prowlarr', 'prowlarr'),
        {
          label: 'Shared guides',
          items: [
            'servarr/troubleshooting',
            'definitions',
            'useful-tools',
            'permissions-and-networking',
            'docker-guide',
            'docker-arm-synology',
            'synology-packages',
            'install-script',
            'vpn',
            'donate',
            'bug-report',
          ],
        },
      ],
    }),
    sitemap({ filter: (page) => !page.includes('/en/') }),
    {
      name: 'clean-output',
      hooks: {
        'astro:build:done': ({ dir }) => {
          const site = fileURLToPath(dir);
          for (const file of globSync('**/*.md', { cwd: site })) rmSync(site + file);
          // The address of the sitemap before the move to Starlight.
          copyFileSync(`${site}sitemap-index.xml`, `${site}sitemap.xml`);
        },
      },
    },
  ],
});
