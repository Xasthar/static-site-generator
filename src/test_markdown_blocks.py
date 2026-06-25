import unittest

from markdown_blocks import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node

class TestMarkdownToBlocks(unittest.TestCase):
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

    def test_single_block(self):
        md = """This is **bolded** paragraph This is another paragraph with _italic_ text and `code` here This is the same paragraph on a new line"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph This is another paragraph with _italic_ text and `code` here This is the same paragraph on a new line"
            ],
        )

    def test_leading_trailing_blank_lines(self):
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

    def test_excessive_newlines(self):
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

    def test_leading_trailing_whitespaces(self):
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

class TestBlockToBlockType(unittest.TestCase):
    def test_paragraph_blocktype(self):
        md_text = "This is just a plain paragraph"
        type = block_to_block_type(md_text)
        self.assertEqual(
            type, BlockType.PARAGRAPH
        )

    def test_heading_blocktype(self):
        md_text = "# Some important header"
        type = block_to_block_type(md_text)
        self.assertEqual(
            type, BlockType.HEADING
        )

    def test_code_blocktype(self):
        md_text = """```
Some print statement
```"""
        type = block_to_block_type(md_text)
        self.assertEqual(
            type, BlockType.CODE
        )

    def test_code_blocktype_oneliner(self):
        md_text = "```Some print statement```"
        type = block_to_block_type(md_text)
        self.assertEqual(
            type, BlockType.PARAGRAPH
        )

    def test_unordered_list_blocktype(self):
        md_text = """- Eggs
- Flour
- Sugar
- A lot of time"""
        type = block_to_block_type(md_text)
        self.assertEqual(
            type, BlockType.ULIST
        )

    def test_quote_blocktype(self):
        md_text = "> You only live once"
        type = block_to_block_type(md_text)
        self.assertEqual(
            type, BlockType.QUOTE
        )

    def test_ordered_list_blocktype(self):
        md_text = """1. Car
2. House
3. Wife
4. Kids
5. A lot of money"""
        type = block_to_block_type(md_text)
        self.assertEqual(
            type, BlockType.OLIST
        )

    def test_ordered_list_missing_number(self):
        md_text = """1. Car
2. House
Wife
4. Kids
5. A lot of money"""
        type = block_to_block_type(md_text)
        self.assertEqual(
            type, BlockType.PARAGRAPH
        )

class TestMarkdownToHtmlNode(unittest.TestCase):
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

    def test_codeblock(self):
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

    def test_heading(self):
        md = """
# The BIG one!

### The smaller one

###### The smallest of them all...
"""
        
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>The BIG one!</h1><h3>The smaller one</h3><h6>The smallest of them all...</h6></div>"
        )

    def test_quoteblock(self):
        md = """
> Whoever fights monsters should see to it that in the process he does not become a monster. And if you gaze long enough into an abyss, the abyss will gaze back into you.
> He who has a why to live for can bear almost any how.
> You have your way. I have my way. As for the right way, the correct way, and the only way, it does not exist.
"""
        
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>Whoever fights monsters should see to it that in the process he does not become a monster. And if you gaze long enough into an abyss, the abyss will gaze back into you. He who has a why to live for can bear almost any how. You have your way. I have my way. As for the right way, the correct way, and the only way, it does not exist.</blockquote></div>"
        )

    def test_unordered_list(self):
        md = """
- Raindrops on roses
- Whiskers on kittens
- Bright copper kettles
- Warm woolen mittens
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>Raindrops on roses</li><li>Whiskers on kittens</li><li>Bright copper kettles</li><li>Warm woolen mittens</li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. Raindrops on roses
2. Whiskers on kittens
3. Bright copper kettles
4. Warm woolen mittens
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>Raindrops on roses</li><li>Whiskers on kittens</li><li>Bright copper kettles</li><li>Warm woolen mittens</li></ol></div>",
        )

if __name__ == "__main__":
    unittest.main()