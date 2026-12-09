from bst import BST
class Node:
    def __init__(self, node_id, name, parent_id=None, is_dir=False, size=0, is_link=False, target_id=None):
        self.node_id = node_id
        self.name = name
        self.parent_id = parent_id
        self.is_dir = is_dir
        self.size = size
        self.is_link = is_link
        self.target_id = target_id
        self.children_bst = BST() if is_dir else None


class VFSGraph:
    def __init__(self):
        self.nodes = []
        self.adj = []
        self._create_root()

    def _create_root(self):
        root_id = len(self.nodes)  
        root = Node(root_id, "/", parent_id=None, is_dir=True)
        self.nodes.append(root)
        self.adj.append([])

    def add_node(self, parent_id, name, is_dir=False, size=0, is_link=False, target_id=None):
        if not self.is_valid_node(parent_id):
            return None
        parent_node = self.nodes[parent_id]
        if not parent_node.is_dir:
            return None
        if parent_node.children_bst.search(name) is not None:
            return None
        new_id = len(self.nodes)
        new_node = Node(new_id, name, parent_id=parent_id, is_dir=is_dir, size=size, is_link=is_link, target_id=target_id)
        self.nodes.append(new_node)
        self.adj.append([])
        self.adj[parent_id].append(new_id)

        parent_node.children_bst.insert(name, new_id)
        return new_node
        
    def is_valid_node(self, node_id):
        return node_id is not None and 0 <= node_id < len(self.nodes) and self.nodes[node_id] is not None
    def remove_node(self, target_id):
        if target_id == 0 or not self.is_valid_node(target_id):
            return False
        target_node = self.nodes[target_id]
        parent_id = target_node.parent_id

        if self.is_valid_node(parent_id):
            if target_id in self.adj[parent_id]:
                self.adj[parent_id].remove(target_id)
            parent_node = self.nodes[parent_id]
            if parent_node.children_bst is not None:
                parent_node.children_bst.delete(target_node.name)

        for child_id in list(self.adj[target_id]):
            self.remove_node(child_id)

        self.nodes[target_id] = None
        self.adj[target_id] = []
        return True

def traverse_graph(graph, current_id, in_path=None):
    
    if in_path is None:
        in_path = [False] * len(graph.nodes)

    if not graph.is_valid_node(current_id):
        print(f"ID {current_id} -> [BROKEN LINK]")
        return

    current_node = graph.nodes[current_id]
    if in_path[current_id]:
        print(f"[Cycle Terdeteksi di: {current_node.name}] - Traversal Dihentikan untuk cabang ini!")
        return

    in_path[current_id] = True
    if current_node.is_link:
        target_id = current_node.target_id
        if not graph.is_valid_node(target_id):
            print(f"Link '{current_node.name}' -> [BROKEN LINK] (Target ID {target_id} sudah dihapus)")
        else:
            target = graph.nodes[target_id]
            print(f"Link '{current_node.name}' -> mengarah ke '{target.name}'")
            traverse_graph(graph, target_id, in_path)  
        in_path[current_id] = False
        return

    print(f"Mengunjungi: {current_node.name}")

    for neighbor_id in graph.adj[current_id]:
        traverse_graph(graph, neighbor_id, in_path) 

    in_path[current_id] = False  
     