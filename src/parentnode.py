from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props = None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("sorry tag doesn't exist on parent node")
        if not self.children:
            raise ValueError("no children on parent node")
        result = f"<{self.tag}{self.props_to_html()}>"
        for i in self.children:
            result += i.to_html()

        result += f'</{self.tag}>'
        return result
        

        


            
    