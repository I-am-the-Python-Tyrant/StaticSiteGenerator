import unittest
from textnode import *
from splitnode import *
from markdown import *

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
        
    def test_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)
             
    def test_url_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD, None)
        node2 = TextNode("This is a text node", TextType.ITALIC, "https://www.boot.dev")
        self.assertNotEqual(node, node2)
    
    def test_url_none(self):
        node = TextNode("This is a text node", TextType.ITALIC, None)
        node2 = TextNode("This is a text node", TextType.ITALIC, None)
        self.assertEqual(node, node2)
        
    def test_text_different(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node with more text", TextType.BOLD)
        self.assertNotEqual(node, node2)
        
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
        
    def test_bold(self):
        node = TextNode("This is a text node with Bold text", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node with Bold text")

    def test_italics(self):
        node = TextNode("This is a text node written in italics", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node written in italics")
        
    def test_code(self):
        node = TextNode("This is a code node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code node")
        
    def test_link(self):
        node = TextNode("This is a link text node", TextType.LINK, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link text node")
        self.assertEqual(html_node.props, {"href": "https://www.boot.dev"})
        
    def test_image(self):
        node = TextNode("This is alt text", TextType.IMAGE, "https://www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "https://www.boot.dev", "alt": "This is alt text"},)



class TestMarkdown(unittest.TestCase):

    def test_markdown_to_blocks_standard(self):
        """Tests splitting a basic markdown document into distinct blocks."""
        md = """
# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words.

* This is the first list item
* This is a second list item
"""
        blocks = markdown_to_blocks(md)
        expected = [
            "# This is a heading",
            "This is a paragraph of text. It has some **bold** and _italic_ words.",
            "* This is the first list item\n* This is a second list item",
        ]
        self.assertEqual(blocks, expected)

    def test_markdown_to_blocks_excessive_newlines(self):
        """Tests that multiple consecutive blank lines do not produce empty block elements."""
        md = """
This is block one.




This is block two.
"""
        blocks = markdown_to_blocks(md)
        expected = [
            "This is block one.",
            "This is block two.",
        ]
        self.assertEqual(blocks, expected)

    def test_markdown_to_blocks_strips_leading_trailing_whitespace(self):
        """Tests that leading and trailing newlines/spaces around blocks are stripped."""
        md = "\n\n  # Heading with padding  \n\n\nParagraph text.\n\n"
        blocks = markdown_to_blocks(md)
        expected = [
            "# Heading with padding",
            "Paragraph text.",
        ]
        self.assertEqual(blocks, expected)

    

    def test_markdown_to_blocks_empty_input(self):
        """Tests that empty or whitespace-only strings return an empty list."""
        self.assertEqual(markdown_to_blocks(""), [])
        self.assertEqual(markdown_to_blocks("   \n\n  \n "), [])
        
        
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
        blocks,
        [
            "This is **bolded** paragraph",
            "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
            "- This is a list\n- with items",
        ],
        )
    
    def test_heading_valid(self):
        self.assertEqual(block_to_block_type("# Heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### Heading 6"), BlockType.HEADING)

    def test_heading_invalid(self):
        # Missing space after #
        self.assertEqual(block_to_block_type("#Heading"), BlockType.PARAGRAPH)
        # More than 6 # characters
        self.assertEqual(block_to_block_type("####### Heading 7"), BlockType.PARAGRAPH)

    def test_code_block(self):
        code = "```\ndef main():\n    print('hello')\n```"
        self.assertEqual(block_to_block_type(code), BlockType.CODE)

    def test_quote_block_valid(self):
        quote = "> Line 1\n> Line 2\n>Line 3 without space"
        self.assertEqual(block_to_block_type(quote), BlockType.QUOTE)

    def test_quote_block_invalid(self):
        # Line 2 missing >
        quote = "> Line 1\nLine 2 without quote"
        self.assertEqual(block_to_block_type(quote), BlockType.PARAGRAPH)

    def test_unordered_list_valid(self):
        ul = "- Item 1\n- Item 2\n- Item 3"
        self.assertEqual(block_to_block_type(ul), BlockType.UNORDERED_LIST)

    def test_unordered_list_invalid(self):
        # Line 2 missing space after hyphen
        ul = "- Item 1\n-Item 2"
        self.assertEqual(block_to_block_type(ul), BlockType.PARAGRAPH)

    def test_ordered_list_valid(self):
        ol = "1. First item\n2. Second item\n3. Third item"
        self.assertEqual(block_to_block_type(ol), BlockType.ORDERED_LIST)

    def test_ordered_list_invalid_sequence(self):
        # Starts at 2 instead of 1
        ol_bad_start = "2. First item\n3. Second item"
        self.assertEqual(block_to_block_type(ol_bad_start), BlockType.PARAGRAPH)

        # Skips a number (1 -> 3)
        ol_skipped = "1. First item\n3. Third item"
        self.assertEqual(block_to_block_type(ol_skipped), BlockType.PARAGRAPH)

    def test_paragraphOne(self):
        text = "Just a standard paragraph with no special markdown symbols."
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
    
    
    def test_paragraph(self):
        md = """
This is **bolded** paragraph
text in a p
tag here
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p></div>",
        )

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_lists(self):
        md = """
- This is a list
- with items
- and _more_ items

1. This is an `ordered` list
2. with items
3. and more items

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is a list</li><li>with items</li><li>and <i>more</i> items</li></ul><ol><li>This is an <code>ordered</code> list</li><li>with items</li><li>and more items</li></ol></div>",
        )

    def test_headings(self):
        md = """
# this is an h1

this is paragraph text

## this is an h2
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>this is an h1</h1><p>this is paragraph text</p><h2>this is an h2</h2></div>",
        )

    def test_blockquote(self):
        md = """
> This is a
> blockquote block

this is paragraph text

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a blockquote block</blockquote><p>this is paragraph text</p></div>",
        )
    def test_code(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )



if __name__ == "__main__":
    unittest.main()