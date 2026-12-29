# servarr-wiki-mkdocs

Community-maintained documentation for Lidarr, Prowlarr, Radarr, Readarr, and Sonarr, published at <https://servarrwiki.bakerflix.xyz/>.

**This site is not run by the Servarr team.** Their wiki is [wiki.servarr.com](https://wiki.servarr.com), and every page here carries a banner that says so.

The pages started as a copy of [Servarr/Wiki](https://github.com/Servarr/Wiki), converted from Wiki.js markdown to [Starlight](https://starlight.astro.build/). Corrections land in this repository first and are also offered to Servarr/Wiki.

> **Upstream sync:** Servarr/Wiki `65d6a9a8` (2026-12-28), plus the open corrections in [Servarr/Wiki#492](https://github.com/Servarr/Wiki/pull/492) at `5fd7a6af`

## Quick start

```bash
npm ci
npm run dev
```

Open <http://localhost:4321>.

```bash
npm run build
npm run check-links
```

Static output is written to `site/`.

## Syncing from Servarr/Wiki

```bash
git remote add upstream https://github.com/Servarr/Wiki.git   # once
git fetch upstream master
bash scripts/sync_upstream_wiki.sh upstream/master
```

This converts the upstream changes since the commit in `scripts/upstream-ref` with `scripts/wikijs_to_starlight.py` and merges them into `docs/`. Corrections made here are kept. Commit your work first, because the script needs a clean `docs/`. A page that both sides changed gets normal Git conflict markers.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Fix page content here first, then offer the same fix to [Servarr/Wiki](https://github.com/Servarr/Wiki).

Issue and PR templates live under [`.github/`](.github/). Use **Content bug** vs **Site / tooling bug** so maintainers can route work correctly.

## Deployment

| Target | Status | Notes |
|--------|--------|-------|
| GitHub Pages | Primary, active | `.github/workflows/gh-pages.yml` deploys `main` on every push; `pr-preview.yml` deploys PR previews to `pr-preview/pr-N/` |
| Cloudflare Pages | Optional, gated | `wrangler.toml` + `.github/workflows/cloudflare-pages.yml`; off by default |

GitHub Pages needs no secrets beyond the default `GITHUB_TOKEN`, so a fork needs no extra secret to host the site. Set `site` in `astro.config.mjs` and `cname` in `gh-pages.yml` to your own address. Cloudflare is opt-in, gated behind repository secrets/`CF_PAGES_DEPLOY`. Setup steps: [CONTRIBUTING.md § Cloudflare Pages deployment](CONTRIBUTING.md#cloudflare-pages-deployment).

## License

Build tooling and repository configuration are MIT — see [LICENSE](LICENSE). Wiki page content is derived from Servarr/Wiki.

## Development

- Run `pre-commit install` once per clone; it installs the commit and push hooks.
- Commit-stage hooks run the same lint, format, and check hooks CI runs, so a local commit fails the way CI would.
- Pre-push also builds the site and checks its links, as CI does before deploy.
- Run everything with `pre-commit run --all-files --hook-stage pre-push`.
