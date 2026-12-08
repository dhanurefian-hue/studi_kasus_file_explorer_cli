class HashNode:
    """Node linked list untuk separate chaining di setiap bucket."""

    def __init__(self, path: str, node):
        self.path = path
        self.node = node
        self.next = None


class HashTable:
    """Hash table dengan separate chaining dan dynamic resize saat load_factor > 0.75."""

    LOAD_FACTOR_THRESHOLD = 0.75

    def __init__(self, capacity: int = 16):
        if capacity < 1:
            raise ValueError("Capacity harus minimal 1.")
        self.capacity = capacity
        self.buckets = [None] * self.capacity
        self.size = 0

    def _hash(self, path: str) -> int:
        """Menghasilkan indeks bucket untuk path (dinormalisasi agar konsisten)."""
        normalized = path.strip()
        if normalized != "/" and normalized.endswith("/"):
            normalized = normalized.rstrip("/")
        if not normalized:
            normalized = "/"

        # FNV-1a 32-bit hash untuk distribusi yang merata dan deterministik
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
        """Menghitung rasio jumlah elemen aktif terhadap kapasitas bucket."""
        return self.size / self.capacity

    def _resize(self, new_capacity: int) -> None:
        """Menggandakan kapasitas array bucket dan me-rehash seluruh node aktif."""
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
        """Menyimpan atau memperbarui pemetaan path -> Node."""
        key = self._normalize_path(path)

        # Cek jika path sudah ada -> update referensi Node tanpa menambah size
        idx = self._hash(key)
        current = self.buckets[idx]
        while current is not None:
            if current.path == key:
                current.node = node
                return
            current = current.next

        # Cek load factor sebelum menambah entry baru
        if (self.size + 1) / self.capacity > self.LOAD_FACTOR_THRESHOLD:
            self._resize(self.capacity * 2)
            idx = self._hash(key)

        new_entry = HashNode(key, node)
        new_entry.next = self.buckets[idx]
        self.buckets[idx] = new_entry
        self.size += 1

    def get(self, path: str):
        """Mengambil objek Node berdasarkan path, atau None jika tidak ditemukan."""
        key = self._normalize_path(path)
        idx = self._hash(key)
        current = self.buckets[idx]
        while current is not None:
            if current.path == key:
                return current.node
            current = current.next
        return None

    def remove(self, path: str) -> bool:
        """Menghapus entry berdasarkan path dari linked list bucket."""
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
