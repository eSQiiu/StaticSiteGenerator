
import re
from enum import Enum

from htmlnode import HTMLNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node




def markdown_to_blocks(markdown: str) -> list[str]:
    lines = markdown.split("\n\n")
    blocks = []
    for block in lines:
        block = block.strip()
        if block:
            blocks.append(block)
    return blocks

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"   

def block_to_block_type(block: str ) -> BlockType:
    block = block.strip()
    lines = block.splitlines()
    if not lines:
        return BlockType.PARAGRAPH
        
    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING
    elif re.match(r"^```\n.*```$", block, re.DOTALL):
        return BlockType.CODE
    elif all(line.startswith(">") for line in lines):
        return BlockType.QUOTE
    elif all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST
    elif all(re.match(r"^\d+\. ", line) for line in lines):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH


def text_to_children(text: str) -> list[HTMLNode]:
    Text_nodes = text_to_textnodes(text)
    children = []
    for child in Text_nodes:
        text_node_to_htmlnode = text_node_to_html_node(child)
        children.append(text_node_to_htmlnode)
    return children

def paragraph_to_html_node(paragraph: str) -> HTMLNode:
    paragraph = paragraph.replace("\n", " ")
    children = text_to_children(paragraph)
    return ParentNode("p",children=children)

def heading_to_html_node(heading: str) -> HTMLNode:
    level = len(re.match(r"^(#{1,6}) ", heading).group(1))
    content = heading[level+1:]
    children = text_to_children(content)
    return ParentNode(f"h{level}", children=children)

def code_to_html_node(code: str) -> HTMLNode:
    content = code[4:-3]
    text_node = TextNode(content, TextType.CODE)
    html_node = text_node_to_html_node(text_node)
    return ParentNode("pre", [html_node])

def quote_to_html_node(quote: str) -> HTMLNode:
    content = "".join(line[1:].strip() for line in quote.splitlines())
    children = text_to_children(content)
    return ParentNode("blockquote", children=children)

def unordered_list_to_html_node(unordered_list: str) -> HTMLNode:
    items = []
    for item in unordered_list.splitlines():
        content = item[2:].strip()
        children = text_to_children(content)
        items.append(ParentNode("li", children=children))
    return ParentNode("ul", children=items)

def ordered_list_to_html_node(ordered_list: str) -> HTMLNode:
    items = []
    for item in ordered_list.splitlines():
        content = item.split('. ', 1)[1].strip()
        children = text_to_children(content)
        items.append(ParentNode("li", children=children))
    return ParentNode("ol", children=items)

def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            children.append(paragraph_to_html_node(block))
        elif block_type == BlockType.HEADING:
            children.append(heading_to_html_node(block))
        elif block_type == BlockType.CODE:
            children.append(code_to_html_node(block))
        elif block_type == BlockType.QUOTE:
            children.append(quote_to_html_node(block))
        elif block_type == BlockType.UNORDERED_LIST:
            children.append(unordered_list_to_html_node(block))
        elif block_type == BlockType.ORDERED_LIST:
            children.append(ordered_list_to_html_node(block))
    return ParentNode("div", children=children)
