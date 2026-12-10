
from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        sections = node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError("Unmatched delimiter")
        for i, section in enumerate(sections):
            if section == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(section, TextType.TEXT))
            else:
                new_nodes.append(TextNode(section, text_type))
    return new_nodes

def extract_markdown_images(text):
    pattern = r'!\[(.*?)\]\((.*?)\)'
    return re.findall(pattern, text)

def extract_markdown_links(text):
    pattern = r'(?<!!)\[(.*?)\]\((.*?)\)'
    return re.findall(pattern, text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for i in old_nodes:
        if i.text_type != TextType.TEXT:
            new_nodes.append(i)
            continue
        last_index = 0
        matches = extract_markdown_images(i.text)
        for alt_text, url in matches:
            start = i.text.find(f"![{alt_text}]({url})", last_index)
            if start > last_index:
                new_nodes.append(TextNode(i.text[last_index:start], TextType.TEXT))
            new_nodes.append(TextNode(alt_text, TextType.IMAGE, url))
            last_index = start + len(f"![{alt_text}]({url})")
        if last_index < len(i.text):
            new_nodes.append(TextNode(i.text[last_index:], TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for i in old_nodes:
        if i.text_type != TextType.TEXT:
            new_nodes.append(i)
            continue
        last_index = 0
        matches = extract_markdown_links(i.text)
        for link_text, url in matches:
            start = i.text.find(f"[{link_text}]({url})", last_index)
            if start > last_index:
                new_nodes.append(TextNode(i.text[last_index:start], TextType.TEXT))
            new_nodes.append(TextNode(link_text, TextType.LINK, url))
            last_index = start + len(f"[{link_text}]({url})")
        if last_index < len(i.text):
            new_nodes.append(TextNode(i.text[last_index:], TextType.TEXT))
    return new_nodes


def text_to_textnodes(text: str) -> list[TextNode]:
   nodes = [TextNode(text, TextType.TEXT)]
   nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
   nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
   nodes = split_nodes_image(nodes)
   nodes = split_nodes_link(nodes)
   nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
   return nodes

