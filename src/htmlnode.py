class HTMLNode():
    def __init__(self, tag = None, value = None, children = None, props = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError
    
    def props_to_html(self):
        if self.props is None:
            return ""
        
        res = ""
        
        for key, value in self.props.items():
            res += f' {key}="{value}"'

        return res
    
    def __repr__(self):
        res = f"HTML Node({self.tag}, {self.value}, {self.children}, {self.props_to_html})"
        return res
    
    def __eq__(self, other):
        if not isinstance(other, HTMLNode):
            return False
        return (
            self.tag == other.tag and
            self.value == other.value and
            self.children == other.children and
            self.props == other.props
        )


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("no value in child")
        if self.tag is None:
            return self.value
        res = ""
        if self.props is not None:
            res = f"<{self.tag}{self.props_to_html()}>"
        else:
            res = f"<{self.tag}>"
        res += self.value + f"</{self.tag}>"
        return res
    
    def __repr__(self):
        return f"LeafNode(tag={self.tag}, value={self.value}, props={self.props})"
        
class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("no tag in parent")
        if not self.children:
            raise ValueError("children are missing value")
        html = ""
        if self.props is not None:
            html = f"<{self.tag}{self.props_to_html()}>"
        else:
            html = f"<{self.tag}>"

        for child in self.children:
            html += child.to_html()

        html += f"</{self.tag}>"
        return html

    def __repr__(self):
        return f"ParentNode(tag={self.tag}, children={self.children}, props={self.props})"
        