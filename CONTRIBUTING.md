# Contributing to servarr-wiki-mkdocs

## Fixes land here first

Open every correction as a pull request in this repository. This site is community-maintained and is not run by the Servarr team.

Offer a page correction to [Servarr/Wiki](https://github.com/Servarr/Wiki) too, so that readers of wiki.servarr.com get it. The fix here does not wait for the upstream review.

This repository takes:

- Page corrections and new pages in `docs/`
- MkDocs / theme / navigation changes
- WikiJS → MkDocs conversion fixes (`scripts/wikijs_to_mkdocs.py`)
- Sync scripting and CI / deploy (GitHub Pages, Cloudflare Pages)

## Development setup

- Run `pre-commit install` once per clone; it installs the commit and push hooks.
- Commit-stage hooks run the same lint, format, and check hooks CI runs, so a local commit fails the way CI would.
- Pre-push also runs `mkdocs build`, the same build CI runs before deploy.
- Run everything with `pre-commit run --all-files --hook-stage pre-push`.

1. Install Python 3.10+ and pip
2. `make install` (creates `.venv/`, installs `requirements.txt`)
3. `make serve` — starts the local dev server
4. Open <http://localhost:8000> in your browser

Or run the underlying commands directly:

```bash
pip install -r requirements.txt
mkdocs serve
```

## Writing documentation

- Source pages live in `docs/`. Edit them directly.
- Check a fact against the app or its source code before you change it, and say in the pull request how you checked.
- Describe the apps by name. Never word a page so that this site looks like it belongs to the Servarr team.
- Use [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) syntax.
- Admonitions use `!!! type` syntax (not WikiJS `{.is-*}` blockquotes).
- Tabs use `=== "Tab Title"` syntax.
- Icons use `:fontawesome-solid-icon-name:` syntax.
- Keep the headings on the `system` pages: the apps link to `/<app>/system/#<heading>`. When you rename one, put `<div id="old-heading"></div>` above it.

## Syncing upstream

```bash
git fetch upstream master
bash scripts/sync_upstream_wiki.sh upstream/master
mkdocs build
```

The script merges the upstream changes since `scripts/upstream-ref` into `docs/` and keeps the corrections made here. Resolve any conflict markers, then commit `docs/` and `scripts/upstream-ref` together.

## Building

```bash
mkdocs build
```

Strict mode is on in `mkdocs.yml`: a link to a missing page, image, or heading fails the build. Fix the link or its target. Never lower the `validation` levels to pass.

The converter has tests:

```bash
python3 -m unittest discover tests
```

## Issues and pull requests

Issue forms live under [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/):

| Template | Use when |
|----------|----------|
| Content bug | Incorrect / outdated / missing wiki text |
| Site / tooling bug | MkDocs, conversion, CI, Cloudflare |
| Feature / content request | New pages or tooling features |
| Upstream sync request | Ask for a Servarr/Wiki pull |

PRs use [`.github/pull_request_template.md`](.github/pull_request_template.md). Prefer small, focused diffs. Content syncs should note the upstream SHA.

## Cloudflare Pages deployment

Skeleton files:

- [`wrangler.toml`](wrangler.toml) — project name `servarr-wiki-mkdocs`, output `site/`
- [`.github/workflows/cloudflare-pages.yml`](.github/workflows/cloudflare-pages.yml) — build always; deploy gated
- [`cloudflare/README.md`](cloudflare/README.md) — short pointer + local smoke test

### 1. Create the Pages project

1. Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → **Direct Upload** (or connect later via Wrangler).
2. Project name must match `wrangler.toml`: `servarr-wiki-mkdocs`.
3. Optional: attach a custom domain under the project **Custom domains** tab.

Or from a machine with Wrangler:

```bash
npx --yes wrangler@4 pages project create servarr-wiki-mkdocs --production-branch=main
```

### 2. Create an API token

1. Cloudflare Dashboard → **My Profile** → **API Tokens** → **Create Token**.
2. Use the **Edit Cloudflare Workers** template (includes Pages), or a custom token with:
   - Account — Cloudflare Pages — Edit
   - Account — Account Settings — Read (if required by your plan/UI)
3. Scope the token to the target account.

### 3. Add GitHub secrets and the deploy gate

In the GitHub repo → **Settings** → **Secrets and variables** → **Actions**:

| Kind | Name | Value |
|------|------|--------|
| Secret | `CLOUDFLARE_API_TOKEN` | Token from step 2 |
| Secret | `CLOUDFLARE_ACCOUNT_ID` | Account ID (Workers & Pages overview / right sidebar) |
| Variable | `CF_PAGES_DEPLOY` | `true` to enable the deploy job |

Until `CF_PAGES_DEPLOY=true`, the workflow **builds** on push/PR but does **not** publish.

### 4. First deploy

- Push to `main`, or run **Actions → Cloudflare Pages → Run workflow**.
- Confirm the deployment in the Cloudflare Pages project **Deployments** tab.
- Update `site_url` in [`mkdocs.yml`](mkdocs.yml) if the production hostname is not GitHub Pages.

### 5. Local dry-run

```bash
pip install -r requirements.txt
mkdocs build
export CLOUDFLARE_API_TOKEN=...
export CLOUDFLARE_ACCOUNT_ID=...
npx --yes wrangler@4 pages deploy site --project-name=servarr-wiki-mkdocs
```

### Notes

- Build output directory is always `site/` (`mkdocs build`).
- GitHub Pages (`.github/workflows/gh-pages.yml`) is the primary production deploy and needs no secrets; Cloudflare is an optional second target, left disabled until you set `CF_PAGES_DEPLOY=true`.
- Do not commit API tokens. Rotate any token that was pasted into a shell history or chat log.

## Self-hosting a fork

No secrets required for the default path:

1. Fork the repo, keep `gh-pages.yml` enabled (Settings → Actions).
2. Settings → Pages → source = `gh-pages` branch.
3. Push to `main` — the workflow builds and publishes automatically.

For fully offline hosting instead of GitHub Pages: `make install && make build`, then serve `site/` with any static file server (nginx, Caddy, `python -m http.server`). Cloudflare Pages is available too (see above) but isn't required for self-hosting.

## History audit

Before this repo went public, a full email-PII and secrets audit ran across every branch, tag, and release (`git log --all`, blob-content grep, `gitleaks detect --log-opts="--all"`) — commit metadata, file content, and history all came back clean. See [issue #1](https://github.com/bakerboy448/servarr-wiki-mkdocs/issues/1) for the follow-up content/tooling backlog the audit also surfaced.
