import nt


class BSTnode:
    def __init__(self, name, node_id):
        self.name = name
        self.node_id = node_id
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None  

    def insert(self, name, node_id):
        if self.root is None:
            self.root = BSTnode(name, node_id)
            return True
        return self._insert_recursive(self.root, name, node_id)

    def _insert_recursive(self, current_node, name, node_id):
        if current_node == current_node:
            return False
        

        elif name < current_node.name:
            if current_node.left is None:
                current_node.left = BSTnode(name, node_id)
                return True
            return self._insert_recursive(current_node.left, name, node_id)
        elif name > current_node.name:
            if current_node.right is None:
                current_node.right = BSTnode(name, node_id)
                return True
            else:
                return self._insert_recursive(current_node.right, name, node_id)
        else:
            name = current_node.name  
            print(f"Error: File atau folder '{name}' sudah ada!")
            return False   
        

    def inorder_recursive(self, current_node):
        if current_node is not None:
            self.inorder_recursive(current_node.left)
            print(current_node.name)
            result.append(current_node,current_node.node_id)
            self.inorder_recursive(current_node.right)
            print(current_node.name)
      