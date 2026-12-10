import unittest
#from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode, ParentNode
from markdown import *
class TestHTMLNode(unittest.TestCase):
    
    def test_props_to_html_one(self):
        proplist1 = {}
        proplist1["href"] = "https://www.google.com"
        proplist1["target"] = "_blank"
        node1 = HTMLNode("p", "Pootis McFlootis", None, proplist1)
        self.assertEqual(node1.props_to_html(), ' href="https://www.google.com" target="_blank"')
        
    def test_props_to_html_multiple_attributes(self):
        props = {
            "href": "https://www.google.com",
            "target": "_blank",
        }
        node = HTMLNode("a", "Click here", None, props)
        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_to_html_empty(self):
        node = HTMLNode("p", "Just text", None, {})
        self.assertEqual(node.props_to_html(), "")

    def test_props_to_html_none(self):
        node = HTMLNode("p", "Just text", None, None)
        self.assertEqual(node.props_to_html(), "")
        
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        
    def test_a_to_html_withprop(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')
        
    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")
        
    def test_parent_with_children_to_html_one(self):
        node = ParentNode("p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        
            )
        self.assertEqual(node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")
        
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
        
    def test_to_html_with_greatgrandchildren(self):
        great_grandchild_node = LeafNode("b", "great_grandchild")
        grandchild_node = ParentNode("b", [great_grandchild_node])
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b><b>great_grandchild</b></b></span></div>",
        )
        
    def test_props_on_parentnode(self):
        child_node = LeafNode("span", "Hello")
        parent_node = ParentNode("div", [child_node], {"class": "container", "id": "main"})
        self.assertEqual(parent_node.to_html(), '<div class="container" id="main"><span>Hello</span></div>')
        
    def test_parentnode_tag_none_error(self):
        child_node = LeafNode("span", "Hello")
        parent_node = ParentNode(None, [child_node], {"class": "container", "id": "main"})
        with self.assertRaises(ValueError):
            parent_node.to_html()
            
    def test_parentnode_nochildren(self):
        parent_node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent_node.to_html()
            
    #def test_parentnode_mixed_children(self):
    #    child_node = LeafNode("span", "Hello")
    #    node = ParentNode("p",
    #        [
    #            LeafNode("b", "Bold text"),
    #            LeafNode(None, "Normal text"),
    #            ParentNode("i", [child_node]),
    #            LeafNode(None, "Normal text"),
    #        ],
    #    
    #        )
            
        
        
if __name__ == "__main__":
    unittest.main()
        
        
        
        
        
#proplist1 = {}
    #proplist1["href"] = "https://www.google.com"
    #proplist1["target"] = "_blank"
    #proplist2 = {}
    #proplist2["href"] = "https://www.boot.dev"
    #proplist2["target"] = "_blank"
    