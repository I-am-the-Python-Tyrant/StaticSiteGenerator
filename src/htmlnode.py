

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
        
    def to_html(self):
        raise NotImplementedError("Must be implemented by child class")
        
    def props_to_html(self):
        if not self.props:
            return ""
        html = ""
        for proptag, propvalue in self.props.items():
            html = html + f' {proptag}="{propvalue}"'
        #html = html[:-1]
        return html
    
    def __repr__(self):
        return f'tag: {self.tag} value: "{self.value}" children: {self.children} props: {self.props}'
        
        
class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)
        
    def to_html(self):
        if self.value is None:
            raise ValueError(f"No value detected in: {self!r}")
        if not self.tag or self.tag == "":
            return self.value
            
        html = f'<{self.tag}{self.props_to_html()}'
        #if self.props is not None:
        #    for proptag, propvalue in self.props.items():
        #        html = html + f' {proptag}="{propvalue}"'
            
        html = html + f'>{self.value}</{self.tag}>'
        return html
        
    def __repr__(self):
        return f'tag: {self.tag} value: "{self.value}" props: {self.props}'
        
        
class ParentNode(HTMLNode):
    def __init__(self, tag, children=None, props=None):
        super().__init__(tag, None, children, props)
        
    def to_html(self):
        if not self.tag:
            raise ValueError("No tag detected")
        if not self.children:
            raise ValueError("No child nodes found")
            
        html = f'<{self.tag}{self.props_to_html()}>'
        for child in self.children:
            html = html + child.to_html()
        html = html + f'</{self.tag}>'
        return html
        
        