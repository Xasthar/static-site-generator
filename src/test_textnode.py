import unittest

from textnode import *


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_no_eq(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("This is like a text node", TextType.CODE, url="https://www.areyoukidding.com")
        self.assertNotEqual(node, node2)

    def test_no_link(self):
        node = TextNode("Should be a link here", TextType.LINK, url=None)
        node2 = TextNode("Should be a link here", TextType.LINK, url="https://www.google.com")
        self.assertNotEqual(node, node2)

    def test_text_not_eq(self):
        node = TextNode(5, TextType.IMAGE)
        node2 = TextNode("five", TextType.IMAGE)
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_code(self):
        node = TextNode("This is a code text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code text node")

    def test_link(self):
        node = TextNode("This is a link text node", TextType.LINK, "www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link text node")
        self.assertEqual(html_node.props, {"href": "www.google.com"})

    def test_image(self):
        node = TextNode("This is an image text node", TextType.IMAGE, "www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "www.google.com", "alt": "This is an image text node"})

if __name__ == "__main__":
    unittest.main()