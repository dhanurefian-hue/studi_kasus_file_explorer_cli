class HashNode:
    def __init__(self, path: str, node):
        self.path = path
        self.node = node
        self.next = None


class HashTable:
    LOAD_FACTOR_THRESHOLD = 0.75

    def __init__(self, capacity: int = 16):
        if capacity < 1:
            raise ValueError("Capacity harus minimal 1.")
        self.capacity = capacity
        self.buckets = [None] * self.capacity
        self.size = 0

    def _hash(self, path: str) -> int:
        normalized = path.strip()
        if normalized != "/" and normalized.endswith("/"):
            normalized = normalized.rstrip("/")
        if not normalized:
            normalized = "/"

        h = 0x811C9DC5
        for ch in normalized.encode("utf-8"):
            h ^= ch
            h = (h * 0x01000193) & 0xFFFFFFFF
        return h % self.capacity

    @staticmethod
    def _normalize_path(path: str) -> str:
        normalized = path.strip()
        if normalized != "/" and normalized.endswith("/"):
            normalized = normalized.rstrip("/")
        return normalized or "/"

    def load_factor(self) -> float:
        return self.size / self.capacity

    def _resize(self, new_capacity: int) -> None:
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = [None] * self.capacity
        self.size = 0

        for head in old_buckets:
            current = head
            while current is not None:
                next_node = current.next
                self.insert(current.path, current.node)
                current = next_node

    def insert(self, path: str, node) -> None:
        key = self._normalize_path(path)

        idx = self._hash(key)
        current = self.buckets[idx]
        while current is not None:
            if current.path == key:
                current.node = node
                return
            current = current.next

        if (self.size + 1) / self.capacity > self.LOAD_FACTOR_THRESHOLD:
            self._resize(self.capacity * 2)
            idx = self._hash(key)

        new_entry = HashNode(key, node)
        new_entry.next = self.buckets[idx]
        self.buckets[idx] = new_entry
        self.size += 1

    def get(self, path: str):
        key = self._normalize_path(path)
        idx = self._hash(key)
        current = self.buckets[idx]
        while current is not None:
            if current.path == key:
                return current.node
            current = current.next
        return None

    def remove(self, path: str) -> bool:
        key = self._normalize_path(path)
        idx = self._hash(key)
        current = self.buckets[idx]
        prev = None

        while current is not None:
            if current.path == key:
                if prev is None:
                    self.buckets[idx] = current.next
                else:
                    prev.next = current.next
                self.size -= 1
                return True
            prev = current
            current = current.next
        return False

    def __contains__(self, path: str) -> bool:
        return self.get(path) is not None

    def __len__(self) -> int:
        return self.size
