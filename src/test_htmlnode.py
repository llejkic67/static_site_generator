import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("p", "example text", props={
            "href": "https://www.google.com",
            "target": "_blank",
        })
        node2 = HTMLNode("p", "example text", props={
            "href": "https://www.google.com",
            "target": "_blank",
        })
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = HTMLNode("p", "example text", props={
            "href": "https://www.google.com",
            "target": "_blank",
        })
        node2 = HTMLNode()
        self.assertNotEqual(node, node2)

    def test_props_to_html_multiple(self):
        node = HTMLNode(props={"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_props_to_html_empty(self):
        node = HTMLNode()
        self.assertEqual(node.props_to_html(), "")


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_b(self):
        node = LeafNode("b", "Hello, world!")
        self.assertEqual(node.to_html(), "<b>Hello, world!</b>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")

    def test_to_html_with_multiple_children(self):
        c1 = LeafNode("span", "one")
        c2 = LeafNode("b", "two")
        c3 = LeafNode("i", "three")
        parent = ParentNode("div", [c1,c2,c3])
        self.assertEqual(parent.to_html(), "<div><span>one</span><b>two</b><i>three</i></div>")

    def test_to_html_with_deeper_nesting(self):
        leaf = LeafNode("i", "x")
        level2 = ParentNode("b", [leaf])
        level1 = ParentNode("span", [level2])
        root = ParentNode("div", [level1])
        self.assertEqual(root.to_html(), "<div><span><b><i>x</i></b></span></div>")
    
    def test_to_html_with_props(self):
        child = LeafNode("span", "child")
        parent = ParentNode("div", [child], {"class": "container"})
        self.assertEqual(parent.to_html(), '<div class="container"><span>child</span></div>')

    def test_to_html_with_props(self):
        child = LeafNode("span", "child")
        parent = ParentNode("div", [child], {"class": "container"})
        self.assertEqual(parent.to_html(), '<div class="container"><span>child</span></div>')

    def test_raises_when_tag_is_none(self):
        child = LeafNode("span", "child")
        parent = ParentNode(None, [child])
        with self.assertRaises(ValueError):
            parent.to_html()

    def test_raises_when_children_is_none(self):
        parent = ParentNode("div", None)
        with self.assertRaises(ValueError):
            parent.to_html()

    def test_raises_when_children_is_empty(self):
        parent = ParentNode("div", [])
        with self.assertRaises(ValueError):
            parent.to_html()

    def test_child_exception_propagates(self):
        bad_child = LeafNode("span", None)
        parent = ParentNode("div", [bad_child])
        with self.assertRaises(ValueError):
            parent.to_html()
if __name__ == "__main__":
    unittest.main()