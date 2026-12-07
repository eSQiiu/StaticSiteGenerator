from htmlnode import HTMLNode
import unittest

class TestHTMLNode(unittest.TestCase):
    
    def test_single_prop(self):
        node = HTMLNode("div", props={"class": "container"})
        self.assertEqual(node.props_to_html(), ' class="container"')

    def test_multiple_props(self):
        node = HTMLNode("div", props={"class": "container", "id": "main"})
        self.assertEqual(node.props_to_html(), ' class="container" id="main"')

    def test_no_props(self):
        node = HTMLNode("div")
        self.assertEqual(node.props_to_html(), '')

    def test_leaf_node_to_html(self):
        from htmlnode import LeafNode
        node = LeafNode("p", "Hello, world!", props={"class": "text"})
        self.assertEqual(node.to_html(), '<p class="text">Hello, world!</p>')

    def test_leaf_node_no_tag(self):
        from htmlnode import LeafNode
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), 'Hello, world!')

    def test_leaf_node_no_value(self):
        from htmlnode import LeafNode
        with self.assertRaises(ValueError):
            node = LeafNode("p", None)
            node.to_html()

    def test_to_html_with_children(self):
        from htmlnode import ParentNode, LeafNode
        child1 = LeafNode("p", "Hello")
        child2 = LeafNode("p", "World")
        node = ParentNode("div", children=[child1, child2], props={"class": "container"})
        self.assertEqual(node.to_html(), '<div class="container"><p>Hello</p><p>World</p></div>')

    def test_parent_node_no_tag(self):
        from htmlnode import ParentNode, LeafNode
        child = LeafNode("p", "Hello")
        with self.assertRaises(ValueError):
            node = ParentNode(None, children=[child])
            node.to_html()

    def test_parent_node_no_children(self):
        from htmlnode import ParentNode
        with self.assertRaises(ValueError):
            node = ParentNode("div", children=None)
            node.to_html()

    def test_to_html_with_grandchildren(self):
        from htmlnode import ParentNode, LeafNode
        grandchild = LeafNode("span", "Grandchild")
        child = ParentNode("div", children=[grandchild])
        node = ParentNode("section", children=[child])
        self.assertEqual(node.to_html(), '<section><div><span>Grandchild</span></div></section>')
   

    

if __name__ == "__main__":
    unittest.main()