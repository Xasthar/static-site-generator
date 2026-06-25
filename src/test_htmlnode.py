import unittest

from htmlnode import *


class TestHTMLNode(unittest.TestCase):

    def test_props_eq(self):
        node = HTMLNode("p", "Lorem Ipsum?", [1, 2], {"href": "https://www.google.com", "target": "_blank"})
        html_str = node.props_to_html()
        self.assertEqual(html_str, ' href="https://www.google.com" target="_blank"')

    def test_props_none(self):
        node = HTMLNode("p", "Lorem Ipsum?", [1, 2])
        html_str = node.props_to_html()
        self.assertEqual(html_str, "")

    def test_props_empty(self):
        node = HTMLNode("p", "Lorem Ipsum?", [1, 2], {})
        html_str = node.props_to_html()
        self.assertEqual(html_str, "")

class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Hello, world?", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Hello, world?</a>')

    def test_leaf_to_html_h1(self):
        node = LeafNode("h1", "Hello, world!!!")
        self.assertEqual(node.to_html(), "<h1>Hello, world!!!</h1>")

class TestParentNode(unittest.TestCase):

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

    def test_to_html_nested_parents(self):
        child_node1 = LeafNode("h1", "child1")
        child_node2 = LeafNode("h2", "child2")
        parent_node2 = ParentNode("div", [child_node2])
        parent_node1 = ParentNode("div", [parent_node2, child_node1])
        self.assertEqual(parent_node1.to_html(), "<div><div><h2>child2</h2></div><h1>child1</h1></div>")

    def test_parent_missing_tag(self):
        child_node = LeafNode("p", "child")
        parent_node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()

    def test_parent_missing_child(self):
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_multiple_children(self):
        child_node1 = LeafNode("p", "child")
        child_node2 = LeafNode("span", "child2")
        child_node3 = LeafNode("p", "child3")
        parent_node = ParentNode("div", [child_node1, child_node2, child_node3])
        self.assertEqual(parent_node.to_html(), "<div><p>child</p><span>child2</span><p>child3</p></div>")

    def test_to_html_parent_with_props(self):
        child_node = LeafNode("p", "child")
        parent_node = ParentNode("div", [child_node], {"href": "https://www.google.com"})
        self.assertEqual(parent_node.to_html(), '<div href="https://www.google.com"><p>child</p></div>')

if __name__ == "__main__":
    unittest.main()