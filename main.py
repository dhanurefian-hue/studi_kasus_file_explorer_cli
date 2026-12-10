from hash_table import HashTable
from btree import BTree
from graph import VFSGraph, traverse_graph
from experiment import run_experiment_1, run_experiment_2


def get_current_path(vfs, current_dir_id):
    if current_dir_id == 0:
        return "/"
    parts = []
    curr = current_dir_id
    while curr is not None and curr != 0:
        node = vfs.nodes[curr]
        parts.append(node.name)
        curr = node.parent_id
    parts.reverse()
    return "/" + "/".join(parts)


def main():
    print("=== CLI Virtual File Explorer ===")
    ht = HashTable()
    bt = BTree(order=16)
    vfs = VFSGraph()         
    current_dir_id = 0        

    while True:
        try:
            cwd = get_current_path(vfs, current_dir_id)
            line = input(f"vfs:{cwd}> ").strip()
            if not line:
                continue
            if line == "exit":
                break

            parts = line.split()
            cmd = parts[0]

            if cmd == "mkdir":
                if len(parts) < 2:
                    print("Format: mkdir <nama_folder>")
                    continue
                name = parts[1]
                new_node = vfs.add_node(current_dir_id, name, is_dir=True)
                if new_node:
                    full_path = f"{cwd.rstrip('/')}/{name}"
                    ht.insert(full_path, "DIR")
                    print(f"Folder dibuat: {name}")
                else:
                    print(f"Gagal: '{name}' sudah ada atau nama tidak valid.")

            elif cmd == "touch":
                if len(parts) < 2:
                    print("Format: touch <nama_file> [ukuran_bytes]")
                    continue
                name = parts[1]
                size = int(parts[2]) if len(parts) > 2 else 0
                new_node = vfs.add_node(current_dir_id, name, is_dir=False, size=size)
                if new_node:
                    full_path = f"{cwd.rstrip('/')}/{name}"
                    ht.insert(full_path, str(size))
                    bt.insert(size, value=full_path)
                    print(f"File dibuat: {name} ({size} bytes)")
                else:
                    print(f"Gagal: '{name}' sudah ada di folder ini.")

            elif cmd == "ls":
                current_folder = vfs.nodes[current_dir_id]
                items = current_folder.children_bst.get_sorted_items()
                if not items:
                    print("(folder kosong)")
                else:
                    for name, node_id in items:
                        node = vfs.nodes[node_id]
                        if node.is_dir:
                            print(f"[DIR]  {node.name}/")
                        elif node.is_link:
                            print(f"[LINK] {node.name} -> target_id={node.target_id}")
                        else:
                            print(f"[FILE] {node.name} ({node.size} bytes)")

            elif cmd == "cd":
                if len(parts) < 2:
                    print("Format: cd <nama_folder | .. | />")
                    continue
                target = parts[1]
                if target == "/":
                    current_dir_id = 0
                elif target == "..":
                    parent_id = vfs.nodes[current_dir_id].parent_id
                    if parent_id is not None:
                        current_dir_id = parent_id
                else:
                    current_folder = vfs.nodes[current_dir_id]
                    target_id = current_folder.children_bst.search(target)
                    if target_id is not None and vfs.nodes[target_id].is_dir:
                        current_dir_id = target_id
                    else:
                        print(f"Folder tidak ditemukan: {target}")

            elif cmd == "ln":
                if len(parts) < 3:
                    print("Format: ln <nama_target_di_folder_ini> <nama_link>")
                    continue
                target_name, link_name = parts[1], parts[2]
                current_folder = vfs.nodes[current_dir_id]
                target_id = current_folder.children_bst.search(target_name)
                if target_id is None:
                    print(f"Target tidak ditemukan di folder ini: {target_name}")
                    continue
                link_node = vfs.add_node(current_dir_id, link_name, is_link=True, target_id=target_id)
                if link_node:
                    print(f"Symlink dibuat: {link_name} -> {target_name}")
                else:
                    print(f"Gagal membuat symlink '{link_name}' (nama sudah dipakai).")

            elif cmd == "tree":
                traverse_graph(vfs, current_dir_id)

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
                    print("Format: rm <nama_atau_path>")
                    continue
                target_arg = parts[1]
                current_folder = vfs.nodes[current_dir_id]
                target_id = current_folder.children_bst.search(target_arg)
                if target_id is not None:
                    full_path = f"{cwd.rstrip('/')}/{target_arg}"
                    old_val = ht.get(full_path)
                    vfs.remove_node(target_id)
                    ht.remove(full_path)
                    if old_val is not None and str(old_val).isdigit():
                        bt.delete(int(old_val), value=full_path)
                    print(f"Dihapus dari VFS: {target_arg}")
                else:
                    # Fallback jika user memasukkan full path untuk HashTable
                    old_val = ht.get(target_arg)
                    removed = ht.remove(target_arg)
                    if removed:
                        if old_val is not None and str(old_val).isdigit():
                            bt.delete(int(old_val), value=target_arg)
                        print(f"Dihapus: {target_arg}")
                    else:
                        print(f"Item tidak ditemukan: {target_arg}")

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
            elif cmd == "exp":
                run_experiment_1()
                run_experiment_2()
            else:
                print(f"Perintah tidak dikenal: {cmd}")
        except ValueError:
            print("Input ukuran/rentang harus berupa angka bulat.")
        except EOFError:
            break


if __name__ == "__main__":
    main()