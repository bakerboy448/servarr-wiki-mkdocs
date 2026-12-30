"""Tests for scripts/wikijs_to_starlight.py. Run: python3 -m unittest discover tests"""

import sys
import unittest
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from wikijs_to_starlight import convert_file  # noqa: E402


def convert(text: str, source_rel: str = "sonarr/page.md") -> str:
    return convert_file(text, PurePosixPath(source_rel))


class FrontmatterTest(unittest.TestCase):
    def test_multiline_yaml_values_are_kept(self):
        out = convert(
            "---\ntitle: T\ndescription: >-\n  one\n  two\npublished: true\n"
            "tags:\n  - a\n  - b\neditor: markdown\n---\n\nBody\n"
        )
        self.assertEqual(
            out,
            "---\ntitle: T\ndescription: >-\n  one\n  two\n"
            "tags:\n  - a\n  - b\n---\n\nBody\n",
        )

    def test_empty_description_is_dropped(self):
        """Starlight accepts only text there."""
        self.assertEqual(
            convert("---\ntitle: T\ndescription:\n---\n\nBody\n"), "---\ntitle: T\n---\n\nBody\n"
        )

    def test_page_without_frontmatter_gets_its_first_heading_as_title(self):
        self.assertEqual(
            convert("# My Page\n\nBody\n"),
            '---\ntitle: "My Page"\n---\n<div id="my-page"></div>\n\nBody\n',
        )

    def test_csv_tags_become_a_list(self):
        out = convert("---\ntitle: T\ntags: a, b\n---\n\nBody\n")
        self.assertEqual(out, "---\ntitle: T\ntags:\n  - a\n  - b\n---\n\nBody\n")


class HeadingAnchorTest(unittest.TestCase):
    """Heading ids must match the ones wiki.servarr.com serves, because the apps link to them."""

    def test_unique_heading_needs_no_id(self):
        self.assertEqual(convert("## Invalid API Key\n"), "## Invalid API Key\n")

    def test_repeated_heading_gets_a_dash_suffix(self):
        self.assertEqual(
            convert("## Tags\n\n## Tags\n\n## Tags\n"),
            "## Tags\n\n## Tags {#tags-1}\n\n## Tags {#tags-2}\n",
        )

    def test_id_is_written_when_starlight_would_make_another(self):
        self.assertEqual(
            convert("## A & B\n"), '<div id="a--b"></div>\n\n## A & B {#a-b}\n'
        )

    def test_underscore_is_dropped_and_the_old_id_stays_reachable(self):
        self.assertEqual(
            convert("## re_replace\n"),
            '<div id="re_replace"></div>\n\n## re_replace {#rereplace}\n',
        )

    def test_heading_that_starts_with_an_image(self):
        self.assertEqual(
            convert("## ![x](a.svg) Full mapping\n"),
            '<div id="-full-mapping"></div>\n\n## ![x](a.svg) Full mapping {#full-mapping}\n',
        )

    def test_tabs_become_headings(self):
        self.assertEqual(
            convert("## {.tabset}\n\n### Usenet\n\nA\n\n### BitTorrent\n\nB\n"),
            "## Usenet\n\nA\n\n## BitTorrent\n\nB\n",
        )
        self.assertEqual(convert("## Protocols {.tabset}\n\n### Usenet\n"), "## Protocols\n\n### Usenet\n")

    def test_heading_that_repeats_the_page_title_is_dropped(self):
        self.assertEqual(
            convert("---\ntitle: My Page\n---\n\n# My Page\n\n# Other\n"),
            '---\ntitle: My Page\n---\n\n<div id="my-page"></div>\n\n# Other\n',
        )

    def test_old_dash_run_and_100_character_ids_stay_reachable(self):
        self.assertEqual(
            convert("## nzb360 - App\n"),
            '<div id="nzb360---app"></div>\n\n## nzb360 - App {#nzb360-app}\n',
        )
        title = "a" * 99 + " bcd"
        self.assertEqual(
            convert(f"## {title}\n"),
            f'<div id="{"a" * 99}-"></div>\n\n## {title}\n',
        )

    def test_anchor_line_under_heading_moves_above_it(self):
        self.assertEqual(
            convert("## One\n\n{#other}\n\nText\n"),
            '<div id="other"></div>\n\n## One\n\nText\n',
        )

    def test_anchor_line_that_repeats_the_heading_id_is_dropped(self):
        self.assertEqual(convert("## One\n\n{#one}\n\nText\n"), "## One\n\nText\n")

    def test_anchor_line_above_a_list(self):
        self.assertEqual(
            convert("- a\n  {#b}\n  - c\n"), '- a\n    <div id="b"></div>\n\n    - c\n'
        )

    def test_list_item_anchor(self):
        self.assertEqual(
            convert("- Webhook {#webhook}\n"), '- <span id="webhook"></span>Webhook\n'
        )

    def test_table_cell_anchor_is_kept_once(self):
        self.assertEqual(
            convert("| a |\n|---|\n|A {#newznab}|\n|B{#newznab}|\n|[C](x){#c}|\n"),
            '| a |\n|---|\n|<span id="newznab"></span>A|\n|B|\n|<span id="c"></span>[C](x)|\n',
        )

    def test_code_is_left_alone(self):
        text = "```bash\n# Tags\n# Tags\n- a\n  - b\n{#x}\n```\n"
        self.assertEqual(convert(text), text)


class InlineTest(unittest.TestCase):
    def test_escaped_ampersand(self):
        self.assertEqual(convert("A \\& B\n"), "A & B\n")

    def test_escaped_pipe_in_table_code_is_kept(self):
        text = "| a |\n|---|\n| `x\\|y` and `<z>` |\n"
        self.assertEqual(convert(text), text)

    def test_icons(self):
        icon = '<i class="fas fa-book"></i>'
        self.assertEqual(convert(f"- [{icon}&emsp; Docs](https://a.b)\n"), f"- [{icon} Docs](https://a.b)\n")
        self.assertEqual(
            convert(f"- [{icon}&emsp;Docs *More*](https://a.b)\n"), f"- [{icon} Docs *More*](https://a.b)\n"
        )
        self.assertEqual(convert(f"- [Docs *{icon}*](https://a.b)\n"), f"- [Docs {icon}](https://a.b)\n")
        self.assertEqual(
            convert('[<i class="fab fa-apple" style="font-size: 3em;"></i>](https://a.b)\n'),
            '[<i class="fab fa-apple"></i> macOS](https://a.b)\n',
        )
        self.assertEqual(convert("| :x: |\n"), "| ❌ |\n")


class ContentsListTest(unittest.TestCase):
    """Starlight lists the headings beside each page."""

    def test_section_is_dropped(self):
        for heading in ("# Table of Contents", "## Contents", "# Table Of Contents {#toc}"):
            self.assertEqual(
                convert(f"Intro\n\n{heading}\n\n- [A](#a)\n  - [B *x*](#b)\n\n# A\n\n## B\n"),
                "Intro\n\n# A\n\n## B\n",
            )

    def test_text_under_the_heading_is_kept(self):
        self.assertEqual(
            convert("Intro\n\n# Table of Contents\n\n> Text\n{.is-info}\n\n# A\n"),
            "Intro\n\n:::note\nText\n:::\n\n# A\n",
        )

    def test_long_list_without_a_heading_is_dropped(self):
        items = "".join(f"- [{n}](#{n})\n" for n in range(5))
        self.assertEqual(convert(f"{items}\n# A\n"), "# A\n")

    def test_list_that_belongs_to_the_text_is_kept(self):
        items = "".join(f"- [{n}](#{n})\n" for n in range(5))
        for text in (f"The changes:\n\n{items}", "- [A](#a)\n- [B](#b)\n", f"{items}- [C](c.md)\n"):
            self.assertEqual(convert(text), text)

    def test_code_is_left_alone(self):
        text = "```md\n# Contents\n\n- [A](#a)\n```\n"
        self.assertEqual(convert(text), text)


class CalloutTest(unittest.TestCase):
    def test_each_type(self):
        for kind, aside in (
            ("info", "note"),
            ("warning", "caution"),
            ("danger", "danger"),
            ("success", "tip"),
            ("whisparr", "note"),
        ):
            self.assertEqual(
                convert(f"> Text\n{{.is-{kind}}}\n"), f":::{aside}\nText\n:::\n"
            )

    def test_label_that_the_title_covers_is_dropped(self):
        for kind, text, body in (
            ("info", "Note: Text", "Text"),
            ("info", "**Note:** `x` is", "`x` is"),
            ("info", "**Note**: these", "These"),
            ("warning", "WARNING: a\n> Note: b", "A\nNote: b"),
            ("danger", "Note: text", "Text"),
            ("danger", "**Warning: You may not.** Text", "**You may not.** Text"),
        ):
            aside = {"info": "note", "warning": "caution"}.get(kind, kind)
            self.assertEqual(convert(f"> {text}\n{{.is-{kind}}}\n"), f":::{aside}\n{body}\n:::\n")

    def test_label_that_says_more_than_the_title_is_kept(self):
        for text in ("Warning: a", "Tip: a", "Note that a", "Notes: a", "**Important**: a"):
            self.assertEqual(convert(f"> {text}\n{{.is-info}}\n"), f":::note\n{text}\n:::\n")

    def test_escaped_bullets_become_a_list(self):
        self.assertEqual(
            convert("> Text\n> \\* a\n> \\* b\n> More\n{.is-info}\n"),
            ":::note\nText\n\n- a\n- b\n\nMore\n:::\n",
        )

    def test_footnote_with_one_asterisk_is_kept(self):
        self.assertEqual(convert("> \\* a\n{.is-info}\n"), ":::note\n\\* a\n:::\n")

    def test_callout_in_a_list_stays_in_the_list(self):
        self.assertEqual(
            convert("- a\n  > Text\n  {.is-info}\n- b\n"),
            "- a\n    :::note\n    Text\n    :::\n- b\n",
        )


class ListTest(unittest.TestCase):
    """docs/ indents list content by four spaces per level."""

    def test_nested_content_is_indented_by_four(self):
        self.assertEqual(
            convert("1. a\n   - b\n     - c\n\n   text\n\n   ```sh\n   x\n     y\n   ```\n\n2. d\n"),
            "1. a\n    - b\n        - c\n\n    text\n\n    ```sh\n    x\n      y\n    ```\n\n2. d\n",
        )

    def test_four_space_source_is_unchanged(self):
        text = "- a\n    - b\n        - c\n- d\n"
        self.assertEqual(convert(text), text)

    def test_list_after_paragraph_gets_a_blank_line(self):
        self.assertEqual(convert("Text:\n- a\n- b\n"), "Text:\n\n- a\n- b\n")

    def test_list_in_callout(self):
        self.assertEqual(
            convert("> Text:\n> - a\n>   - b\n{.is-info}\n"),
            ":::note\nText:\n\n- a\n    - b\n:::\n",
        )

    def test_tab_indented_content_stays_in_the_list(self):
        self.assertEqual(
            convert("1. a\n\n\t![x](b.png)\n\n1. c\n"),
            "1. a\n\n    ![x](b.png)\n\n1. c\n",
        )

    def test_tab_indented_code_block_stays_in_the_list(self):
        self.assertEqual(
            convert("1. a\n\n\t```sql\n\tx\n\t```\n\n1. c\n"),
            "1. a\n\n    ```sql\n    x\n    ```\n\n1. c\n",
        )

    def test_code_block_as_list_item_becomes_item_content(self):
        self.assertEqual(
            convert("1. a\n   - ```bash\n     x\n     ```\n   - ```bash\n     y\n     ```\n"),
            "1. a\n\n    ```bash\n    x\n    ```\n\n    ```bash\n    y\n    ```\n",
        )

    def test_callout_marker_after_a_nested_list_makes_no_empty_callout(self):
        self.assertEqual(
            convert("- a\n  - b\n  {.is-warning}\n- c\n"), "- a\n    - b\n- c\n"
        )

    def test_links_list_marker_is_dropped(self):
        self.assertEqual(convert("- a\n- b\n{.links-list}\n"), "- a\n- b\n")
        self.assertEqual(convert("- a\n- b\n{.grid-list}\n"), "- a\n- b\n")


if __name__ == "__main__":
    unittest.main()
