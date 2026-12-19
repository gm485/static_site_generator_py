import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def not_eq_text_node(self):
        node = TextNode("this is text", TextType.CODE)
        node2 = TextNode("this is text", TextType.BOLD, url="https://www.bootdev.com")
        self.assertNotEqual(node.url, node2.url)

    def text_eq_text(self):
        node = TextNode("this is text", TextType.CODE, url="https://www.bootdev.com")
        node2 = TextNode("this is text.", TextType.BOLD, url="https://www.bootdev.com")
        self.assertNotEqual(node.text, node2.text)
        self.assertNotEqual(node.text_type, node2.text_type)

if __name__ == "__main__":
    unittest.main()