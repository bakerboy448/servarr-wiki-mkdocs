# servarr-wiki-mkdocs

This repository holds a community-maintained wiki for Sonarr, Radarr, Lidarr, and Prowlarr.

- **This site:** <https://servarrwiki.bakerflix.xyz/>
- **The Servarr team's wiki:** <https://wiki.servarr.com/>

**The Servarr team does not run this site.** Every page says so at the top.

## How it differs from the Servarr team's wiki

The pages come from [Servarr/Wiki](https://github.com/Servarr/Wiki), which is written for Wiki.js. A script converts them for [Astro Starlight](https://starlight.astro.build/), which builds this site.

- Corrections go live here first. They are then offered to Servarr/Wiki.
- The front page, the sidebar, and the layout are this site's own.
- The pages for Readarr, which is retired, are not here.

The pages include every change in Servarr/Wiki up to commit `b9f13210` (2026-12-29). They also hold the corrections from two pull requests that were still open there on that date:

- [Servarr/Wiki#492](https://github.com/Servarr/Wiki/pull/492) at `2c46dd6c`: pages checked against the source code of the apps
- [Servarr/Wiki#496](https://github.com/Servarr/Wiki/pull/496) at `26ec32b4`: how Sonarr and Radarr handle `Retry-After` from an indexer

## Run it on your computer

You need Node.js 22.23.4 or newer, and Python 3.10 or newer for the scripts.

```bash
npm ci
npm run dev
```

Open <http://localhost:4321>. To build the site into `site/` and check its links, run:

```bash
npm run build
npm run check-links
```

## Get changes from Servarr/Wiki

Commit your work first: the script stops when `docs/` has changes.

```bash
git remote add upstream https://github.com/Servarr/Wiki.git   # once
git fetch upstream master
bash scripts/sync_upstream_wiki.sh upstream/master
```

The script converts what changed since the commit in `scripts/upstream-ref` and merges it into `docs/`. It keeps the corrections made here. When both sides changed the same lines, it leaves Git conflict markers for you to resolve. Update the commit in this file as well.

## Contribute

Open a pull request here. The pages are in `docs/`, and the edit button on each page opens its file. [CONTRIBUTING.md](CONTRIBUTING.md) explains how to write pages, run the checks, and host a fork.

## Where it is published

| What | Where |
|------|-------|
| A push to `main` | GitHub Pages, at <https://servarrwiki.bakerflix.xyz/> |
| A pull request | A preview at `https://servarrwiki.bakerflix.xyz/pr-preview/pr-<number>/` |

There is also a workflow for Cloudflare Pages. It builds the site but does not publish it.

## License

The build tools and settings are under the MIT license in [LICENSE](LICENSE). The text of the pages comes from Servarr/Wiki.
