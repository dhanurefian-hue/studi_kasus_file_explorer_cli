
class Node:
    def __init__(self, node_id, name, is_dir=False, size=0, is_link=False, target_id=None):
        self.node_id = node_id
        self.name = name
        self.is_dir = is_dir
        self.size = size
        self.is_link = is_link
        self.target_id = target_id


class VFSGraph:
    def __init__(self):
        self.nodes = []
        self.adj = []
        self._create_root()

    def _create_root(self):
        root_id = len(self.nodes)  # Indeks 0 untuk root "/"
        root = Node(root_id, "/", is_dir=True)
        self.nodes.append(root)
        self.adj.append([])

    def add_node(self, parent_id, name, is_dir=False, size=0, is_link=False, target_id=None):
        new_id = len(self.nodes)
        new_node = Node(new_id, name, is_dir, size, is_link, target_id)
        self.nodes.append(new_node)
        self.adj.append([])
        self.adj[parent_id].append(new_id)
        return new_node
    def is_valid_node(self, node_id):
        return node_id is not None and 0 <= node_id < len(self.nodes) and self.nodes[node_id] is not None

def traverse_graph(graph, current_id, visited=None):
    
    if visited is None:
        visited = [False] * len(graph.nodes)

    if not graph.is_valid_node(current_id):
        print(f"ID {current_id} -> [BROKEN LINK]")
        return
    
    current_node = graph.nodes[current_id]
    if visited[current_id]:
        print(f"[Cycle Terdeteksi di: {current_node.name}] - Traversal Dihentikan untuk cabang ini!")
        return 

    visited[current_id] = True
    if current_node.is_link:
        target_id = current_node.target_id
        if not graph.is_valid_node(target_id):
            print(f"Link '{current_node.name}' -> [BROKEN LINK] (Target ID {current_node.target_id} sudah dihapus)")
        else:
            target = graph.nodes[target_id]
            print(f"Link '{current_node.name}' -> mengarah ke '{target.name}'")
            
            traverse_graph(graph,target_id, visited)
        return
    print(f"Mengunjungi: {current_node.name}")

    for neighbor_id in graph.adj[current_id]:
        traverse_graph(graph, neighbor_id, visited)
     