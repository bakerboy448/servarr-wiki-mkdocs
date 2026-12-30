#!/usr/bin/env python3
"""Convert WikiJS-flavored Servarr wiki markdown to Starlight markdown."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path, PurePosixPath

CALLOUT_TYPES = {
    "info": "note",
    "warning": "caution",
    "danger": "danger",
    "success": "tip",
}
# WikiJS authors occasionally hand-roll a one-off ".is-<word>" class outside the
# four standard callout kinds (e.g. ".is-whisparr"). Fall back to a plain "note"
# rather than leaving the raw {.is-*} marker unconverted in the output.
DEFAULT_CALLOUT_TYPE = "note"

# A label at the start of a callout goes when the title of the box says the same or more.
COVERED_LABELS = {
    "note": "note|info",
    "tip": "note|info|tip",
    "caution": "note|info|warning|caution",
    "danger": "note|info|warning|caution|danger",
}
ESCAPED_BULLET_RE = re.compile(r"^\\\* +")

# The platform icons on the installation pages are links without text, so each gets a name.
ICON_NAMES = {"apple": "macOS", "freebsd": "FreeBSD"}

FRONTMATTER_DROP = {"published", "date", "editor", "dateCreated"}
# Font Awesome draws these (astro.config.mjs). custom.css sets the size and the space after them.
ICON = r'<i\s+class="(?P<icon>fa[^"]*\bfa-(?P<name>[a-z0-9-]+))"[^>]*>\s*</i>'
ICON_LINK_RE = re.compile(rf"\[{ICON}\]\(", re.IGNORECASE)
ICON_SUBTITLE_RE = re.compile(rf"\*{ICON}\*", re.IGNORECASE)
ICON_RE = re.compile(rf"{ICON}(?:&emsp;)?\s*(?=[^\s\]])", re.IGNORECASE)
# Absolute wiki/internal links or image targets: ](/path) or ](/path#frag)
ABS_LINK_RE = re.compile(r"\]\((/(?!/)[^)]*)\)")
# Any ".is-<word>" class is treated as a callout marker, not just the four
# standard kinds — see DEFAULT_CALLOUT_TYPE above for the fallback rendering.
CALLOUT_MARKER_RE = re.compile(r"\{\.is-([a-zA-Z0-9_-]+)\}")
INLINE_CALLOUT_RE = re.compile(
    r"^(?P<indent>\s*)(?P<body>>?\s*.+?)\s*\{\.is-(?P<kind>[a-zA-Z0-9_-]+)\}\s*$"
)
STANDALONE_MARKER_RE = re.compile(
    r"^(?P<indent>\s*)\{\.is-(?P<kind>[a-zA-Z0-9_-]+)\}\s*$"
)
TABSET_RE = re.compile(r"(?ms)^## (?P<title>[^\n]*?)\s*\{\.tabset\}\s*?\n(?P<tabs>.*?)(?=^#{1,2} |\Z)")
TABSET_TOC_RE = re.compile(r"^\s*-\s*\[\{\.tabset\}\]\(#tabset\)\s*$")
EMPTY_TAGS_RE = re.compile(r"(?m)^tags:\s*$")
LIST_CLASS_RE = re.compile(r"(?m)(^[ >]*|&emsp;)?\{\.(?:links|grid)-list\}[ ]*(\n|$)")
FENCE_RE = re.compile(r"^[\s>]*(?:(?:[-*+]|\d+[.)])\s+)*(`{3,}|~{3,})")
LIST_ITEM_RE = re.compile(r"^(?P<indent> *)(?P<marker>[-*+]|\d{1,9}[.)])(?P<gap> +)(?=\S)")
HEADING_RE = re.compile(r"^#{1,6}\s+(?P<title>.+?)\s*$")
HEADING_ID_RE = re.compile(r"\s*\{#(?P<id>[^}\s]+)\}$")
ANCHOR_LINE_RE = re.compile(r"^(?P<indent>\s*)\{#(?P<id>[^}\s]+)\}\s*$")
LIST_ANCHOR_RE = re.compile(
    r"^(?P<head>\s*(?:[-*+]|\d+[.)])\s+)(?P<text>.+?)\s*\{#(?P<id>[^}\s]+)\}\s*$"
)
CELL_ANCHOR_RE = re.compile(r"\|(?P<text>(?:\\\||[^|{}])+?)\s*\{#(?P<id>[^}\s]+)\}(?=\s*\|)")
CONTENTS_HEADING_RE = re.compile(r"^#{1,6} (?:table of )?contents(?:\s*\{#[^}]*\})?\s*$", re.IGNORECASE)
CONTENTS_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[.*\]\(#[^)]*\)\s*$")
# A list of this many links into its own page is a table of contents, even without a heading.
MIN_CONTENTS_ITEMS = 5
# Wiki.js cuts heading ids at this length.
MAX_HEADING_ID = 100


def split_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    raw = text[4:end]
    body = text[end + 5 :]
    meta: dict[str, str] = {}
    key = ""
    for line in raw.splitlines():
        # Indented lines and list items continue the value of the key before them.
        if key and line.startswith((" ", "- ")):
            meta[key] += "\n" + line
            continue
        if not line.strip() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        meta[key] = value.strip()
    return meta, body


def render_frontmatter(meta: dict[str, str]) -> str:
    kept = {k: v for k, v in meta.items() if k not in FRONTMATTER_DROP}
    if not kept:
        return ""
    lines = ["---"]
    for key in ("title", "description", "tags"):
        if key not in kept:
            continue
        value = kept.pop(key)
        if key == "tags":
            # CSV ("a, b") or already YAML-ish / empty
            if value in ("", "[]", "~", "null"):
                continue
            if value.startswith("[") and value.endswith("]"):
                inner = value[1:-1].strip()
                items = [i.strip().strip("'\"") for i in inner.split(",") if i.strip()]
            elif value.startswith("\n"):
                items = [
                    i.strip()[2:].strip("'\" ") for i in value.splitlines() if i.strip()
                ]
            else:
                items = [i.strip().strip("'\"") for i in value.split(",") if i.strip()]
            if not items:
                continue
            lines.append("tags:")
            for item in items:
                lines.append(f"  - {item}")
        else:
            if value:
                lines.append(f"{key}: {value}")
    for key, value in kept.items():
        lines.append(f"{key}: {value}")
    lines.append("---")
    return "\n".join(lines).rstrip("\n") + "\n"


def tabs_to_headings(match: re.Match[str]) -> str:
    """Each tab is a "###" heading, so only the marker goes, and with it a heading without text."""
    if match.group("title"):
        return f"## {match.group('title')}\n{match.group('tabs')}"
    return match.group("tabs").lstrip("\n").replace("### ", "## ")


def convert_icons(text: str) -> str:
    def name(match: re.Match[str]) -> str:
        icon = match["name"].lower()
        return f'[<i class="{match["icon"]}"></i> {ICON_NAMES.get(icon, icon.capitalize())}]('

    text = ICON_LINK_RE.sub(name, text)
    text = ICON_SUBTITLE_RE.sub(r'<i class="\g<icon>"></i>', text)
    text = ICON_RE.sub(r'<i class="\g<icon>"></i> ', text)
    return text.replace(":white_check_mark:", "✅").replace(":x:", "❌")


def relative_target(source_rel: PurePosixPath, target: str) -> str:
    """Map WikiJS absolute path to a path relative to the source markdown file."""
    from os.path import relpath

    fragment = ""
    path = target
    if "#" in path:
        path, fragment = path.split("#", 1)
        fragment = "#" + fragment
    path = path.rstrip("/")
    if not path:
        return fragment or "."

    asset_exts = {
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".svg",
        ".ico",
        ".webp",
        ".sh",
        ".hash",
    }
    if path in ("/home", "/"):
        dest = "index.md"
    elif (
        path.startswith("/assets/")
        or path.startswith("/images/")
        or Path(path).suffix.lower() in asset_exts
    ):
        dest = path.lstrip("/")
    elif path.startswith("/servarr/") and Path(path).suffix:
        dest = path.lstrip("/")
    else:
        dest = path.lstrip("/") + ".md"

    start = source_rel.parent.as_posix()
    if start in ("", "."):
        start = "."
    return f"{relpath(dest, start)}{fragment}"


def convert_absolute_links(text: str, source_rel: PurePosixPath) -> str:
    def repl(match: re.Match[str]) -> str:
        target = match.group(1)
        # Leave anchors-only alone (should not match)
        return f"]({relative_target(source_rel, target)})"

    return ABS_LINK_RE.sub(repl, text)


class FenceTracker:
    """Tell whether each line, read in order, belongs to a fenced code block."""

    def __init__(self) -> None:
        self.fence = ""

    def is_code(self, line: str) -> bool:
        match = FENCE_RE.match(line)
        if self.fence:
            closing = line.strip(" >\t")
            if closing.startswith(self.fence) and not closing.strip(self.fence[0]):
                self.fence = ""
            return True
        if match:
            self.fence = match.group(1)
            return True
        return False


def normalize_lists(text: str) -> str:
    """Re-indent list content to four spaces per level, the one style that docs/ uses."""
    out: list[str] = []
    stack: list[tuple[int, int]] = []  # (marker column, content column) per level
    fence = FenceTracker()
    fence_shift = 0
    fence_tabs = False
    after_blank = True
    loose_text = False  # the line before is paragraph text outside an item's first line

    for line in text.splitlines():
        in_fence = bool(fence.fence)
        is_code = fence.is_code(line)
        if in_fence:
            if fence_tabs:
                code = line.lstrip("\t")
                line = "    " * (len(line) - len(code)) + code
            if fence_shift >= 0:
                out.append(" " * fence_shift + line if line.strip() else "")
            else:
                drop = min(-fence_shift, len(line) - len(line.lstrip(" ")))
                out.append(line[drop:])
            after_blank = loose_text = False
            continue
        if not line.strip():
            out.append("")
            after_blank, loose_text = True, False
            continue

        body = line.lstrip()
        if is_code:
            fence_tabs = line.startswith("\t")
        line = line[: len(line) - len(body)].expandtabs(4) + body
        column = len(line) - len(body)
        item = LIST_ITEM_RE.match(line)
        starts_block = bool(item) or is_code or body[0] in "#>|<{"
        if after_blank or starts_block:
            while stack and column < stack[-1][1]:
                stack.pop()
        base = stack[-1][1] if stack else 0
        extra = max(column - base, 0)
        if extra < 4:
            extra = 0
        else:
            item = None  # indented code
        indent = 4 * len(stack) + extra
        if item and is_code:
            # Write "- ```" as content of the item above it.
            if not after_blank:
                out.append("")
            fence_shift = indent - item.end()
            out.append(" " * indent + line[item.end() :])
            after_blank = loose_text = False
            continue
        if item:
            first = item.group("marker") in ("1.", "1)") or not item.group(
                "marker"
            )[0].isdigit()
            if loose_text and first:
                out.append("")
            gap = len(item.group("gap"))
            width = len(item.group("marker")) + (gap if gap <= 4 else 1)
            stack.append((column, column + width))
            loose_text = False
        else:
            loose_text = not starts_block and (after_blank or loose_text or not stack)
        fence_shift = indent - column
        out.append(" " * indent + line[column:])
        after_blank = False
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def drop_contents_lists(text: str) -> str:
    """Drop a table of contents written by hand: Starlight shows one beside every page.

    Without a heading, a list goes only when all of it is a table of contents and no
    sentence with a colon introduces it.
    """
    lines = text.split("\n")
    out: list[str] = []
    fence = FenceTracker()
    at = 0
    while at < len(lines):
        if fence.is_code(lines[at]):
            out.append(lines[at])
            at += 1
            continue
        has_heading = bool(CONTENTS_HEADING_RE.match(lines[at]))
        end = at + has_heading
        while has_heading and end < len(lines) and not lines[end].strip():
            end += 1
        first = end
        while end < len(lines) and CONTENTS_ITEM_RE.match(lines[end]):
            end += 1
        before = next((line for line in reversed(out) if line.strip()), "")
        whole_list = (not out or not out[-1].strip()) and (end == len(lines) or not lines[end].strip())
        if not has_heading and not (
            end - first >= MIN_CONTENTS_ITEMS and whole_list and not before.endswith(":")
        ):
            out.append(lines[at])
            at += 1
            continue
        while end < len(lines) and not lines[end].strip():
            end += 1
        at = end
    return "\n".join(out)


def heading_text(title: str) -> str:
    """Return the visible text of a heading."""
    title = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", title)
    title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
    return re.sub(r"<[^>]+>|&[a-z]+;", "", title).rstrip()


def convert_anchors(text: str) -> str:
    """Keep every anchor that wiki.servarr.com serves, because the apps link to them.

    An explicit id goes on a heading only when it differs from the Starlight one.
    Other addresses of a heading become empty elements above it: the uncollapsed
    "a---b" form that older Wiki.js versions and the apps use, the form that is cut
    at 100 characters, and {#id} lines under the heading.
    """
    out: list[str] = []
    seen: dict[str, int] = {}
    fence = FenceTracker()
    heading_at: int | None = None
    heading_ids: set[str] = set()
    cell_ids: set[str] = set()

    for line in text.splitlines():
        if fence.is_code(line):
            out.append(line)
            heading_at = None
            continue

        line = line.replace("\\&", "&")
        anchor = ANCHOR_LINE_RE.match(line)
        if anchor:
            new_id = anchor.group("id")
            element = f'<div id="{new_id}"></div>'
            if heading_at is None:
                # Markdown that follows an HTML line without a blank line is not converted.
                out.extend([anchor.group("indent") + element, ""])
                continue
            if new_id not in heading_ids:
                heading_ids.add(new_id)
                out[heading_at:heading_at] = [element, ""]
                heading_at += 2
            # Leave one blank line where the anchor line was.
            while out[-1] == "":
                out.pop()
            continue

        if line.startswith("|"):
            # The indexer table repeats an id for each preset. Browsers use the first.
            def cell(match: re.Match[str]) -> str:
                new = match.group("id") not in cell_ids
                cell_ids.add(match.group("id"))
                element = f'<span id="{match.group("id")}"></span>' if new else ""
                return f"|{element}{match.group('text')}"

            line = CELL_ANCHOR_RE.sub(cell, line)

        list_anchor = LIST_ANCHOR_RE.match(line)
        if list_anchor:
            line = '{head}<span id="{id}"></span>{text}'.format(
                **list_anchor.groupdict()
            )

        heading = HEADING_RE.match(line)
        if not heading:
            if line.strip():
                heading_at = None
            out.append(line)
            continue

        title = heading.group("title")
        explicit = HEADING_ID_RE.search(title)
        plain = re.sub(r"[^\w\s-]", "", heading_text(HEADING_ID_RE.sub("", title)).lower())
        legacy = re.sub(r"\s", "-", plain)
        full = re.sub(r"[-\s]+", "-", plain.replace("_", "")).strip("-")
        count = seen.get(full, 0)
        seen[full] = count + 1
        heading_ids = {full} if not count else {f"{full}-{count}"}
        if explicit:
            heading_ids = {explicit.group("id")}
        elif count:
            line += f" {{#{full}-{count}}}"
        elif full != legacy:
            line += f" {{#{full}}}"
        if not explicit:
            suffix = f"-{count}" if count else ""
            for alias in (legacy + suffix, full[:MAX_HEADING_ID]):
                if alias and alias not in heading_ids and alias not in seen:
                    heading_ids.add(alias)
                    out.extend([f'<div id="{alias}"></div>', ""])
        heading_at = len(out)
        out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def indent_block(body: str, indent: str) -> str:
    lines = body.splitlines() or [""]
    out = []
    for line in lines:
        if line.strip() == "":
            out.append("")
        else:
            out.append(f"{indent}{line}")
    return "\n".join(out)


def tidy_callout(aside: str, body: str) -> str:
    """Drop a label that the title of the box covers, and make lists of literal "\\*" bullets."""
    label = re.match(
        rf"(?P<open>\**)(?:{COVERED_LABELS[aside]})(?P<close>\**):(?P<end>\**)\s*(?P<text>\S.*)",
        body,
        re.IGNORECASE | re.DOTALL,
    )
    if label:
        stars = "" if label["close"] or label["end"] else label["open"]
        text = label["text"]
        body = stars + text[0].upper() + text[1:]

    lines = body.split("\n")
    if sum(bool(ESCAPED_BULLET_RE.match(line)) for line in lines) < 2:
        return body  # one asterisk is a footnote
    out: list[str] = []
    for line in lines:
        bullet = ESCAPED_BULLET_RE.sub("- ", line)
        if out and out[-1] and out[-1].startswith("- ") != bullet.startswith("- "):
            out.append("")
        out.append(bullet)
    return "\n".join(out)


def render_aside(kind: str, body: str, indent: str) -> str:
    aside = CALLOUT_TYPES.get(kind, DEFAULT_CALLOUT_TYPE)
    body = tidy_callout(aside, body)
    return f"{indent}:::{aside}\n{indent_block(body, indent)}\n{indent}:::"


def strip_blockquote_prefix(line: str) -> str:
    # Preserve indent, remove single leading ">"
    m = re.match(r"^(\s*)>\s?(.*)$", line)
    if not m:
        return line
    return m.group(2)


def _strip_callout_marker(line: str) -> tuple[str, str | None]:
    match = CALLOUT_MARKER_RE.search(line)
    if not match:
        return line.rstrip(), None
    cleaned = CALLOUT_MARKER_RE.sub("", line).rstrip()
    return cleaned, match.group(1)


def _is_soft_wrap_continuation(line: str, indent: str) -> bool:
    """WikiJS often soft-wraps blockquotes without leading '>' on continuations."""
    if not line.startswith(indent):
        return False
    stripped = line[len(indent) :]
    if stripped == "" or stripped.startswith(">"):
        return False
    if STANDALONE_MARKER_RE.match(line):
        return True
    if stripped.startswith("#"):
        return False
    if stripped.startswith("```") or stripped.startswith("~~~"):
        return False
    if (
        stripped.startswith("- ")
        or stripped.startswith("* ")
        or re.match(r"^\d+\.\s", stripped)
    ):
        return False
    return True


def convert_callouts(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]

        bq = re.match(r"^(\s*)>(?:\s|$).*", line)
        if bq:
            indent = bq.group(1)
            block = [line]
            j = i + 1
            kind = None

            # Explicit additional '>' lines
            while j < len(lines) and re.match(
                rf"^{re.escape(indent)}>(?:\s|$).*", lines[j]
            ):
                block.append(lines[j])
                j += 1

            # Marker on following line
            if j < len(lines):
                sm = STANDALONE_MARKER_RE.match(lines[j])
                if sm and sm.group("indent") == indent:
                    kind = sm.group("kind")
                    j += 1

            # Soft-wrapped continuations until marker / blank / new block
            if kind is None:
                while j < len(lines) and _is_soft_wrap_continuation(lines[j], indent):
                    cont = lines[j]
                    sm = STANDALONE_MARKER_RE.match(cont)
                    if sm:
                        kind = sm.group("kind")
                        j += 1
                        break
                    cleaned, found = _strip_callout_marker(cont)
                    block.append(cleaned)
                    j += 1
                    if found:
                        kind = found
                        break
                    # Stop at blank (handled by _is_soft_wrap) — if no marker yet, keep going only while continuous

            # Marker trailing any collected blockquote line
            if kind is None:
                rebuilt = []
                for bl in block:
                    cleaned, found = _strip_callout_marker(bl)
                    rebuilt.append(cleaned)
                    if found:
                        kind = found
                block = rebuilt
            else:
                block = [_strip_callout_marker(bl)[0] for bl in block]

            if kind:
                body_lines = [strip_blockquote_prefix(bl) for bl in block]
                while body_lines and body_lines[-1].strip() == "":
                    body_lines.pop()
                body = normalize_lists("\n".join(body_lines).strip("\n"))
                out.append(render_aside(kind, body, indent))
                i = j
                continue

            out.extend(block)
            i = j
            continue

        # Non-blockquote line that still carries an inline callout marker
        im = INLINE_CALLOUT_RE.match(line)
        if im and im.group("body").strip() and not im.group("body").lstrip().startswith(">"):
            indent = im.group("indent")
            kind = im.group("kind")
            body = im.group("body").strip()
            out.append(render_aside(kind, body, indent))
            i += 1
            continue

        out.append(line)
        i += 1

    cleaned_lines = []
    for line in out:
        if STANDALONE_MARKER_RE.match(line):
            continue
        cleaned_lines.append(CALLOUT_MARKER_RE.sub("", line).rstrip())
    return "\n".join(cleaned_lines) + ("\n" if text.endswith("\n") else "")


def drop_repeated_title(body: str, title: str) -> str:
    """Starlight prints the page title. Keep only the address of a heading that repeats it."""
    fence = FenceTracker()
    lines = body.split("\n")
    for number, line in enumerate(lines):
        if fence.is_code(line) or not (heading := HEADING_RE.match(line)):
            continue
        text = heading.group("title")
        explicit = HEADING_ID_RE.search(text)
        if line.startswith("# ") and HEADING_ID_RE.sub("", text) == title:
            slug = explicit.group("id") if explicit else re.sub(r"[^\w-]", "", title.lower().replace(" ", "-"))
            lines[number] = f'<div id="{slug}"></div>'
        break
    return "\n".join(lines)


def normalize_whitespace(text: str) -> str:
    """Strip trailing whitespace and ensure a single trailing newline."""
    lines = [line.rstrip() for line in text.splitlines()]
    return "\n".join(lines).rstrip("\n") + "\n"


def convert_file(content: str, source_rel: PurePosixPath) -> str:
    meta, body = split_frontmatter(content)
    if meta is None and body.startswith("# "):
        # Starlight needs a title.
        meta = {"title": f'"{HEADING_ID_RE.sub("", body[2:].splitlines()[0].strip())}"'}
    # Drop TOC placeholder entries for tabsets
    body = "\n".join(ln for ln in body.split("\n") if not TABSET_TOC_RE.match(ln))
    body = LIST_CLASS_RE.sub("\n", body)
    body = drop_contents_lists(body)
    body = TABSET_RE.sub(tabs_to_headings, body)
    body = convert_icons(body)
    body = normalize_lists(body)
    body = convert_anchors(body)
    body = convert_callouts(body)
    body = convert_absolute_links(body, source_rel)
    # Normalize accidental leftover empty tags key lines in body
    body = EMPTY_TAGS_RE.sub("", body)
    if meta is None:
        return normalize_whitespace(body)
    body = drop_repeated_title(body, meta.get("title", "").strip("'\""))
    return normalize_whitespace(render_frontmatter(meta) + body)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="WikiJS markdown file or - for stdin")
    parser.add_argument(
        "--source-rel",
        required=True,
        help="Path of the file relative to docs/ (e.g. lidarr/faq.md or index.md)",
    )
    parser.add_argument(
        "-o", "--output", type=Path, help="Write to file instead of stdout"
    )
    args = parser.parse_args()

    if str(args.input) == "-":
        content = sys.stdin.read()
    else:
        content = args.input.read_text(encoding="utf-8")

    converted = convert_file(content, PurePosixPath(args.source_rel))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(converted, encoding="utf-8")
    else:
        sys.stdout.write(converted)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
