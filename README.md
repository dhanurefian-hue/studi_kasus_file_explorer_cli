# studi_kasus_file_explorer_cli


Implementasi sistem berkas virtual berbasis *Command-Line Interface* (CLI) menggunakan struktur data **Hash Table**, **B-Tree**, **Binary Search Tree (BST)**, dan **Directed Graph**.

> **Program Studi:** Sistem dan Teknologi Informasi  
> **Fakultas:** Fakultas Teknik — Universitas Negeri Jakarta  
> **Tahun:** 2026  

---

## Tim Penyusun

| Nama | NIM | Pembagian Modul |
| :--- | :---: | :--- |
| **Dhanu Refian Majid** | `15196250` | Binary Search Tree (BST), Directed Graph & Cycle Handling, REPL Parser, Eksperimen 1 |
| **Muhammad Fadhil** | `1519625061` | Hash Table (Separate Chaining & Rehashing), B-Tree (Split, Lazy Deletion, Range Search), Integrasi Backend CLI, Eksperimen 2 |

---

## Daftar Isi

- [1. Pendahuluan](#-1-pendahuluan)
  - [1.1 Latar Belakang](#11-latar-belakang)
  - [1.2 Rumusan Masalah](#12-rumusan-masalah)
  - [1.3 Tujuan](#13-tujuan)
- [2. Landasan Teori](#-2-landasan-teori)
- [3. Perancangan & Implementasi Sistem](#-3-perancangan--implementasi-sistem)
- [4. Pengujian Fungsional & Eksperimen](#-4-pengujian-fungsional--eksperimen)
  - [4.1 Pengujian Fungsional CLI](#41-pengujian-fungsional-cli)
  - [4.2 Eksperimen 1: Performa BST](#42-eksperimen-1-performa-bst)
  - [4.3 Eksperimen 2: Analisis Order B-Tree](#43-eksperimen-2-analisis-order-b-tree)
- [5. Kesimpulan & Saran](#-5-kesimpulan--saran)
- [6. Lampiran Kode & Log](#-6-lampiran-kode--log)

---

## 1. Pendahuluan

### 1.1 Latar Belakang
Pada sistem berkas virtual berbasis baris perintah (**CLI Virtual File Explorer**), pengelolaan struktur direktori, tautan simbolik (*symlink*), serta pencarian metadata berkas membutuhkan kombinasi struktur data yang tepat agar sistem tetap responsif seiring bertambahnya jumlah berkas dan folder:
- **Pencarian berdasarkan *path* absolut** membutuhkan akses langsung dengan kompleksitas waktu mendekati konstan $O(1)$.
- **Pencarian berdasarkan rentang ukuran berkas** membutuhkan indeks terurut yang mampu menyaring interval nilai tanpa memeriksa seluruh entri satu per satu.

### 1.2 Rumusan Masalah
1. Bagaimana merancang dan mengimplementasikan **Hash Table** berbasis *array* ukuran tetap dengan metode *separate chaining* serta mekanisme *resize* otomatis ketika $\text{load factor} > 0.75$ untuk memetakan *path* ke entri berkas?
2. Bagaimana merancang dan mengimplementasikan **B-Tree** beserta logika *split node*, *lazy deletion*, dan pencarian rentang (`find_range` / `find --size`) ke dalam antarmuka CLI?
3. Bagaimana pengaruh perbedaan nilai *order* pada B-Tree (`3`, `16`, dan `128`) terhadap jumlah *node* yang dikunjungi (`visited`) saat melakukan pencarian rentang?
4. Bagaimana mengintegrasikan struktur hierarki folder (BST), hubungan *containment* dan *symlink* pada Directed Graph, serta antarmuka REPL CLI menjadi satu sistem utuh?

### 1.3 Tujuan
- Mengimplementasikan struktur data **Hash Table** (bobot 15%) dengan *collision resolution* menggunakan *chaining* dan *resize* otomatis saat $\alpha > 0.75$.
- Mengimplementasikan struktur data **B-Tree** (bobot 20%) untuk pengindeksan ukuran berkas lengkap dengan operasi *split node*, *lazy deletion*, dan *range search*.
- Menganalisis performa traversal B-Tree melalui **Eksperimen 2** pada konfigurasi *order* `3`, `16`, dan `128` berdasarkan jumlah *node* yang dikunjungi.
- Menyediakan fondasi integrasi *backend* untuk digabungkan dengan modul Tree (BST), Directed Graph, dan antarmuka CLI tim.

---

## 2. Landasan Teori

### 2.1 Hash Table
**Hash Table** adalah struktur data berbasis pasangan kunci-nilai (*key-value*) yang memetakan kunci (*path* berkas) ke indeks *bucket* pada sebuah *array*. Ketika terjadi tabrakan indeks (*collision*), metode **separate chaining** menyimpan entri tersebut ke dalam rantai *linked list* pada *bucket* yang bersangkutan.

Load factor ($\alpha$) dirumuskan sebagai:

$$\alpha = \frac{n}{m}$$

dengan $n$ adalah jumlah elemen tersimpan dan $m$ adalah kapasitas *array bucket*. Ketika $\alpha > 0.75$, kapasitas *array* diperbesar dan seluruh entri di-*rehash* untuk mempertahankan kompleksitas pencarian rata-rata $O(1)$.

### 2.2 B-Tree
**B-Tree** adalah pohon pencarian seimbang multi-cabang (*multi-way balanced search tree*) dengan parameter *order* ($m$) yang menentukan batas maksimum anak dan kunci pada setiap *node*. Operasi utama yang diterapkan meliputi:
- **Split Node:** Memecah *node* penuh menjadi dua bagian dan mempromosikan kunci median ke *node* induk untuk menjaga keseimbangan tinggi pohon.
- **Lazy Deletion:** Menandai entri sebagai terhapus (*deleted*) tanpa merestrukturisasi pohon secara langsung agar penghapusan berjalan cepat dan entri terabaikan pada kueri berikutnya.
- **Range Search (`find_range`):** Penelusuran terurut pada interval kunci $[\text{low}, \text{high}]$ dengan hanya mengunjungi cabang yang beririsan dengan batas rentang tersebut.

### 2.3 Binary Search Tree (BST)
> *[Dalam pengerjaan oleh **Dhanu Refian Majid** — mencakup konsep BST untuk pengurutan entri per folder serta analisis tinggi pohon pada data terurut vs acak.]*

### 2.4 Directed Graph & Penanganan Cycle
> *[Dalam pengerjaan oleh **Dhanu Refian Majid** — mencakup pemodelan struktur folder sebagai graf berarah (edge containment dan symlink) serta mekanisme `visited` set untuk mencegah infinite loop saat traversal.]*

---

## 3. Perancangan & Implementasi Sistem

### 3.1 Modul Hash Table (`hash_table.py`)
Mengimplementasikan kelas `HashTable` menggunakan *array bucket* dengan *linked list node*:
- **Struktur Bucket & Node Chaining:** Setiap slot menyimpan kepala rantai *node* berisi pasangan `(path, value)` dan pointer ke *node* berikutnya.
- **`insert(path, value)`:** Menghitung indeks *hash*, memperbarui nilai jika *path* sudah ada, atau menyisipkan *node* baru. Jika `load_factor() > 0.75`, kapasitas digandakan dan seluruh elemen di-*rehash*.
- **`get(path)` & `remove(path)`:** Menelusuri rantai pada *bucket* terkait untuk membaca atau menghapus entri dengan kompleksitas rata-rata $O(1)$.
- **Pemantauan Statistik:** Menggunakan metode `load_factor()`, atribut `capacity`, dan `__len__()`.

### 3.2 Modul B-Tree (`btree.py`)
Mengimplementasikan kelas `BTree(order=...)` untuk mengindeks ukuran berkas (*integer* dalam byte) beserta metadata *path* berkas:
- **Struktur Node & Entri:** Setiap entri direpresentasikan oleh objek `BTreeEntry(key, value)` yang tersimpan terurut di dalam *node*.
- **Penyisipan & Split (`insert`):** Menempatkan ukuran berkas ke *leaf node* dan melakukan pemecahan *node* (*split*) secara rekursif ke atas saat kapasitas penuh.
- **Penghapusan (`delete`):** Menandai/menghapus entri ukuran berkas saat perintah `rm` dijalankan agar sinkron dengan Hash Table.
- **Pencarian Rentang (`find_range(low, high)`):** Mengembalikan tuple berisi daftar entri dalam interval $[\text{low}, \text{high}]$ beserta jumlah *node* yang dikunjungi (`visited`).

### 3.3 Integrasi Backend CLI (`main.py`) & Penyelesaian Kendala Teknis
Pada `main.py`, kedua modul diinisialisasi di dalam loop interaktif `vfs>` menggunakan `ht = HashTable()` dan `bt = BTree(order=16)` dengan perintah berikut:

| Perintah CLI | Fungsi |
| :--- | :--- |
| `put <path> <size>` | Menyimpan *path* ke `HashTable`, mengindeks ukuran ke `BTree`, dan menampilkan `load_factor`. |
| `get <path>` | Mengambil metadata berkas dari `HashTable` berdasarkan *path*. |
| `rm <path>` | Menghapus berkas dari `HashTable` dan menyinkronkan penghapusan pada `BTree`. |
| `find-size <min> <max>` | Menjalankan `bt.find_range(low, high)` dan menampilkan berkas dalam rentang beserta jumlah *node* dikunjungi. |
| `ht-stats` | Menampilkan jumlah elemen (`Size`), kapasitas (`Capacity`), dan rasio `Load Factor`. |
| `exit` / `quit` | Keluar dari antarmuka interaktif CLI. |

**Catatan Penyelesaian Kendala Teknis:**
1. Mengganti kerangka awal (`skeleton`) pada `main.py` dengan logika integrasi `HashTable` dan `BTree`.
2. Menyesuaikan direktori kerja ke folder `studi_kasus_file_explorer_cli` dan menggunakan launcher `py` di Windows agar modul lokal terbaca tanpa `ModuleNotFoundError`.
3. Memperbaiki `SyntaxError` di akhir berkas sehingga program berjalan lancar dengan `py -u main.py`.

### 3.4 Modul Tambahan (Tim)
- **Implementasi BST per Folder:** *[Akan dilengkapi oleh Dhanu Refian Majid]*
- **Implementasi Directed Graph & Traversal Anti-Cycle:** *[Akan dilengkapi oleh Dhanu Refian Majid]*
- **Loop REPL & Command Parser CLI:** *[Akan dilengkapi oleh Dhanu Refian Majid]*

---

## 4. Pengujian Fungsional & Eksperimen

### 4.1 Pengujian Fungsional CLI
Pengujian dilakukan melalui prompt `vfs>` (`py -u main.py`):
- **`put` & `ht-stats`:** Memperbarui jumlah elemen dan rasio `load_factor` secara *real-time*, termasuk memicu *resize* otomatis saat $\alpha > 0.75$.
- **`get`:** Mengembalikan metadata secara akurat untuk *path* terdaftar, serta menampilkan pesan `Path tidak ditemukan.` untuk *path* yang tidak ada.
- **`find-size`:** Mengembalikan daftar berkas secara terurut dalam batas minimum dan maksimum beserta jumlah *node* B-Tree yang dikunjungi.
- **`rm`:** Menghapus berkas dari `HashTable` dan `BTree` sehingga tidak lagi muncul pada kueri pencarian berikutnya.

### 4.2 Eksperimen 1: Performa BST
> *[Akan dilengkapi oleh **Dhanu Refian Majid** — perbandingan tinggi BST dan jumlah node yang dikunjungi untuk 1.000 nama berkas terurut vs acak.]*

### 4.3 Eksperimen 2: Analisis Order B-Tree
#### Skenario & Dataset
- **Dataset:** 200 entri berkas sintetis dengan kunci ukuran kelipatan 100 (`key = i * 100` untuk $i = 1 \dots 200$, rentang `100`–`20.000` byte) dan nilai `'/file_i.dat'`.
- **Konfigurasi Uji:** `order = 3`, `order = 16`, dan `order = 128`.
- **Kueri Pencarian:** `find_range(5000, 10000)`.

#### Hasil Rekapitulasi Node Dikunjungi (`visited`)

| Order B-Tree | Kapasitas Maks. Kunci/Node | Jumlah Data Uji | Rentang Pencarian (Byte) | Item Ditemukan | Node Dikunjungi (`visited`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **3** | 2 kunci | 200 | `5000 - 10000` | 51 | **59** |
| **16** | 15 kunci | 200 | `5000 - 10000` | 51 | **10** |
| **128** | 127 kunci | 200 | `5000 - 10000` | 51 | **3** |

#### Analisis Perbandingan & Trade-Off
1. **Konsistensi Keluaran:** Ketiga konfigurasi mengembalikan himpunan hasil yang identik, yaitu **51 entri** (`/file_50.dat` hingga `/file_100.dat`), membuktikan akurasi algoritma *insert*, *split*, dan *range search*.
2. **Penurunan Drastis Kunjungan Node:** Peningkatan *order* memangkas kunjungan *node* secara signifikan—dari **59 node** (`order=3`) turun **~83%** menjadi **10 node** (`order=16`), hingga hanya **3 node** (`order=128`) karena tinggi pohon menjadi jauh lebih rendah.
3. **Trade-Off Memori & Komputasi Internal:** Order besar meminimalkan perpindahan antar-*node* (unggul untuk I/O blok/disk), namun membutuhkan alokasi memori per *node* yang lebih besar dan lebih banyak perbandingan kunci di dalam satu *node*.

---

## 5. Kesimpulan & Saran

### 5.1 Kesimpulan
1. **Hash Table** berbasis *array* ukuran tetap dengan *separate chaining* dan *resize* otomatis ($\alpha > 0.75$) berhasil diintegrasikan untuk memetakan *path* berkas secara efisien.
2. **B-Tree** berhasil diimplementasikan dengan dukungan *split node*, penghapusan, dan *range search* (`find_range`) untuk pencarian berkas berdasarkan rentang ukuran.
3. Pada **Eksperimen 2** (200 data, kueri `find_range(5000, 10000)`), peningkatan *order* dari `3` $\rightarrow$ `16` $\rightarrow$ `128` menurunkan jumlah *node* yang dikunjungi dari `59` $\rightarrow$ `10` $\rightarrow$ `3` dengan akurasi hasil yang konsisten sebanyak 51 item.

### 5.2 Saran
1. Menambahkan mekanisme pembaruan otomatis pada entri `BTree` apabila perintah `put` dijalankan berulang kali pada *path* yang sama dengan ukuran baru.
2. Mengintegrasikan seluruh modul *backend* (`HashTable` dan `BTree`) dengan modul hierarki (BST, Directed Graph, dan parser CLI lengkap) serta menggabungkan hasil Eksperimen 1 dan Eksperimen 2 pada laporan akhir kelompok.

---

## 6. Lampiran Kode & Log

### Lampiran A: Kode Sumber Integrasi Backend (`main.py`)

```python
import sys
from hash_table import HashTable
from btree import BTree


def main():
    ht = HashTable()
    bt = BTree(order=16)
    print("CLI Virtual File Explorer - Backend Subsystem")
    print("Perintah tersedia: put <path> <size>, get <path>, rm <path>, find-size <min> <max>, ht-stats, exit")

    while True:
        try:
            line = input("vfs> ").strip()
            if not line:
                continue
            parts = line.split()
            cmd = parts[0].lower()

            if cmd in ["exit", "quit"]:
                break
            elif cmd == "put":
                if len(parts) < 3:
                    print("Penggunaan: put <path> <size_in_bytes>")
                    continue
                path, size = parts[1], int(parts[2])
                ht.insert(path, {"size": size})
                bt.insert(size, path)
                print(f"[OK] Tersimpan {path} ({size} B) | Load Factor: {ht.load_factor():.2f}")
            elif cmd == "get":
                if len(parts) < 2:
                    print("Penggunaan: get <path>")
                    continue
                val = ht.get(parts[1])
                if val is not None:
                    print(f"{parts[1]} -> {val}")
                else:
                    print("Path tidak ditemukan.")
            elif cmd == "rm":
                if len(parts) < 2:
                    print("Penggunaan: rm <path>")
                    continue
                val = ht.get(parts[1])
                if val is not None:
                    ht.remove(parts[1])
                    bt.delete(val["size"], parts[1])
                    print(f"[OK] Dihapus: {parts[1]}")
                else:
                    print("Path tidak ditemukan.")
            elif cmd == "find-size":
                if len(parts) < 3:
                    print("Penggunaan: find-size <min_bytes> <max_bytes>")
                    continue
                low, high = int(parts[1]), int(parts[2])
                results, visited = bt.find_range(low, high)
                print(f"Ditemukan {len(results)} berkas (Node dikunjungi: {visited}):")
                for item in results:
                    print(f" - {item.value} ({item.key} B)")
            elif cmd == "ht-stats":
                print(f"Size: {len(ht)} | Capacity: {ht.capacity} | Load Factor: {ht.load_factor():.2f}")
            else:
                print(f"Perintah tidak dikenal: {cmd}")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
```

### Lampiran B: Log Eksekusi Eksperimen 2 (B-Tree)

```text
=== Menjalankan Eksperimen 2: B-Tree Range Search (find_range(5000, 10000)) ===
Memasukkan 200 item data sintetis (ukuran 100 s.d. 20000 byte)...

[Uji 1] Order B-Tree = 3
Hasil Pencarian: 51 item ditemukan
Jumlah node dikunjungi (visited): 59

[Uji 2] Order B-Tree = 16
Hasil Pencarian: 51 item ditemukan
Jumlah node dikunjungi (visited): 10

[Uji 3] Order B-Tree = 128
Hasil Pencarian: 51 item ditemukan
Jumlah node dikunjungi (visited): 3

Kesimpulan Log: Perubahan order 3 -> 16 -> 128 menurunkan node traversal secara drastis (59 -> 10 -> 3) dengan akurasi 100% konsisten.
```
