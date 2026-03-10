import unittest
from markdown_blocks import (
    BlockType,
    block_to_block_type,
    is_code,
    is_heading,
    is_quote,
    is_unordered_list,
    is_ordered_list,
    markdown_to_blocks,
    markdown_to_html_node,
)

class TestBlocksMarkdown(unittest.TestCase):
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
        md = "Just a single paragraph"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["Just a single paragraph"])

    # multiple empty lines between blocks
    def test_multiple_empty_lines(self):
        md = """
Paragraph one



Paragraph two
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "Paragraph one",
                "Paragraph two",
            ],
        )


    def test_whitespace_trimmed(self):
        md = """

    Paragraph with spaces    

"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["Paragraph with spaces"])

    def test_empty_markdown(self):
        md = ""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])

    def test_multiline_block(self):
        md = """
Line one
Line two
Line three
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            ["Line one\nLine two\nLine three"],
        )

    # list block
    def test_list_block(self):
        md = """
- item one
- item two
- item three
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            ["- item one\n- item two\n- item three"],
        )




class TestBlockTypes(unittest.TestCase):
    # ---------- is_code ----------
    def test_is_code_true(self):
        block = "```\nprint('hello')\n```"
        self.assertTrue(is_code(block))

    def test_is_code_false_no_opening_newline(self):
        block = "```print('hello')\n```"
        self.assertFalse(is_code(block))

    def test_is_code_false_no_closing(self):
        block = "```\nprint('hello')"
        self.assertFalse(is_code(block))

    # ---------- is_heading ----------
    def test_is_heading_h1(self):
        block = "# Heading"
        self.assertTrue(is_heading(block))

    def test_is_heading_h6(self):
        block = "###### Heading"
        self.assertTrue(is_heading(block))

    def test_is_heading_false_too_many_hashes(self):
        block = "####### Heading"
        self.assertFalse(is_heading(block))

    def test_is_heading_false_no_space(self):
        block = "#Heading"
        self.assertFalse(is_heading(block))

    def test_is_heading_false_multiline(self):
        block = "# Heading\nmore text"
        self.assertFalse(is_heading(block))

    # ---------- is_quote ----------
    def test_is_quote_single_line(self):
        block = "> This is a quote"
        self.assertTrue(is_quote(block))

    def test_is_quote_multiple_lines(self):
        block = "> line one\n> line two\n> line three"
        self.assertTrue(is_quote(block))

    def test_is_quote_false(self):
        block = "> line one\nnot a quote line"
        self.assertFalse(is_quote(block))

    # ---------- is_unordered_list ----------
    def test_is_unordered_list_true(self):
        block = "- item one\n- item two\n- item three"
        self.assertTrue(is_unordered_list(block))

    def test_is_unordered_list_false(self):
        block = "- item one\nitem two"
        self.assertFalse(is_unordered_list(block))

    # ---------- is_ordered_list ----------
    def test_is_ordered_list_true(self):
        block = "1. first\n2. second\n3. third"
        self.assertTrue(is_ordered_list(block))

    def test_is_ordered_list_false_wrong_numbers(self):
        block = "1. first\n3. second\n4. third"
        self.assertFalse(is_ordered_list(block))

    def test_is_ordered_list_false_not_starting_at_one(self):
        block = "2. first\n3. second"
        self.assertFalse(is_ordered_list(block))

    def test_is_ordered_list_false_missing_space(self):
        block = "1.first\n2. second"
        self.assertFalse(is_ordered_list(block))

    # ---------- block_to_block_type ----------
    def test_block_to_block_type_code(self):
        block = "```\nprint('hello')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_block_to_block_type_heading(self):
        block = "## My Heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_block_to_block_type_quote(self):
        block = "> quoted\n> text"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_block_to_block_type_unordered_list(self):
        block = "- one\n- two"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_block_to_block_type_ordered_list(self):
        block = "1. one\n2. two"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_block_to_block_type_paragraph(self):
        block = "This is just a normal paragraph."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

class TestMarkdownToHTMLNode(unittest.TestCase):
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

    def test_heading_h1(self):
        md = "# This is a heading"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>This is a heading</h1></div>",
        )

    def test_heading_h3_with_inline(self):
        md = "### This is a **bold** heading"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h3>This is a <b>bold</b> heading</h3></div>",
        )

    def test_blockquote_single_line(self):
        md = "> This is a quote"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote</blockquote></div>",
        )

    def test_blockquote_multi_line(self):
        md = """
> This is line one
> This is line two
> This is line three
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is line one This is line two This is line three</blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- First item
- Second item
- Third item
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>First item</li><li>Second item</li><li>Third item</li></ul></div>",
        )

    def test_unordered_list_with_inline(self):
        md = """
- This is **bold**
- This is _italic_
- This is `code`
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is <b>bold</b></li><li>This is <i>italic</i></li><li>This is <code>code</code></li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. First item
2. Second item
3. Third item
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First item</li><li>Second item</li><li>Third item</li></ol></div>",
        )

    def test_ordered_list_with_inline(self):
        md = """
1. First **bold**
2. Second _italic_
3. Third `code`
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First <b>bold</b></li><li>Second <i>italic</i></li><li>Third <code>code</code></li></ol></div>",
        )

    def test_paragraph_with_link_and_image(self):
        md = """
This is a [link](https://example.com) and this is an ![image](https://example.com/image.png)
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            '<div><p>This is a <a href="https://example.com">link</a> and this is an <img src="https://example.com/image.png" alt="image"></img></p></div>',
        )

    def test_multiple_blocks(self):
        md = """
# Heading

This is a paragraph

- item one
- item two

> quoted text
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Heading</h1><p>This is a paragraph</p><ul><li>item one</li><li>item two</li></ul><blockquote>quoted text</blockquote></div>",
        )

if __name__ == "__main__":
    unittest.main()

    