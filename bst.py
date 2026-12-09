
class BSTNode:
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
            self.root = BSTNode(name, node_id)
            return True
        return self._insert_recursive(self.root, name, node_id)

    def _insert_recursive(self, current_node, name, node_id):
        if name == current_node.name:
            return False
        elif name < current_node.name:
            if current_node.left is None:
                current_node.left = BSTNode(name, node_id)
                return True
            return self._insert_recursive(current_node.left, name, node_id)
        else:
            if current_node.right is None:
                current_node.right = BSTNode(name, node_id)
                return True
            return self._insert_recursive(current_node.right, name, node_id)
    def search(self, name):
        return self._search_recursive(self.root, name)

    def _search_recursive(self, current, name):
        if current is None:
            return None
        if name == current.name:
            return current.node_id
        elif name < current.name:
            return self._search_recursive(current.left, name)
        else:
            return self._search_recursive(current.right, name)
        
    def get_sorted_items(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result
        

    def _inorder_recursive(self, current_node, result):
        if current_node is not None:
            self._inorder_recursive(current_node.left, result)
            result.append((current_node.name, current_node.node_id))
            self._inorder_recursive(current_node.right, result)
            
    def delete(self, name):
        self.root = self._delete_recursive(self.root, name)

    def _delete_recursive(self, current, name):
        if current is None:
            return None

        if name < current.name:
            current.left = self._delete_recursive(current.left, name)
        elif name > current.name:
            current.right = self._delete_recursive(current.right, name)
        else:
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left

            successor = self._find_min(current.right)
            current.name = successor.name
            current.node_id = successor.node_id
            current.right = self._delete_recursive(current.right, successor.name)
        return current
    
    def _find_min(self, current):
        while current.left is not None:
            current = current.left
        return current