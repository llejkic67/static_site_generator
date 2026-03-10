import unittest
from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter, extract_markdown_images,extract_markdown_links,split_nodes_image,split_nodes_link,text_to_textnodes

class TestInlineMarkdown(unittest.TestCase):
    def test_delim_bold(self):
        node = TextNode("This is text with a **bolded** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded", TextType.BOLD),
                TextNode(" word", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_multiple_bold_segments(self):
        node = TextNode("a **b** c **d** e", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("a ", TextType.TEXT),
                TextNode("b", TextType.BOLD),
                TextNode(" c ", TextType.TEXT),
                TextNode("d", TextType.BOLD),
                TextNode(" e", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_delimiter_at_edges(self):
        node = TextNode("**bold**", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [TextNode("bold", TextType.BOLD)],
            new_nodes,
        )

    def test_no_delimiter_present(self):
        node = TextNode("just normal text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [TextNode("just normal text", TextType.TEXT)],
            new_nodes,
        )

    def test_non_text_node_passthrough(self):
        node = TextNode("already bold", TextType.BOLD)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual([node], new_nodes)

    def test_mixed_nodes_only_split_text(self):
        n1 = TextNode("Hello **world**", TextType.TEXT)
        n2 = TextNode("!", TextType.BOLD)  # should remain unchanged
        new_nodes = split_nodes_delimiter([n1, n2], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("Hello ", TextType.TEXT),
                TextNode("world", TextType.BOLD),
                TextNode("!", TextType.BOLD),
            ],
            new_nodes,
        )

    def test_unmatched_delimiter_raises(self):
        node = TextNode("This is **broken", TextType.TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_delim_italic(self):
        node = TextNode("this is *italic* text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "*", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode("this is ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" text", TextType.TEXT),
            ],
            new_nodes,
        )

class TestExtractMarkdown(unittest.TestCase):

    def test_extract_markdown_images_none(self):
        text = "Just normal text with no markdown"
        self.assertEqual(extract_markdown_images(text), [])

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_images_multiple(self):
        text = "![a](u1) and ![b](u2)"
        self.assertEqual(
            extract_markdown_images(text),
            [("a","u1"),("b","u2")],
        )
        
    def test_extract_images_empty_alt(self):
        text = "Image with empty alt: ![](https://example.com/x.jpg)"
        self.assertEqual(
            extract_markdown_images(text),
            [("", "https://example.com/x.jpg")],
        )

    def test_extract_links_none(self):
        text = "No links here."
        self.assertEqual(extract_markdown_links(text), [])

    def test_extract_links_single(self):
        text = "A link: [Boot.dev](https://boot.dev)"
        self.assertEqual(
            extract_markdown_links(text),
            [("Boot.dev", "https://boot.dev")],
        )

    def test_extract_links_multiple(self):
        text = "[one](u1) and [two](u2)"
        self.assertEqual(
            extract_markdown_links(text),
            [("one", "u1"), ("two", "u2")],
        )

    def test_extract_links_empty_text(self):
        text = "Empty link text: [](https://example.com)"
        self.assertEqual(
            extract_markdown_links(text),
            [("", "https://example.com")],
        )

    def test_extract_links_does_not_include_images(self):
        text = "Image ![img](img.png) and link [site](https://example.com)"
        self.assertEqual(
            extract_markdown_links(text),
            [("site", "https://example.com")],
        )

    def test_extract_images_and_links_together(self):
        text = "![img](img.png) then [site](https://example.com) then ![x](y)"
        self.assertEqual(
            extract_markdown_images(text),
            [("img", "img.png"), ("x", "y")],
        )
        self.assertEqual(
            extract_markdown_links(text),
            [("site", "https://example.com")],
        )

class TestSplitImage(unittest.TestCase):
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

    def test_split_image_single(self):
        node = TextNode(
            "Look at this ![cat](https://example.com/cat.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("Look at this ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "https://example.com/cat.png"),
            ],
            new_nodes,
        )

    def test_split_image_at_start(self):
        node = TextNode(
            "![cat](https://example.com/cat.png) is cute",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("cat", TextType.IMAGE, "https://example.com/cat.png"),
                TextNode(" is cute", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_image_at_end(self):
        node = TextNode(
            "This is a cat ![cat](https://example.com/cat.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is a cat ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "https://example.com/cat.png"),
            ],
            new_nodes,
        )

    def test_split_image_only(self):
        node = TextNode(
            "![cat](https://example.com/cat.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("cat", TextType.IMAGE, "https://example.com/cat.png"),
            ],
            new_nodes,
        )

    def test_split_image_no_images(self):
        node = TextNode("Just plain text", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [TextNode("Just plain text", TextType.TEXT)],
            new_nodes,
        )

    def test_split_image_non_text_node_unchanged(self):
        node = TextNode("bold text", TextType.BOLD)
        new_nodes = split_nodes_image([node])
        self.assertListEqual([node], new_nodes)


class TestSplitLink(unittest.TestCase):
    def test_split_links_single(self):
        node = TextNode(
            "Click [here](https://example.com) now",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Click ", TextType.TEXT),
                TextNode("here", TextType.LINK, "https://example.com"),
                TextNode(" now", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_multiple(self):
        node = TextNode(
            "Visit [Google](https://google.com) and [YouTube](https://youtube.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
                TextNode(" and ", TextType.TEXT),
                TextNode("YouTube", TextType.LINK, "https://youtube.com"),
            ],
            new_nodes,
        )

    def test_split_link_at_start(self):
        node = TextNode(
            "[Google](https://google.com) is a search engine",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Google", TextType.LINK, "https://google.com"),
                TextNode(" is a search engine", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_link_at_end(self):
        node = TextNode(
            "Go to [Google](https://google.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Go to ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
            ],
            new_nodes,
        )

    def test_split_link_only(self):
        node = TextNode(
            "[Google](https://google.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("Google", TextType.LINK, "https://google.com"),
            ],
            new_nodes,
        )

    def test_split_link_no_links(self):
        node = TextNode("Just plain text", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [TextNode("Just plain text", TextType.TEXT)],
            new_nodes,
        )

    def test_split_link_non_text_node_unchanged(self):
        node = TextNode("italic text", TextType.ITALIC)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([node], new_nodes)


class TestTextToTextNodes(unittest.TestCase):
    def test_plain_text(self):
        text = "This is just plain text."
        self.assertListEqual(
            text_to_textnodes(text),
            [TextNode("This is just plain text.", TextType.TEXT)],
        )

    def test_bold_text(self):
        text = "This is **bold** text"
        self.assertListEqual(
            text_to_textnodes(text),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" text", TextType.TEXT),
            ],
        )

    def test_italic_text(self):
        text = "This is _italic_ text"
        self.assertListEqual(
            text_to_textnodes(text),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" text", TextType.TEXT),
            ],
        )

    def test_code_text(self):
        text = "This is `code` text"
        self.assertListEqual(
            text_to_textnodes(text),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" text", TextType.TEXT),
            ],
        )

    def test_image(self):
        text = "This is an ![image](https://example.com/img.png)"
        self.assertListEqual(
            text_to_textnodes(text),
            [
                TextNode("This is an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://example.com/img.png"),
            ],
        )

    def test_link(self):
        text = "Go to [Google](https://google.com)"
        self.assertListEqual(
            text_to_textnodes(text),
            [
                TextNode("Go to ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
            ],
        )

    def test_multiple_types(self):
        text = "This is **bold**, _italic_, and `code`"
        self.assertListEqual(
            text_to_textnodes(text),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(", ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(", and ", TextType.TEXT),
                TextNode("code", TextType.CODE),
            ],
        )

    def test_image_and_link(self):
        text = "Look ![cat](https://example.com/cat.png) and visit [Google](https://google.com)"
        self.assertListEqual(
            text_to_textnodes(text),
            [
                TextNode("Look ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "https://example.com/cat.png"),
                TextNode(" and visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "https://google.com"),
            ],
        )

    def test_all_types_together(self):
        text = "Start **bold** _italic_ `code` ![img](url) [link](https://x.com) end"
        self.assertListEqual(
            text_to_textnodes(text),
            [
                TextNode("Start ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" ", TextType.TEXT),
                TextNode("img", TextType.IMAGE, "url"),
                TextNode(" ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://x.com"),
                TextNode(" end", TextType.TEXT),
            ],
        )

    def test_unmatched_bold_raises(self):
        text = "This is **broken"
        with self.assertRaises(Exception):
            text_to_textnodes(text)

    def test_unmatched_italic_raises(self):
        text = "This is _broken"
        with self.assertRaises(Exception):
            text_to_textnodes(text)

    def test_unmatched_code_raises(self):
        text = "This is `broken"
        with self.assertRaises(Exception):
            text_to_textnodes(text)


if __name__ == "__main__":
    unittest.main()

    