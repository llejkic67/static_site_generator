from enum import Enum
from htmlnode import ParentNode,LeafNode,HTMLNode
from textnode import text_node_to_html_node,TextNode,TextType
from inline_markdown import text_to_textnodes

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block):
    if is_code(block):
        return BlockType.CODE
    
    if is_heading(block):
        return BlockType.HEADING
    
    if is_quote(block):
        return BlockType.QUOTE
    
    if is_unordered_list(block):
        return BlockType.UNORDERED_LIST
    
    if is_ordered_list(block):
        return BlockType.ORDERED_LIST
    
    return BlockType.PARAGRAPH


def is_code(block):
    if block.startswith("```\n") and block.endswith("```"):
        return True
    return False

def is_heading(block):
    count = 0
    rest = ""
    for ch in block:
        if ch == "#":
            count += 1
        else:
            rest = block[count:]
            break
    if count > 0 and count < 7:
        if len(rest) > 1 and rest[0] == " ":
            if "\n" not in rest:
                return True
    return False

def is_quote(block):
    lines = block.split("\n")
    for line in lines:
        if not line.startswith(">"):
            return False
    return True

def is_unordered_list(block):
    lines = block.split("\n")
    for line in lines:
        if not line.startswith("- "):
            return False
    return True

def is_ordered_list(block):
    lines = block.split("\n")
    count = 0
    for line in lines:
        count += 1
        if not line.startswith(f"{count}. "):
            return False
    return True

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        node = create_html_node(block)
        children.append(node)
    return ParentNode("div",children)


def create_html_node(block):
    block_type = block_to_block_type(block)
    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)
    if block_type == BlockType.UNORDERED_LIST:
        return ulist_to_html_node(block)
    if block_type == BlockType.ORDERED_LIST:
        return olist_to_html_node(block)
    if block_type == BlockType.CODE:
        return code_to_html_node(block)
    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)
    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for node in text_nodes:
        html_nodes.append(text_node_to_html_node(node))
    return html_nodes

def paragraph_to_html_node(block):
    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)
    return ParentNode("p", children)

def code_to_html_node(block):
    block = block[4:-3]
    text_node = TextNode(block,TextType.TEXT)
    node = text_node_to_html_node(text_node)
    return ParentNode("pre",[ParentNode("code",[node])])

def heading_to_html_node(block):
    counter = 0
    for ch in block:
        if ch == "#":
            counter += 1
        else:
            break
    tag = f"h{counter}"
    block = block.lstrip("#"*counter).strip()
    children = text_to_children(block)
    return ParentNode(tag,children)

def quote_to_html_node(block):
    lines = block.split("\n")
    new_lines = []

    for line in lines:
        new_lines.append(line.lstrip(">").strip())

    content = " ".join(new_lines)
    
    children = text_to_children(content)

    return ParentNode("blockquote",children)

def ulist_to_html_node(block):
    lines = block.split("\n")
    html_items = []

    for line in lines:
        children = text_to_children(line[2:])
        html_items.append(ParentNode("li",children))

    return ParentNode("ul",html_items)

def olist_to_html_node(block):
    lines = block.split("\n")
    html_items = []

    for line in lines:
        children = text_to_children(line.split(".",1)[1].strip())
        html_items.append(ParentNode("li",children))

    return ParentNode("ol",html_items)

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    correct_blocks = []
    for block in blocks:
        if block.strip() != "":
            correct_blocks.append(block.strip())
    return correct_blocks