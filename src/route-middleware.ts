import { execFileSync } from 'node:child_process';
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';

const banner =
  'Community-maintained. Not run by the Servarr team. The Servarr team\'s wiki is <a href="https://wiki.servarr.com/">wiki.servarr.com</a>.';

// Starlight reads dates only for pages in src/content/docs. A commit that changes just the
// markdown syntax of the pages says "Keep-Page-Dates" in its message and does not count.
function lastUpdated(file: string) {
  const args = ['log', '-1', '--format=%cI', '--invert-grep', '--grep=^Keep-Page-Dates', '--', file];
  const date = execFileSync('git', args, { encoding: 'utf8' }).trim();
  return date ? new Date(date) : undefined;
}

export const onRequest = defineRouteMiddleware(({ locals }) => {
  const route = locals.starlightRoute;
  route.entry.data.banner ??= { content: banner };
  if (route.id !== '404') route.lastUpdated = lastUpdated(route.entry.filePath);
});
