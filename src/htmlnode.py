class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Nothing here yet!")
    
    def props_to_html(self):
        if (self.props == None):
            return ""
        
        formatted_props_string = ""
        for i in self.props:
            formatted_props_string += f' {i}="{self.props[i]}"'
        
        return formatted_props_string
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super(LeafNode, self).__init__(tag, value, None, props)
    
    def to_html(self):
        if (self.value == None):
            raise ValueError("All leaf nodes must have a value!")
        if (self.tag == None):
            return f"{self.value}"
        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'
    
    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
    
class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super(ParentNode, self).__init__(tag, None, children, props)

    def to_html(self):
        if (self.tag == None):
            raise ValueError("Parent node requires a tag!")
        if (self.children == None):
            raise ValueError("All parent nodes must have children!")
        concatenated_children_string = ""
        for i in self.children:
            concatenated_children_string += f'{i.to_html()}'
        return f'<{self.tag}{self.props_to_html()}>{concatenated_children_string}</{self.tag}>'