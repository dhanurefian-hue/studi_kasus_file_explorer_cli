class GraphNode:
    def __init__(self, path):
        self.path = path
        
        self.edges = []

def traverse_graph(current_node, visited=None):
    
    if visited is None:
        visited = set()
        
    
    if current_node in visited:
        print(f"[Cycle Terdeteksi di: {current_node.path}] - Traversal Dihentikan untuk cabang ini!")
        return 

    visited.add(current_node)
   
    print(f"Mengunjungi: {current_node.path}")
    
    
    for neighbor in current_node.edges:
        traverse_graph(neighbor, visited)
      
    if target_node is None:
        print(f"{link_name} -> [BROKEN LINK]") 