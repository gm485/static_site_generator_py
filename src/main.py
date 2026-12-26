from textnode import TextNode, TextType
from split_nodes_delimeter import split_nodes_delimiter

def main():
    
    
    node = TextNode("This is text with a `code block` word", TextType.TEXT)
    new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        
    print(new_nodes)
    print(len(new_nodes))

main()
