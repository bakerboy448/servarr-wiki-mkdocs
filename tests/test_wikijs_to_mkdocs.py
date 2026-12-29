"""Tests for scripts/wikijs_to_mkdocs.py. Run: python3 -m unittest discover tests"""

import sys
import unittest
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from wikijs_to_mkdocs import convert_file  # noqa: E402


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

    def test_csv_tags_become_a_list(self):
        out = convert("---\ntitle: T\ntags: a, b\n---\n\nBody\n")
        self.assertEqual(out, "---\ntitle: T\ntags:\n  - a\n  - b\n---\n\nBody\n")


if __name__ == "__main__":
    unittest.main()
