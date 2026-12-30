import { execFileSync } from 'node:child_process';
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { getCollection } from 'astro:content';

// Every page must say this, so that the site never looks like it is run by the Servarr team.
const banner =
  'Not run by the Servarr team. Their wiki is <a href="https://wiki.servarr.com/">wiki.servarr.com</a>.';

// Starlight reads dates only for pages in src/content/docs. A commit that changes just the
// markdown syntax of the pages says "Keep-Page-Dates" in its message and does not count.
function lastUpdated(file: string) {
  const args = ['log', '-1', '--format=%cI', '--invert-grep', '--grep=^Keep-Page-Dates', '--', file];
  const date = execFileSync('git', args, { encoding: 'utf8' }).trim();
  return date ? new Date(date) : undefined;
}

// The short sidebar labels, such as "FAQ", do not say which app a page is about.
const base = import.meta.env.BASE_URL.replace(/\/$/, '');
const titles = new Map(
  (await getCollection('docs')).map(({ id, data }) => [`${base}/${id === 'index' ? '' : `${id}/`}`, data.title]),
);

export const onRequest = defineRouteMiddleware(({ locals }) => {
  const route = locals.starlightRoute;
  route.entry.data.banner ??= { content: banner };
  for (const link of [route.pagination.prev, route.pagination.next]) {
    if (link) link.label = titles.get(link.href) ?? link.label;
  }
  if (route.id !== '404') route.lastUpdated = lastUpdated(route.entry.filePath);
});
