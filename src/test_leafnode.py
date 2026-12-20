import unittest
from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
    def test_leaf_html_children_constructor(self):
        node = LeafNode("p", "Hello, World", {"class": "content"})
        self.assertIsNone(node.children)
    def test_leaf_text_without_tag(self):
        node = LeafNode(None, "just some text")
        self.assertEqual(node.tag, None)
    def test_leaf_node_raise_value_error(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()
        