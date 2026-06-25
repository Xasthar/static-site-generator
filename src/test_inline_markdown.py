import unittest

from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes
from textnode import TextNode, TextType

class TestInlineSplit(unittest.TestCase):
    def test_text_split(self):
        node = TextNode("Some **text** within", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [TextNode("Some ", TextType.TEXT), TextNode("text", TextType.BOLD), TextNode(" within", TextType.TEXT)]
        self.assertEqual(result, expected)

    def test_text_split_no_eq(self):
        node = TextNode("Some _text_ within", TextType.TEXT)
        result = split_nodes_delimiter([node], "_", TextType.ITALIC)
        expected = [TextNode("Some ", TextType.BOLD), TextNode("text", TextType.ITALIC), TextNode(" within", TextType.TEXT)]
        self.assertNotEqual(result, expected)

    def test_no_delimiter(self):
        node = TextNode("Some text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [TextNode("Some text", TextType.TEXT)]
        self.assertEqual(result, expected)

    def test_one_delimiter(self):
        node = TextNode("Some `text within", TextType.TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "`", TextType.CODE)

    def test_non_text_passthrough(self):
        node = TextNode("already bold", TextType.BOLD)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)
        expected = [TextNode("already bold", TextType.BOLD)]
        self.assertEqual(result, expected)

class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_no_image(self):
        matches = extract_markdown_images(
            'There was supposed to be an image here?'
        )
        self.assertListEqual([], matches)

    def test_two_images(self):
        matches = extract_markdown_images(
            "There's a frog here ![frog](https://i.imgur.com/bPr0qKT.jpeg) but I also spy a badger ![badger](https://i.imgur.com/nHhcEHQ.png)"
        )
        self.assertListEqual([('frog', 'https://i.imgur.com/bPr0qKT.jpeg'), ('badger', 'https://i.imgur.com/nHhcEHQ.png')], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This ! is not supposed to work [google](https://www.google.com)"
        )
        self.assertListEqual([('google', 'https://www.google.com')], matches)

    def test_two_links(self):
        matches = extract_markdown_links(
            "If you don't like [google](https://www.google.com) you could always use [duckduckgo](https://duckduckgo.com)"
        )
        self.assertListEqual([('google', 'https://www.google.com'), ('duckduckgo', 'https://duckduckgo.com')], matches)

class TestSplitMarkdown(unittest.TestCase):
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
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with an [link](https://www.google.com) and another [second link](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://www.google.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second link", TextType.LINK, "https://www.boot.dev"
                ),
            ],
            new_nodes,
        )

    def test_no_image(self):
        node = TextNode(
            "There is no image here",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [TextNode("There is no image here", TextType.TEXT),], new_nodes,
        )

    def test_no_link(self):
        node = TextNode(
            "There is no link here",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [TextNode("There is no link here", TextType.TEXT),], new_nodes,
        )

    def test_image_in_beginning(self):
        node = TextNode(
            "![Sad doggo](https://i.imgur.com/Y1u7RZu.jpeg) an image of a sad doggo",
            TextType.TEXT
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [TextNode("Sad doggo", TextType.IMAGE, "https://i.imgur.com/Y1u7RZu.jpeg"),
            TextNode(" an image of a sad doggo", TextType.TEXT)
            ], 
            new_nodes,
        )

    def test_link_at_end(self):
        node = TextNode(
            "If you want to learn dev then go to: [Boot.dev](https://www.boot.dev)",
            TextType.TEXT
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [TextNode("If you want to learn dev then go to: ", TextType.TEXT),
            TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
            ], 
            new_nodes,
        )

    def test_non_text_node(self):
        node1 = TextNode(
            "Google chrome has many alternatives such as [duckduckgo](https://duckduckgo.com) or [brave](https://search.brave.com)",
            TextType.TEXT
        )
        node2 = TextNode(
            "You must consider your privacy!",
            TextType.BOLD,
        )
        new_nodes = split_nodes_link([node1, node2])
        self.assertListEqual(
            [TextNode("Google chrome has many alternatives such as ", TextType.TEXT),
            TextNode("duckduckgo", TextType.LINK, "https://duckduckgo.com"),
            TextNode(" or ", TextType.TEXT),
            TextNode("brave", TextType.LINK, "https://search.brave.com"),
            TextNode("You must consider your privacy!", TextType.BOLD),
            ], 
            new_nodes,
        )

class TestTextToTextnodes(unittest.TestCase):
    def test_no_markdown(self):
        text = "Where are all the markdowns?"
        result = text_to_textnodes(text)
        self.assertListEqual(
            [TextNode("Where are all the markdowns?", TextType.TEXT),
            ],
            result
        )

    def test_bold_text(self):
        text = "Check yourself **before** you wreck yourself"
        result = text_to_textnodes(text)
        self.assertListEqual(
            [TextNode("Check yourself ", TextType.TEXT),
            TextNode("before", TextType.BOLD),
            TextNode(" you wreck yourself", TextType.TEXT),
            ],
            result
        )

    def test_italic_and_code_text(self):
        text = "I am not _going_ to `print` this code"
        result = text_to_textnodes(text)
        self.assertListEqual(
            [TextNode("I am not ", TextType.TEXT),
            TextNode("going", TextType.ITALIC),
            TextNode(" to ", TextType.TEXT),
            TextNode("print", TextType.CODE),
            TextNode(" this code", TextType.TEXT),
            ],
            result
        )

    def test_image_and_link_text(self):
        text = "If you want to see funny cats ![funny cat](https://i.imgur.com/eTw0gqQ.jpeg) go to this page [imgur](https://imgur.com)"
        result = text_to_textnodes(text)
        self.assertListEqual(
            [TextNode("If you want to see funny cats ", TextType.TEXT),
            TextNode("funny cat", TextType.IMAGE, "https://i.imgur.com/eTw0gqQ.jpeg"),
            TextNode(" go to this page ", TextType.TEXT),
            TextNode("imgur", TextType.LINK, "https://imgur.com"),
            ],
            result
        )

    def test_all_markdown(self):
        text = "I am _just_ going to **put** every `markdown` possible ![concept](https://i.imgur.com/U06V66u.jpeg) in this [text](https://eng.lipsum.com)"
        result = text_to_textnodes(text)
        self.assertListEqual(
            [TextNode("I am ", TextType.TEXT),
            TextNode("just", TextType.ITALIC),
            TextNode(" going to ", TextType.TEXT),
            TextNode("put", TextType.BOLD),
            TextNode(" every ", TextType.TEXT),
            TextNode("markdown", TextType.CODE),
            TextNode(" possible ", TextType.TEXT),
            TextNode("concept", TextType.IMAGE, "https://i.imgur.com/U06V66u.jpeg"),
            TextNode(" in this ", TextType.TEXT),
            TextNode("text", TextType.LINK, "https://eng.lipsum.com"),
            ],
            result
        )

if __name__ == "__main__":
    unittest.main()