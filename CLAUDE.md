> Global rules: ~/.claude/CLAUDE.md

## Overview

Community-maintained wiki for the Servarr apps (lidarr, prowlarr, radarr, sonarr), not run by the Servarr team. Corrections land here first and are also offered to Servarr/Wiki. Never word anything so that the site looks official. Built with Astro Starlight.

## Key Files / Layout

- `astro.config.mjs`: site settings
- `src/`: `sidebar.mjs` (sidebar order and labels), `markdown.mjs` (links between `.md` files, heading levels, icon links, rows of links, link subtitles, inline images), `route-middleware.ts` (banner, page dates, previous and next links), `pages/en/` (redirects for wiki.servarr.com `/en/` links), `custom.css`. Font Awesome comes from npm and is loaded in `astro.config.mjs`
- `docs/`: pages by app, and the images and scripts that they link to
- `scripts/sync_upstream_wiki.sh`: merges Servarr/Wiki changes since `scripts/upstream-ref` into `docs/` and keeps local corrections
- `scripts/wikijs_to_starlight.py`: Wiki.js to Starlight converter; tests in `tests/`
- `scripts/check_links.py`: fails on a link to a missing page, file, or heading
- `.github/workflows/`: gh-pages.yml (publishes `main`), pr-preview.yml, pre-commit.yml, cloudflare-pages.yml (off), prowlarr-ci.yml (off)

## Build / Run / Deploy

- **Install:** `npm ci`
- **Serve locally:** `npm run dev` (`http://localhost:4321`)
- **Build:** `npm run build && npm run check-links` (output in `site/`)
- **Deploy:** a push to `main` publishes the live site. A pull request gets a preview under `/pr-preview/pr-N/`.

## Gotchas

- The apps link to headings here, so keep every heading id. Put `<div id="old-heading"></div>` above a renamed heading.
- Put a `Keep-Page-Dates` line in the message of a commit that changes only markdown syntax.
- The build stops when a page is missing from `src/sidebar.mjs`.
- Astro keeps rendered pages in `node_modules/.astro/data-store.json`. Delete that file after a change in `src/markdown.mjs`, or the local build shows old output.
