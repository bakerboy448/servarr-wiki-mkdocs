#!/usr/bin/env bash
# Merge Servarr/Wiki changes into docs/, converted from Wiki.js to Starlight.
#
# Usage: sync_upstream_wiki.sh [ref]     (default: upstream/master)
#
# Corrections land in docs/ first, so this is a three-way merge, not a copy:
#   base   = the last synced upstream commit (scripts/upstream-ref), converted
#   theirs = the requested upstream ref, converted
#   ours   = docs/ at HEAD
#
# Both conversions run in temporary worktrees. docs/ changes only in the last step.
set -euo pipefail

cd "$(dirname "$0")/.."
ROOT="$PWD"
NEW_REF="$(git rev-parse --verify "${1:-upstream/master}^{commit}")"
BASE_REF="$(cat scripts/upstream-ref)"

if [[ -n "$(git status --porcelain -- docs)" ]]; then
  echo "ERROR: commit or remove your changes in docs/ first" >&2
  exit 1
fi

WORK="$(mktemp -d)"
cleanup() {
  local tree
  for tree in site-base site-new upstream-base upstream-new; do
    if [[ -d "$WORK/$tree" ]]; then
      git -C "$ROOT" worktree remove --force "$WORK/$tree"
    fi
  done
}
trap cleanup EXIT

# convert_ref <upstream commit> <base|new> <converter>
# Replace docs/ in a temporary worktree of this repository with the converted commit.
convert_ref() {
  local ref="$1" src="$WORK/upstream-$2" site="$WORK/site-$2" converter="$3"
  local docs="$site/docs"
  local file rel dest added

  git worktree add -q --detach "$src" "$ref"
  git worktree add -q --detach "$site" HEAD
  git -C "$site" rm -r -q --ignore-unmatch docs
  if [[ "$2" == new ]]; then
    cp "$ROOT/.markdownlint.json" "$site/"
  fi

  # Wiki.js saves page edits made since 2026-12-17 under en/ and serves them at the
  # address of the root page. Merge each one into its root page; a plain copy would
  # drop edits that were made to the root file. home.md is left out because
  # docs/index.md is this site's own page.
  while IFS= read -r file; do
    rel="${file#en/}"
    case "$rel" in home.md | readarr.md | readarr/*) continue ;; esac
    if [[ -f "$src/$rel" ]]; then
      added="$(git log --diff-filter=A --format=%H "$ref" -- "$file" | tail -1)"
      git show "$added^:$rel" >"$WORK/en-base"
      if ! git merge-file -q -p "$src/$rel" "$WORK/en-base" "$src/$file" >/dev/null; then
        echo "WARNING: $file and $rel changed the same lines. Review them in docs/$rel:" \
          "the en/ text is used there, because Wiki.js serves it" >&2
      fi
      git merge-file -q --theirs "$src/$rel" "$WORK/en-base" "$src/$file"
    else
      mkdir -p "$(dirname "$src/$rel")"
      cp "$src/$file" "$src/$rel"
    fi
  done < <(git ls-tree -r --name-only "$ref" -- en)

  while IFS= read -r -d '' file; do
    rel="${file#"$src/"}"
    case "$rel" in
      .git | .git/* | .github/* | .vscode/* | scripts/* | en/* | README.md | CONTRIBUTING.md) continue ;;
      readarr.md | readarr/* | assets/readarr/*) continue ;; # retired app, not on this site
      home.md) dest="$docs/index.md" ;;
      *.md | */* | dbrecover.gif) dest="$docs/$rel" ;;
      *) continue ;; # repository settings
    esac
    mkdir -p "$(dirname "$dest")"
    if [[ "$rel" == *.md ]]; then
      python3 "$converter" "$file" --source-rel "${dest#"$docs/"}" -o "$dest"
    else
      cp -p "$file" "$dest"
    fi
  done < <(find "$src" -type f -print0)

  # Pages are committed in the form this hook leaves, so both sides need it too.
  (
    cd "$site"
    find docs -name '*.md' -print0 \
      | xargs -0 pre-commit run markdownlint --files >/dev/null || true
  )
}

# snapshot <base|new> <parent> <message>: print a commit that holds the converted docs/.
snapshot() {
  git -C "$WORK/site-$1" add -A docs
  git commit-tree "$(git -C "$WORK/site-$1" write-tree)" -p "$2" -m "$3"
}

# The base uses the committed converter and lint rules. To apply a change in them to every page,
# run this script for the ref in scripts/upstream-ref before you commit the change.
git show HEAD:scripts/wikijs_to_starlight.py >"$WORK/base_converter.py"
echo "==> Converting base ${BASE_REF}"
convert_ref "$BASE_REF" base "$WORK/base_converter.py"
base="$(snapshot base HEAD "sync base")"
echo "==> Converting ${NEW_REF}"
convert_ref "$NEW_REF" new "$ROOT/scripts/wikijs_to_starlight.py"
leaks="$(rg -n --glob '*.md' \
  '\{\.(is-|links-list|tabset)|<i class="fa|^(published|dateCreated|editor):' \
  "$WORK/site-new/docs" || true)"
if [[ -n "$leaks" ]]; then
  echo "$leaks" >&2
  echo "ERROR: Wiki.js markers remain after conversion" >&2
  exit 1
fi
theirs="$(snapshot new "$base" "docs(sync): Servarr/Wiki ${NEW_REF}")"

echo "$NEW_REF" >scripts/upstream-ref
if [[ "$(git rev-parse "$base^{tree}")" == "$(git rev-parse "$theirs^{tree}")" ]]; then
  echo "==> No page changes since ${BASE_REF}"
elif git cherry-pick --no-commit "$theirs"; then
  echo "==> Merged ${NEW_REF}. Review docs/, then commit it with scripts/upstream-ref"
else
  echo "==> Merged ${NEW_REF} with conflicts. Resolve them in docs/, then commit" >&2
  exit 1
fi
