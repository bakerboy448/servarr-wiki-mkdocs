import { globSync } from 'node:fs';

/** Sidebar links from "page: label" pairs. The pages are relative to the folder. */
const links = (folder, pages) =>
  Object.entries(pages).map(([page, label]) => ({ label, slug: `${folder}${page}` }));

const group = (label, items) => ({ label, collapsed: true, items });

const PLATFORMS = {
  windows: 'Windows',
  linux: 'Linux',
  macos: 'macOS',
  freebsd: 'FreeBSD',
  docker: 'Docker',
};

/** The pages of one app: set it up, use it (in the order of the app's own menu), fix it, extend it. */
const app = (label, slug, { install = {}, start = {}, use, help, advanced }) =>
  group(label, [
    { label: 'Overview', slug },
    group('Installation', [
      { label: 'Choose a platform', slug: `${slug}/installation` },
      ...links(`${slug}/installation/`, { ...PLATFORMS, ...install, 'reverse-proxy': 'Reverse proxy' }),
    ]),
    ...links(`${slug}/`, { 'quick-start-guide': 'Quick start', ...start, ...use, faq: 'FAQ', ...help }),
    group(
      'Advanced',
      links(`${slug}/`, {
        ...advanced,
        'custom-scripts': 'Custom scripts',
        'environment-variables': 'Environment variables',
        'postgres-setup': 'PostgreSQL',
        'appdata-directory': 'AppData folder',
        supported: 'Supported services',
        contributing: 'Contributing',
      }),
    ),
  ]);

export const sidebar = [
  { label: 'Home', link: '/' },
  app('Sonarr', 'sonarr', {
    install: { synology: 'Synology', 'multiple-instances': 'Multiple instances' },
    use: {
      library: 'Library',
      calendar: 'Calendar',
      activity: 'Activity',
      wanted: 'Wanted',
      settings: 'Settings',
      system: 'System',
    },
    help: {
      'faq-v4': 'FAQ for v4',
      'faq-v5': 'FAQ for v5',
      troubleshooting: 'Troubleshooting',
      'tips-and-tricks': 'Tips and tricks',
    },
    advanced: { 'xem-guide': 'TheXEM mapping' },
  }),
  app('Radarr', 'radarr', {
    install: { 'multiple-instances': 'Multiple instances' },
    use: {
      library: 'Library',
      calendar: 'Calendar',
      activity: 'Activity',
      settings: 'Settings',
      system: 'System',
    },
    help: { troubleshooting: 'Troubleshooting', 'tips-and-tricks': 'Tips and tricks' },
  }),
  app('Lidarr', 'lidarr', {
    start: {
      concepts: 'Concepts',
      'importing-existing-library': 'Import an existing library',
    },
    use: {
      library: 'Library',
      calendar: 'Calendar',
      activity: 'Activity',
      wanted: 'Wanted',
      settings: 'Settings',
      system: 'System',
    },
    help: {
      troubleshooting: 'Troubleshooting',
      'import-troubleshooting': 'Import troubleshooting',
      'metadata-troubleshooting': 'Metadata troubleshooting',
      'tips-and-tricks': 'Tips and tricks',
    },
    advanced: {
      'naming-guide': 'File naming',
      'lidarr-tag-reference': 'Audio tags',
      'beets-integration': 'beets',
      plugins: 'Plugins',
      'plugins-install': 'Install plugins',
      'community-guide': 'Community guide',
    },
  }),
  app('Prowlarr', 'prowlarr', {
    use: {
      indexers: 'Indexers',
      'supported-indexers': 'Supported indexers',
      search: 'Search',
      history: 'History',
      settings: 'Settings',
      system: 'System',
    },
    help: { troubleshooting: 'Troubleshooting' },
    advanced: { 'cardigann-yml-definition': 'Cardigann definitions' },
  }),
  group(
    'Shared guides',
    links('', {
      'docker-guide': 'Docker',
      'permissions-and-networking': 'Permissions and networking',
      vpn: 'VPN',
      'servarr/troubleshooting': 'Logs for each app',
      'useful-tools': 'Useful tools',
      'install-script': 'Linux install script',
      'synology-packages': 'Synology packages',
      'docker-arm-synology': 'Docker on ARM Synology',
      definitions: 'Indexer flags',
      'bug-report': 'Report a bug',
      donate: 'Donate',
    }),
  ),
];

// A page that is not in the sidebar can only be found by search, so stop the build.
const slugs = (items) => items.flatMap((item) => (item.items ? slugs(item.items) : (item.slug ?? 'index')));
const listed = new Set(slugs(sidebar));
const missing = globSync('**/*.md', { cwd: new URL('../docs/', import.meta.url) })
  .map((file) => file.replaceAll('\\', '/').replace(/\.md$/, ''))
  .filter((slug) => !listed.has(slug));
if (missing.length) throw new Error(`Add these pages to src/sidebar.mjs: ${missing.join(', ')}`);
