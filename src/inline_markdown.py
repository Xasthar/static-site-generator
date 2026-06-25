import re
from textnode import *

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []

    for i in old_nodes:
        if i.text_type != TextType.TEXT:
            new_nodes.append(i)
            continue
        if i.text.count(delimiter) % 2 != 0:
            raise Exception("Unmatched delimiters!")
        text_list = i.text.split(delimiter)
        for j, v in enumerate(text_list):
            if v == "":
                continue
            if j % 2 != 0:
                node = TextNode(v, text_type)
                new_nodes.append(node)
            else:
                node = TextNode(v, TextType.TEXT)
                new_nodes.append(node)
    
    return new_nodes
        
def extract_markdown_images(text):
    return re.findall(r'!\[([^\[\]]*)\]\(([^\(\)]*)\)', text)

def extract_markdown_links(text):
    return re.findall(r'(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)', text)

def split_nodes_image(old_nodes):
    new_nodes = []

    for i in old_nodes:
        if i.text_type != TextType.TEXT:
            new_nodes.append(i)
            continue
        remaining = i.text
        images = extract_markdown_images(remaining)
        for j in images:
            sections = remaining.split(f'![{j[0]}]({j[1]})', 1)
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(j[0], TextType.IMAGE, j[1]))
            remaining = sections[1]
        if remaining != "":
            new_nodes.append(TextNode(remaining, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []

    for i in old_nodes:
        if i.text_type != TextType.TEXT:
            new_nodes.append(i)
            continue
        remaining = i.text
        links = extract_markdown_links(remaining)
        for j in links:
            sections = remaining.split(f'[{j[0]}]({j[1]})', 1)
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(j[0], TextType.LINK, j[1]))
            remaining = sections[1]
        if remaining != "":
            new_nodes.append(TextNode(remaining, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text):

    initial_node = [TextNode(text, TextType.TEXT)]
    bold_step = split_nodes_delimiter(initial_node, '**', TextType.BOLD)
    italic_step = split_nodes_delimiter(bold_step, '_', TextType.ITALIC)
    code_step = split_nodes_delimiter(italic_step, '`', TextType.CODE)
    image_step = split_nodes_image(code_step)
    link_step = split_nodes_link(image_step)

    return link_step