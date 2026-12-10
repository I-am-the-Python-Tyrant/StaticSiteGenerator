import unittest
from enum import Enum
from splitnode import *
from textnode import *

class TestSplitNodesDelimiter(unittest.TestCase):

    def test_split_code_delimiter(self):
        """Tests splitting inline code using backticks (`)"""
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_bold_delimiter(self):
        """Tests splitting bold text using asterisks (*)"""
        node = TextNode("Hello *bold text* world", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "*", TextType.BOLD)
        expected = [
            TextNode("Hello ", TextType.TEXT),
            TextNode("bold text", TextType.BOLD),
            TextNode(" world", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_italic_delimiter(self):
        """Tests splitting italic text using underscores (_)"""
        node = TextNode("Some _italicized words_ here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        expected = [
            TextNode("Some ", TextType.TEXT),
            TextNode("italicized words", TextType.ITALIC),
            TextNode(" here", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_multiple_delimited_sections(self):
        """Tests splitting multiple instances of the same delimiter in a single node"""
        node = TextNode("A `first code` and `second code` snippet", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [
            TextNode("A ", TextType.TEXT),
            TextNode("first code", TextType.CODE),
            TextNode(" and ", TextType.TEXT),
            TextNode("second code", TextType.CODE),
            TextNode(" snippet", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_delimiter_at_start_and_end(self):
        """Tests delimited text occurring at the boundary of a string"""
        node = TextNode("`code at start` plain text `code at end`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [
            TextNode("code at start", TextType.CODE),
            TextNode(" plain text ", TextType.TEXT),
            TextNode("code at end", TextType.CODE),
        ]
        self.assertEqual(new_nodes, expected)

    def test_unmatched_delimiter_raises_error(self):
        """Tests that an missing closing delimiter raises a ValueError"""
        node = TextNode("An unclosed `code block in text", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "`", TextType.CODE)

    def test_ignore_non_text_nodes(self):
        """Tests that nodes with a type other than TEXT pass through unmodified"""
        node = TextNode("already code", TextType.CODE)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [TextNode("already code", TextType.CODE)]
        self.assertEqual(new_nodes, expected)
        
    def test_extract_markdown_images(self):
        matches = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)")
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
        
    def test_split_images(self):
        node = TextNode(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
        [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
        ],
        new_nodes,
        )
    
    def test_split_image_single(self):
        """Tests splitting a single image embedded within plain text."""
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) embedded.",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        expected = [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" embedded.", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_images_multiple(self):
        """Tests splitting multiple images in a single node."""
        node = TextNode(
            "Start ![img1](https://site.com/1.png) middle ![img2](https://site.com/2.png) end",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        expected = [
            TextNode("Start ", TextType.TEXT),
            TextNode("img1", TextType.IMAGE, "https://site.com/1.png"),
            TextNode(" middle ", TextType.TEXT),
            TextNode("img2", TextType.IMAGE, "https://site.com/2.png"),
            TextNode(" end", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_image_at_boundaries(self):
        """Tests an image positioned right at the start and end of the string."""
        node = TextNode(
            "![start](https://start.png)middle![end](https://end.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        expected = [
            TextNode("start", TextType.IMAGE, "https://start.png"),
            TextNode("middle", TextType.TEXT),
            TextNode("end", TextType.IMAGE, "https://end.png"),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_image_none_present(self):
        """Tests that text with no images returns the original node unchanged."""
        node = TextNode("Just plain text with no images.", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        expected = [TextNode("Just plain text with no images.", TextType.TEXT)]
        self.assertEqual(new_nodes, expected)

    # --- Tests for split_nodes_link ---

    def test_split_link_single(self):
        """Tests splitting a single markdown link embedded in text."""
        node = TextNode(
            "Check out [Boot.dev](https://www.boot.dev) for courses!",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        expected = [
            TextNode("Check out ", TextType.TEXT),
            TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" for courses!", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_links_multiple(self):
        """Tests splitting multiple links in a single text node."""
        node = TextNode(
            "[First](https://first.com) and [Second](https://second.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        expected = [
            TextNode("First", TextType.LINK, "https://first.com"),
            TextNode(" and ", TextType.TEXT),
            TextNode("Second", TextType.LINK, "https://second.com"),
        ]
        self.assertEqual(new_nodes, expected)

    def test_split_link_ignores_images(self):
        """Ensures that split_nodes_link ignores image syntax (![alt](url))."""
        node = TextNode(
            "Here is an ![image](https://img.com/a.png) and a [link](https://link.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        expected = [
            TextNode("Here is an ![image](https://img.com/a.png) and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://link.com"),
        ]
        self.assertEqual(new_nodes, expected)

    # --- Common Edge Case Tests ---

    def test_passthrough_non_text_nodes(self):
        """Ensures non-TEXT nodes pass through both functions unmodified."""
        code_node = TextNode("`[link](https://ignore.com)`", TextType.CODE)
        bold_node = TextNode("![image](https://ignore.com)", TextType.BOLD)

        self.assertEqual(split_nodes_link([code_node]), [code_node])
        self.assertEqual(split_nodes_image([bold_node]), [bold_node])

    def test_empty_list_input(self):
        """Tests handling of empty input lists."""
        self.assertEqual(split_nodes_link([]), [])
        self.assertEqual(split_nodes_image([]), [])
        
    def test_text_to_textnodesOne(self):
        text = 'This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)'
        #node = TextNode(text, TextType.text)
        test_nodes = [
        TextNode("This is ", TextType.TEXT),
        TextNode("text", TextType.BOLD),
        TextNode(" with an ", TextType.TEXT),
        TextNode("italic", TextType.ITALIC),
        TextNode(" word and a ", TextType.TEXT),
        TextNode("code block", TextType.CODE),
        TextNode(" and an ", TextType.TEXT),
        TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
        TextNode(" and a ", TextType.TEXT),
        TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertEqual(text_to_textnodes(text), test_nodes)
        
    def test_plain_text_only(self):
        """Tests that a string without inline Markdown returns a single TEXT node."""
        text = "Just plain text with no formatting at all."
        new_nodes = text_to_textnodes(text)
        expected = [TextNode("Just plain text with no formatting at all.", TextType.TEXT)]
        self.assertEqual(new_nodes, expected)

    def test_multiple_instances_same_type(self):
        """Tests multiple occurrences of the same syntax type (e.g., multiple bold sections)."""
        text = "**Bold 1** and **Bold 2** with _Italic 1_ and _Italic 2_"
        new_nodes = text_to_textnodes(text)
        expected = [
            TextNode("Bold 1", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("Bold 2", TextType.BOLD),
            TextNode(" with ", TextType.TEXT),
            TextNode("Italic 1", TextType.ITALIC),
            TextNode(" and ", TextType.TEXT),
            TextNode("Italic 2", TextType.ITALIC),
        ]
        self.assertEqual(new_nodes, expected)

    def test_markdown_at_boundaries(self):
        """Tests inline syntax occurring at the very start and very end of the input string."""
        text = "`start code` middle text [end link](https://boot.dev)"
        new_nodes = text_to_textnodes(text)
        expected = [
            TextNode("start code", TextType.CODE),
            TextNode(" middle text ", TextType.TEXT),
            TextNode("end link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertEqual(new_nodes, expected)

    def test_empty_string(self):
        """Tests that an empty string input produces no nodes."""
        text = ""
        new_nodes = text_to_textnodes(text)
        self.assertEqual(new_nodes, [])

if __name__ == "__main__":
    unittest.main()