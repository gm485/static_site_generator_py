import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("h1", "heading")
        node2 = HTMLNode("h1", "heading")
        self.assertEqual(node, node2)

    def test_constructor_stores_values(self):
        child = HTMLNode("p", "Child text")
        node = HTMLNode(
            "div",
            "Parent text",
            [child],
            {"class": "content"},
        )

        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "Parent text")
        self.assertEqual(node.children, [child])
        self.assertEqual(node.props, {"class": "content"})

    def test_nodes_with_different_values(self):
        node = HTMLNode("h1", "a heading")
        node2 = HTMLNode("h2", "a heading")
        self.assertNotEqual(node, node2)

    def props_to_html_formats_attributes(self):
        node = HTMLNode("a", "Boot.dev", props={"href": "https://boot.dev"})
        self.assertEqual(node.props_to_html, ' "href="https://boot.dev"')
    def props_to_html_returns_empty_string_without_props(self):
        node = HTMLNode("a", "Boot.dev")
        self.assertEqual(node.props, "")