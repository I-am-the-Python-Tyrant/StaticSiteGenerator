import unittest
from enum import Enum
from splitnode import *
from textnode import *
from markdown import *
from main import *

class TestMainFunctions(unittest.TestCase):
    def test_extract_title_basic(self):
        """Tests extracting a simple h1 header."""
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_strips_whitespace(self):
        """Tests stripping extra leading and trailing spaces around the title."""
        self.assertEqual(extract_title("#    Spaced Title   "), "Spaced Title")

    def test_extract_title_multiline_document(self):
        """Tests finding the h1 header when other lines and subheadings precede it."""
        md = """
Some intro text.

## Subheading first

# Main Document Title

Paragraph content below.
"""
        self.assertEqual(extract_title(md), "Main Document Title")

    def test_extract_title_ignores_h2_and_h3(self):
        """Ensures ## or ### headers are not mistaken for an h1 header."""
        md = "## Not an h1\n### Also not an h1"
        with self.assertRaises(Exception):
            extract_title(md)

    def test_extract_title_no_header_raises(self):
        """Tests that an exception is raised when no h1 header exists."""
        md = "Just a regular paragraph\nwith multiple lines."
        with self.assertRaises(Exception):
            extract_title(md)

    def test_extract_title_empty_string_raises(self):
        """Tests that an empty string raises an exception."""
        with self.assertRaises(Exception):
            extract_title("")


if __name__ == "__main__":
    unittest.main()