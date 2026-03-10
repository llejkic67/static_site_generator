import unittest
from gencontent import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title_basic(self):
        markdown = "# My Title"
        self.assertEqual(extract_title(markdown), "My Title")

    def test_extract_title_with_paragraph_after(self):
        markdown = "# My Title\nThis is a paragraph."
        self.assertEqual(extract_title(markdown), "My Title")

    def test_extract_title_not_first_line(self):
        markdown = "Some intro text\n## Not this one\n# Real Title\nMore text"
        self.assertEqual(extract_title(markdown), "Real Title")

    def test_extract_title_strips_extra_spaces(self):
        markdown = "#    My Title    "
        self.assertEqual(extract_title(markdown), "My Title")

    def test_extract_title_ignores_h2(self):
        markdown = "## Subtitle\n### Another\n# Real Title"
        self.assertEqual(extract_title(markdown), "Real Title")

    def test_extract_title_raises_when_missing(self):
        markdown = "This is text\n## Subtitle\nNo h1 here"
        with self.assertRaises(Exception):
            extract_title(markdown)

    def test_extract_title_empty_markdown(self):
        markdown = ""
        with self.assertRaises(Exception):
            extract_title(markdown)

    def test_extract_title_only_hash_no_space(self):
        markdown = "#Title\n## Subtitle"
        with self.assertRaises(Exception):
            extract_title(markdown)

    def test_extract_title_multiple_h1_uses_first(self):
        markdown = "# First Title\nSome text\n# Second Title"
        self.assertEqual(extract_title(markdown), "First Title")


if __name__ == "__main__":
    unittest.main()