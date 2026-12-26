import unittest
from split_nodes_delimeter import split_nodes_delimiter
from textnode import TextNode, TextType

class Test_list_length(unittest.TestCase):
    
    def node_length_equal_3(self):
        node_list = []
        node = TextNode("hello", TextType.TEXT, None)
        node_list.append(node)
        node2 = TextNode("world", TextType.TEXT, None)

        node_list.append(node2)
        node3 = TextNode("gary", TextType.TEXT, None)
        node_list.append(node3)


        self.assertEqual(3, len(node_list))

    def second_item_contains_code(self):
        node_list = []
        
        node = TextNode("hello", TextType.TEXT, None)
        node_list.append(node)
        node2 = TextNode("world", TextType.CODE, None)

        node_list.append(node2)
        node3 = TextNode("gary", TextType.TEXT, None)
        node_list.append(node3)

        self.assertEqual(TextType.CODE, node_list[1].text_type)