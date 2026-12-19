from textnode import TextNode, TextType

def main():
    node = TextNode("hello, world!", TextType.BOLD, "https://www.boot.dev")
    print(node.text_type)
    print("TEST", node)

main()
