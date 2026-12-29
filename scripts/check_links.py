#!/usr/bin/env python3
"""Fail when a page in the built site links to a page, file, or heading that does not exist.

Usage: check_links.py <site folder> [base path, for example /wiki/]
"""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, file: Path) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.urls: set[str] = set()
        self.feed(file.read_text(encoding="utf-8"))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name == "id" and value:
                self.ids.add(value)
            elif name in ("href", "src") and value:
                self.urls.add(value)


def main() -> int:
    root = Path(sys.argv[1])
    base = "/" + (sys.argv[2] if len(sys.argv) > 2 else "").strip("/")
    base = base.rstrip("/") + "/"
    pages = {file: Page(file) for file in sorted(root.rglob("*.html"))}
    checked = 0
    broken: list[str] = []
    for file, page in pages.items():
        address = base + file.relative_to(root).as_posix().removesuffix("index.html")
        for url in sorted(page.urls):
            target = urlsplit(urljoin(address, url))
            if target.scheme or target.netloc:
                continue
            checked += 1
            path = unquote(target.path)
            found = root / path.removeprefix(base)
            if found.is_dir():
                found /= "index.html"
            fragment = unquote(target.fragment)
            if not path.startswith(base) or not found.is_file():
                broken.append(f"{address}: {url} does not exist")
            elif fragment and found in pages and fragment not in pages[found].ids:
                broken.append(f"{address}: {url} has no such heading")
    print(*broken, sep="\n", end="\n" if broken else "")
    print(f"{len(pages)} pages, {checked} internal links, {len(broken)} broken")
    return 1 if broken or not checked else 0


if __name__ == "__main__":
    raise SystemExit(main())
