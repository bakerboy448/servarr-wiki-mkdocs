# servarr-wiki-mkdocs

MkDocs Material build of the [Servarr Wiki](https://github.com/Servarr/Wiki) (Lidarr, Radarr, Readarr, Sonarr, Whisparr, Prowlarr).

This is an unofficial preview. The official wiki is [wiki.servarr.com](https://wiki.servarr.com). Every page carries a banner that says so, and `robots.txt` and a robots meta tag keep the preview out of search engines.

Upstream WikiJS markdown is converted to MkDocs Material (admonitions, icons, relative links, tabsets) and published from this repository.

> **Upstream sync:** Servarr/Wiki `65d6a9a8` (2026-12-28), plus the open corrections in [Servarr/Wiki#492](https://github.com/Servarr/Wiki/pull/492) at `5fd7a6af`

## Quick start

```bash
pip install -r requirements.txt
mkdocs serve
```

Open <http://localhost:8000>.

```bash
mkdocs build
```

Static output is written to `site/`.

## Syncing from Servarr/Wiki

```bash
git remote add upstream https://github.com/Servarr/Wiki.git   # once
git fetch upstream master
bash scripts/sync_upstream_wiki.sh upstream/master
```

This refreshes `docs/` from upstream and runs `scripts/wikijs_to_mkdocs.py`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Prefer fixing content upstream in [Servarr/Wiki](https://github.com/Servarr/Wiki) when possible; this repo focuses on the MkDocs presentation layer and sync tooling.

Issue and PR templates live under [`.github/`](.github/). Use **Content bug** vs **Site / tooling bug** so maintainers can route work correctly.

## Deployment

| Target | Status | Notes |
|--------|--------|-------|
| GitHub Pages | Primary, active | `.github/workflows/gh-pages.yml` deploys `main` on every push; `pr-preview.yml` deploys PR previews to `pr-preview/pr-N/` |
| Cloudflare Pages | Optional, gated | `wrangler.toml` + `.github/workflows/cloudflare-pages.yml`; off by default |

GitHub Pages needs no secrets beyond the default `GITHUB_TOKEN`, so a fork needs no extra secret to host the site. Set `site_url` in `mkdocs.yml` to your own address. Cloudflare is opt-in, gated behind repository secrets/`CF_PAGES_DEPLOY`. Setup steps: [CONTRIBUTING.md § Cloudflare Pages deployment](CONTRIBUTING.md#cloudflare-pages-deployment).

## License

Build tooling and repository configuration are MIT — see [LICENSE](LICENSE). Wiki page content is mirrored from Servarr/Wiki.

## Development

- Run `pre-commit install` once per clone; it installs the commit and push hooks.
- Commit-stage hooks run the same lint, format, and check hooks CI runs, so a local commit fails the way CI would.
- Pre-push also runs `mkdocs build`, the same build CI runs before deploy.
- Run everything with `pre-commit run --all-files --hook-stage pre-push`.
