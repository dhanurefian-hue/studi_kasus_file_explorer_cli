class BSTnode:
    def __init__(self, name):
        self.name= name
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None  

    def insert(self, name):
        if self.root is None:
            self.root = BSTnode(name)
        else:
            self._insert_recursive(self.root, name)
        
    

    def _insert_recursive(self, current_node, name):
        if name < current_node.name:
            if current_node.left is None:
                current_node.left = BSTnode(name)
            else:
                self._insert_recursive(current_node.left, name)
        elif name > current_node.name:
            if current_node.right is None:
                current_node.right = BSTnode(name)
            else:
                self._insert_recursive(current_node.right, name)
        else:
            name = current_node.name  
            print(f"Error: File atau folder '{name}' sudah ada!")
            return False   
        

    def inorder(self, current_node):
        if current_node is not None:
    
            self.inorder(current_node.left)
            print(current_node.name)
        else:
            self.inorder(current_node.right)
            print(current_node.name)
      