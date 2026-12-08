class BTreeEntry:
    def __init__(self, key: int, value=None, is_deleted: bool = False):
        self.key = key
        self.value = value
        self.is_deleted = is_deleted

    def __repr__(self) -> str:
        status = " [DELETED]" if self.is_deleted else ""
        return f"BTreeEntry(key={self.key}, value={self.value}{status})"


class BTreeNode:
    def __init__(self, order: int, is_leaf: bool = True):
        if order < 3:
            raise ValueError("Order B-Tree minimal 3.")
        self.order = order
        self.is_leaf = is_leaf
        self.entries: list[BTreeEntry] = []
        self.children: list["BTreeNode"] = []


class BTree:
    def __init__(self, order: int = 3):
        if order < 3:
            raise ValueError("Order B-Tree minimal 3.")
        self.order = order
        self.max_keys = order - 1
        self.root = BTreeNode(order=order, is_leaf=True)

    def insert(self, key: int, value=None) -> None:
        root = self.root
        if len(root.entries) == self.max_keys:
            new_root = BTreeNode(order=self.order, is_leaf=False)
            new_root.children.append(root)
            self._split_child(new_root, 0)
            self.root = new_root
            self._insert_non_full(new_root, key, value)
        else:
            self._insert_non_full(root, key, value)

    def _split_child(self, parent: BTreeNode, child_idx: int) -> None:
        full_child = parent.children[child_idx]
        mid_idx = len(full_child.entries) // 2
        median_entry = full_child.entries[mid_idx]

        right_node = BTreeNode(order=self.order, is_leaf=full_child.is_leaf)
        right_node.entries = full_child.entries[mid_idx + 1 :]
        full_child.entries = full_child.entries[:mid_idx]

        if not full_child.is_leaf:
            right_node.children = full_child.children[mid_idx + 1 :]
            full_child.children = full_child.children[: mid_idx + 1]

        parent.entries.insert(child_idx, median_entry)
        parent.children.insert(child_idx + 1, right_node)

    def _insert_non_full(self, node: BTreeNode, key: int, value) -> None:
        idx = 0
        while idx < len(node.entries) and key > node.entries[idx].key:
            idx += 1

        if (
            idx < len(node.entries)
            and node.entries[idx].key == key
            and node.entries[idx].is_deleted
        ):
            node.entries[idx].is_deleted = False
            if value is not None:
                node.entries[idx].value = value
            return

        if node.is_leaf:
            node.entries.insert(idx, BTreeEntry(key=key, value=value, is_deleted=False))
        else:
            if len(node.children[idx].entries) == self.max_keys:
                self._split_child(node, idx)
                if key > node.entries[idx].key:
                    idx += 1
            self._insert_non_full(node.children[idx], key, value)

    def delete(self, key: int, value=None) -> int:
        current = self.root
        marked_count = 0

        while current is not None:
            idx = 0
            while idx < len(current.entries) and key > current.entries[idx].key:
                idx += 1

            scan = idx
            while scan < len(current.entries) and current.entries[scan].key == key:
                entry = current.entries[scan]
                if not entry.is_deleted and (value is None or entry.value == value):
                    entry.is_deleted = True
                    marked_count += 1
                scan += 1

            if current.is_leaf:
                break
            current = current.children[idx]

        return marked_count

    def find_exact(self, key: int) -> tuple[list[BTreeEntry], int]:
        return self.find_range(min_key=key, max_key=key)

    def find_range(
        self, min_key: int | None = None, max_key: int | None = None
    ) -> tuple[list[BTreeEntry], int]:
        matches: list[BTreeEntry] = []
        visited_nodes = 0

        def _search(node: BTreeNode) -> None:
            nonlocal visited_nodes
            if node is None:
                return
            visited_nodes += 1

            num_keys = len(node.entries)
            for i in range(num_keys):
                entry = node.entries[i]

                if not node.is_leaf and (min_key is None or entry.key >= min_key):
                    _search(node.children[i])

                in_lower = min_key is None or entry.key >= min_key
                in_upper = max_key is None or entry.key <= max_key

                if in_lower and in_upper and not entry.is_deleted:
                    matches.append(entry)

                if max_key is not None and entry.key > max_key:
                    return

            if not node.is_leaf:
                last_key = node.entries[-1].key if num_keys > 0 else None
                if max_key is None or last_key is None or last_key <= max_key:
                    _search(node.children[num_keys])

        _search(self.root)
        return matches, visited_nodes
