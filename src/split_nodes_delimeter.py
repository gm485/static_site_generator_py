from textnode import TextNode, TextType
def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []
    for item in old_nodes:
        split_str = []
        if item.text_type is not TextType.TEXT:
            result.append(item)
            continue
        split_str = item.text.split(delimiter)

        if len(split_str) % 2 == 0:
            raise Exception("delimiter is missing")
        
        #loop over each element on the split
        
        for j, part in enumerate(split_str):
            if not part:
                continue 
            if j % 2 == 0:
                type = TextType.TEXT
            else:
                type = text_type
            resulting_node = TextNode(part, type, str(None))
            result.append(resulting_node)

    return result
    
               

