from hash_table import HashTable
from btree import BTree
from bst import BST
from graph import Graph

def main():
    print("=== CLI Virtual File Explorer ===")
    while True:
        try:
            line = input("vfs> ").strip()
            if not line:
                continue
            if line == "exit":
                break
                
            parts = line.split()
            cmd = parts[0]
            
            if cmd == "mkdir":
                folder_name = parts[1] if len(parts) > 1 else ""
                print(f"[LOG] Perintah mkdir dipanggil untuk folder: {folder_name}")
            elif cmd == "ls":
                print("[LOG] Menampilkan isi folder...")
            else:
                print(f"Perintah tidak dikenal: {cmd}")
        except EOFError:
            break

if __name__ == "__main__":
    main()
    