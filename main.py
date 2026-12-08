from hash_table import HashTable
from btree import BTree
from bst import BST
from graph import Graph


def main():
    print("=== CLI Virtual File Explorer ===")
    ht = HashTable()
    bt = BTree(order=16)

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
            elif cmd == "put":
                if len(parts) < 3:
                    print("Format: put <path> <ukuran>")
                    continue
                path = parts[1]
                value_raw = parts[2]
                ht.insert(path, value_raw)
                if value_raw.isdigit():
                    bt.insert(int(value_raw), value=path)
                print(
                    f"Tersimpan: {path} -> {value_raw} "
                    f"(load_factor: {ht.load_factor():.2f})"
                )
            elif cmd == "get":
                if len(parts) < 2:
                    print("Format: get <path>")
                    continue
                path = parts[1]
                result = ht.get(path)
                if result is not None:
                    print(f"Ditemukan [{path}]: {result}")
                else:
                    print(f"Path tidak ditemukan: {path}")
            elif cmd == "rm":
                if len(parts) < 2:
                    print("Format: rm <path>")
                    continue
                path = parts[1]
                old_val = ht.get(path)
                removed = ht.remove(path)
                if removed:
                    if old_val is not None and str(old_val).isdigit():
                        bt.delete(int(old_val), value=path)
                    print(f"Dihapus: {path}")
                else:
                    print(f"Path tidak ditemukan: {path}")
            elif cmd == "find-size":
                if len(parts) < 3:
                    print("Format: find-size <min_bytes> <max_bytes>")
                    continue
                low, high = int(parts[1]), int(parts[2])
                matches, visited = bt.find_range(low, high)
                print(f"Ditemukan {len(matches)} item (visited: {visited} node):")
                for item in matches:
                    print(f"  - {item.value} ({item.key} bytes)")
            elif cmd == "ht-stats":
                print(
                    f"Size: {len(ht)} | Capacity: {ht.capacity} | "
                    f"Load Factor: {ht.load_factor():.2f}"
                )
            else:
                print(f"Perintah tidak dikenal: {cmd}")
        except ValueError:
            print("Input ukuran/rentang harus berupa angka bulat.")
        except EOFError:
            break


if __name__ == "__main__":
    main()
