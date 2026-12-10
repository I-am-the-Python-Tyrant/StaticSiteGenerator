from enum import Enum
from textnode import *
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes[:]:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            old_nodes.remove(old_node)
        else:
            sections = old_node.text.split(delimiter)
            if len(sections) % 2 == 0:
                raise ValueError(f"Invalid markdown syntax; formatted section not closed")
            split_nodes = []
            for i, section in enumerate(sections):
                if section == "":
                    continue
                if i % 2 == 0:
                    split_nodes.append(TextNode(section, TextType.TEXT))
                else:
                    split_nodes.append(TextNode(section, text_type))
            new_nodes.extend(split_nodes)
    return new_nodes
    

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes[:]:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            old_nodes.remove(old_node)
            continue

        link_sections = extract_markdown_links(old_node.text)
        if not link_sections:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
            
            #split_nodes = []
        for anchor, url in link_sections:
            link_markdown = f"[{anchor}]({url})"
            sections = original_text.split(link_markdown, 1)
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(anchor, TextType.LINK, url))

            # Update remaining text to process for subsequent links
            original_text = sections[1]

        # Append any lingering trailing text
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))

    return new_nodes
    
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        images = extract_markdown_images(old_node.text)
        if not images:
            new_nodes.append(old_node)
            continue

        original_text = old_node.text
        for alt_text, url in images:
            image_markdown = f"![{alt_text}]({url})"
            sections = original_text.split(image_markdown, 1)

            # Add text preceding the image match
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))

            # Add the Image node
            new_nodes.append(TextNode(alt_text, TextType.IMAGE, url))

            # Update remaining text to process for subsequent images
            original_text = sections[1]

        # Append any lingering trailing text
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))

    return new_nodes
    
def text_to_textnodes(text):
    data = [TextNode(text, TextType.TEXT)]
    new_nodes = split_nodes_delimiter(data, "**", TextType.BOLD)
    new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
    new_nodes = split_nodes_delimiter(new_nodes, "`", TextType.CODE)
    new_nodes = split_nodes_link(new_nodes)
    new_nodes = split_nodes_image(new_nodes)
    return new_nodes
        
    
    
def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches
    
def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches
                
            