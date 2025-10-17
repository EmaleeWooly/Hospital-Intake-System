class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None

class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, employee_name, side):
        def find_node(node):
            if node is None:
                return None
            if node.name == parent_name:
                return node
            return find_node(node.left) or find_node(node.right)

        parent = find_node(self.root)
        if not parent:
            print(f"Error: Parent '{parent_name}' not found.")
            return False

        new_node = DoctorNode(employee_name)
        if side == "left":
            if parent.left is None:
                parent.left = new_node
                return True
            else:
                print(f"Error: '{parent_name}' already has a left report.")
        elif side == "right":
            if parent.right is None:
                parent.right = new_node
                return True
            else:
                print(f"Error: '{parent_name}' already has a right report.")
        else:
            print("Error: Side must be 'left' or 'right'.")
        return False

    def preorder(self, node):
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node):
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]
    
# Test your DoctorTree and DoctorNode classes here
if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Wooldridge")
    tree.insert("Dr. Wooldridge", "Dr. Goldsmith", "right")
    tree.insert("Dr. Wooldridge", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print("Preorder:", tree.preorder(tree.root))
    print("Inorder:", tree.inorder(tree.root))
    print("Postorder:", tree.postorder(tree.root))