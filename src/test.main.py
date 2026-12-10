import unittest
from main import extract_title

class TestMain(unittest.TestCase):
    def test_extract_title(self):
        markdown = "# My Title\n\nSome content"
        self.assertEqual(extract_title(markdown), "My Title")

    def test_extract_title_no_title(self):
        markdown = "No title here"
        with self.assertRaises(Exception):
            extract_title(markdown)

    def test_extract_title_with_whitespace(self):
        markdown = "#    My Title   \n\nSome content"
        self.assertEqual(extract_title(markdown), "My Title")

    def test_extract_title_h2(self):
        markdown = "## My Subtitle\n\nSome content"
        with self.assertRaises(Exception):
            extract_title(markdown)

    def test_extract_titlee_not_first_line(self):
        markdown = "Some content\n# My Title\nMore content"
        self.assertEqual(extract_title(markdown), "My Title")