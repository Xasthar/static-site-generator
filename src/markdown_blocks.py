from enum import Enum
from htmlnode import *
from inline_markdown import text_to_textnodes
from textnode import *

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"

def markdown_to_blocks(markdown):
    final_list = []
    block_list = markdown.split("\n\n")
    for i in block_list:
        stripped_str = i.strip()
        if stripped_str != "":
            final_list.append(stripped_str)
    return final_list

def block_to_block_type(markdown_text):

    if markdown_text.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
            return BlockType.HEADING
    
    list_of_lines = markdown_text.split("\n")
    counter = 1

    if list_of_lines[0].startswith("```") and list_of_lines[-1].startswith("```") and (len(list_of_lines) > 1):
            return BlockType.CODE

    if markdown_text.startswith((">")): 
        for i in list_of_lines:
            if not i.startswith((">")):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    
    if markdown_text.startswith("- "):
        for i in list_of_lines:
            if not i.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.ULIST
    
    if markdown_text.startswith(f"{counter}. "):
        for i in list_of_lines:
            if not i.startswith(f"{counter}. "):
                return BlockType.PARAGRAPH
            counter += 1
        return BlockType.OLIST
    
    return BlockType.PARAGRAPH

def text_to_children(text):
    children = []
    textnode_list = text_to_textnodes(text)
    for node in textnode_list:
        children.append(text_node_to_html_node(node))
    return children

def markdown_to_html_node(markdown):
    children = []
    block_list = markdown_to_blocks(markdown)

    for block in block_list:
        block_type = block_to_block_type(block)

        match block_type:
            case BlockType.PARAGRAPH:
                new_node = ParentNode("p", text_to_children(block.replace("\n", " ")))
                children.append(new_node)

            case BlockType.HEADING:
                level = 0

                for char in block:
                    if char == "#":
                        level += 1
                    else:
                        break

                tag = f"h{level}"

                new_node = ParentNode(tag, text_to_children(block[level + 1:]))
                children.append(new_node)

            case BlockType.CODE:
                cleaned_text = block[4:-3]
                code_node = ParentNode("code", [text_node_to_html_node(TextNode(cleaned_text, TextType.TEXT))])
                pre_node = ParentNode("pre", [code_node])
                children.append(pre_node)

            case BlockType.QUOTE:
                lines = block.split("\n")
                cleaned_lines = []

                for line in lines:
                    if line.startswith(">"):
                        line = line[2:]
                        cleaned_lines.append(line)
                    else:
                        cleaned_lines.append(line)

                quote_text = " ".join(cleaned_lines)
                new_node = ParentNode("blockquote", text_to_children(quote_text))
                children.append(new_node)

            case BlockType.ULIST:
                lines = block.split("\n")
                li_nodes = []

                for line in lines:
                    cleaned_text = line[2:]
                    li_node = ParentNode("li", text_to_children(cleaned_text))
                    li_nodes.append(li_node)
                
                new_node = ParentNode("ul", li_nodes)
                children.append(new_node)

            case BlockType.OLIST:
                lines = block.split("\n")
                li_nodes = []

                for line in lines:
                    dot_index = line.find(".")
                    cleaned_text = line[dot_index + 2:]
                    li_node = ParentNode("li", text_to_children(cleaned_text))
                    li_nodes.append(li_node)
                    
                new_node = ParentNode("ol", li_nodes)
                children.append(new_node)
    
    return ParentNode("div", children)