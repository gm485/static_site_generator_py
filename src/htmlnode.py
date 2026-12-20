class HTMLNode:
    def __init__(
            self,
            tag: str | None = None, 
            value: str | None = None, 
            children: list["HTMLNode"] | None = None, 
            props: dict[str, str] | None = None,
        ):
        self.tag = tag
        self.value = value
        self.children = children 
        self.props = props

    def __repr__(self):
        return f"HTMLNode \n tag={self.tag} \n value={self.value} \n children={self.children} \n props={self.props}"

    def __eq__(self, other:object) -> bool:
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if not self.props:
            return ""
        result = ""
        for key, value in self.props.items():
            result += f' {key}="{value}"'

        return result
