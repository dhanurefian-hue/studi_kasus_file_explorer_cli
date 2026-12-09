import random
import sys
import time
from bst import BST
from btree import BTree

# Naikkan batas rekursi Python karena BST dari 1.000 data terurut memiliki kedalaman 1.000
sys.setrecursionlimit(2500)


def get_bst_height(node):
    if node is None:
        return 0
    left_h = get_bst_height(node.left)
    right_h = get_bst_height(node.right)
    return 1 + max(left_h, right_h)


def search_bst_with_count(bst, target_name):
    current = bst.root
    visited_nodes = 0
    while current is not None:
        visited_nodes += 1
        if target_name == current.name:
            return current.node_id, visited_nodes
        elif target_name < current.name:
            current = current.left
        else:
            current = current.right
    return None, visited_nodes


def run_experiment_1():
    print("=================================================================")
    print("EKSPERIMEN 1: BST (1.000 NAMA TERURUT VS. ACAK)")
    print("=================================================================")
    n = 1000
    sorted_names = [f"file_{i:04d}.txt" for i in range(n)]

    random_names = list(sorted_names)
    random.seed(42)  # Seed tetap agar hasil pengujian konsisten
    random.shuffle(random_names)

    # Skenario A: Insert 1.000 nama secara TERURUT (Degenerate / Skewed Tree)
    bst_sorted = BST()
    t0 = time.perf_counter()
    for idx, name in enumerate(sorted_names):
        bst_sorted.insert(name, idx)
    t_insert_sorted = (time.perf_counter() - t0) * 1000
    height_sorted = get_bst_height(bst_sorted.root)

    # Skenario B: Insert 1.000 nama secara ACAK (Balanced-like Tree)
    bst_random = BST()
    t1 = time.perf_counter()
    for idx, name in enumerate(random_names):
        bst_random.insert(name, idx)
    t_insert_random = (time.perf_counter() - t1) * 1000
    height_random = get_bst_height(bst_random.root)

    # Uji pencarian pada kasus terburuk (elemen terakhir: file_0999.txt) dan rata-rata semua 1.000 nama
    target_worst = "file_0999.txt"
    _, vis_worst_sorted = search_bst_with_count(bst_sorted, target_worst)
    _, vis_worst_random = search_bst_with_count(bst_random, target_worst)

    total_vis_sorted = sum(search_bst_with_count(bst_sorted, name)[1] for name in sorted_names)
    total_vis_random = sum(search_bst_with_count(bst_random, name)[1] for name in sorted_names)
    avg_vis_sorted = total_vis_sorted / n
    avg_vis_random = total_vis_random / n

    print(f"{'Metrik Pengujian':<36} | {'Insert Terurut':<16} | {'Insert Acak':<16}")
    print("-" * 74)
    print(f"{'Waktu Insert 1.000 Nama (ms)':<36} | {t_insert_sorted:<16.3f} | {t_insert_random:<16.3f}")
    print(f"{'Tinggi Pohon BST (Height)':<36} | {height_sorted:<16} | {height_random:<16}")
    print(f"{'Node Dikunjungi (Cari file_0999)':<36} | {vis_worst_sorted:<16} | {vis_worst_random:<16}")
    print(f"{'Rata-rata Node Dikunjungi (1000x)':<36} | {avg_vis_sorted:<16.2f} | {avg_vis_random:<16.2f}")



def run_experiment_2():
    print("\n=================================================================")
    print("EKSPERIMEN 2: B-TREE FIND (ORDER 3, 16, DAN 128)")
    print("=================================================================")
    n = 1000
    orders = [3, 16, 128]

    # Siapkan 1.000 data ukuran file (misal kelipatan 10 bytes: 10, 20, ..., 10000)
    dataset = [(i * 10, f"/dir/file_{i:04d}.bin") for i in range(1, n + 1)]
    # Target pencarian: rentang ukuran tertentu dan pencarian tepat (exact find)
    exact_size = 7500
    range_low, range_high = 4000, 4500

    print(f"{'Order':<8} | {'Visited (Exact 7500 B)':<24} | {'Visited (Range 4000-4500 B)':<28} | {'Waktu Find Range (ms)':<20}")
    print("-" * 88)

    for order in orders:
        bt = BTree(order=order)
        for size_val, path_val in dataset:
            bt.insert(size_val, value=path_val)

        # 1. Exact find (low == high)
        _, visited_exact = bt.find_range(exact_size, exact_size)

        # 2. Range find (4000 s.d. 4500 bytes)
        t0 = time.perf_counter()
        matches, visited_range = bt.find_range(range_low, range_high)
        t_find = (time.perf_counter() - t0) * 1000

        print(f"{order:<8} | {visited_exact:<24} | {visited_range:<28} | {t_find:<20.4f}")


if __name__ == "__main__":
    run_experiment_1()
    run_experiment_2()