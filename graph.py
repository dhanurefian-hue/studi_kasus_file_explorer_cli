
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

    def add_node(self, parent_id, name, is_dir=False, size=0):
        new_id = len(self.nodes)
        new_node = Node(new_id, name, is_dir, size)
        self.nodes.append(new_node)
        self.adj.append([])
        self.adj[parent_id].append(new_id)
        return new_node

def traverse_graph(graph, current_id, visited=None):
    
    if visited is None:
        visited = set()

    if current_id not in graph.nodes:
        print(f"ID {current_id} -> [BROKEN LINK]")
        return
    
    current_node = graph.nodes[current_id]
    if current_node in visited:
        print(f"[Cycle Terdeteksi di: {current_node.name}] - Traversal Dihentikan untuk cabang ini!")
        return 

    visited.add(current_node)
    if current_node.is_link:
        
        if current_node.target_id not in graph.nodes:
            print(f"Link '{current_node.name}' -> [BROKEN LINK] (Target ID {current_node.target_id} sudah dihapus)")
        else:
            target = graph.nodes[current_node.target_id]
            print(f"Link '{current_node.name}' -> mengarah ke '{target.name}'")
            
            traverse_graph(graph, current_node.target_id, visited)
        return


    for neighbor_id in graph.adj.get(current_id, []):
        traverse_graph(graph,neighbor_id, visited)
      
     