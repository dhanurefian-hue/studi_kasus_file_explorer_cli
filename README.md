# studi_kasus_file_explorer_cli

Implementasi sistem berkas virtual berbasis *Command-Line Interface* (CLI) menggunakan struktur data **Hash Table**, **B-Tree**, **Binary Search Tree (BST)**, dan **Directed Graph**.

> **Program Studi:** Sistem dan Teknologi Informasi  
> **Fakultas:** Fakultas Teknik — Universitas Negeri Jakarta  
> **Tahun:** 2026

| Nama | NIM |
| :--- | :---: |
| **Dhanu Refian Majid** |`1519625059` |
| **Muhammad Fadhil** |`1519625061` |

---

## 1. Pendahuluan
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
Binary Search Tree (BST) adalah struktur data pohon berakar (rooted tree) berbasis node, di mana setiap node menyimpan sebuah kunci (nama berkas atau direktori) beserta referensi menuju anak kiri (left child) dan anak kanan (right child). BST mempertahankan sifat pengurutan berikut pada setiap node $u$:
  $$\text{kunci}(\text{left}(u)) < \text{kunci}(u) < \text{kunci}(\text{right}(u))$$

Sifat tersebut memungkinkan operasi pencarian (search), penyisipan (insert), dan penghapusan (delete) berjalan dengan kompleksitas waktu rata-rata $O(\log n)$ apabila pohon terbentuk secara seimbang. Selain itu, penelusuran in-order traversal (kiri $\rightarrow$ akar $\rightarrow$ kanan) secara alami menghasilkan daftar seluruh elemen di dalam suatu direktori dalam urutan leksikografis (alfabetis) tanpa memerlukan algoritma pengurutan tambahan. Namun, apabila data dimasukkan dalam keadaan sudah terurut, BST dapat mengalami degenerasi menjadi pohon miring (skewed tree) dengan tinggi $h = n$, sehingga kompleksitas operasinya menurun menjadi $O(n)$.
### 2.4 Directed Graph & Penanganan Cycle
Directed Graph (graf berarah) $G = (V, E)$ adalah struktur data non-linear yang tersusun atas himpunan simpul (vertices) $V$ dan himpunan sisi berarah (directed edges) $E \subseteq V \times V$. Pada Virtual File Explorer, setiap simpul $v \in V$ merepresentasikan entitas berkas, direktori, atau symbolic link, sedangkan setiap sisi berarah $(u, v) \in E$ merepresentasikan hubungan keanggotaan direktori (containment edge) maupun rujukan pintasan (symlink edge) dari tautan $u$ menuju target $v$.
- Deteksi Cycle dengan Backtracking (Recursion Stack): Penelusuran mencatat status simpul yang sedang aktif pada jalur rekursi saat ini menggunakan larik penanda in_path. Jika penelusuran menemukan simpul $v$ dengan kondisi $\text{in\_path}[v] = \text{True}$, siklus terdeteksi dan cabang penelusuran tersebut segera dihentikan untuk mencegah perulangan tak terbatas (infinite loop). Setelah seluruh tetangga suatu simpul selesai dikunjungi, statusnya dikembalikan menjadi $\text{in\_path}[u] = \text{False}$ (backtracking) agar struktur DAG tidak terdeteksi secara keliru sebagai siklus.
- Deteksi Broken Link: Apabila simpul target dari sebuah symbolic link telah dihapus (None) atau berada di luar rentang indeks yang valid, penelusuran menandai rujukan tersebut sebagai broken link tanpa menghentikan keseluruhan proses traversal.
---
## 3. Perancangan & Implementasi Sistem

### 3.1 Modul Hash Table
Mengimplementasikan kelas `HashTable` menggunakan *array bucket* dengan *linked list node*:
- **Struktur Bucket & Node Chaining:** Setiap slot menyimpan kepala rantai *node* berisi pasangan `(path, value)` dan pointer ke *node* berikutnya.
- **`insert(path, value)`:** Menghitung indeks *hash*, memperbarui nilai jika *path* sudah ada, atau menyisipkan *node* baru. Jika `load_factor() > 0.75`, kapasitas digandakan dan seluruh elemen di-*rehash*.
- **`get(path)` & `remove(path)`:** Menelusuri rantai pada *bucket* terkait untuk membaca atau menghapus entri dengan kompleksitas rata-rata $O(1)$.
- **Pemantauan Statistik:** Menggunakan metode `load_factor()`, atribut `capacity`, dan `__len__()`.

### 3.2 Modul B-Tree
Mengimplementasikan kelas `BTree(order=...)` untuk mengindeks ukuran berkas (*integer* dalam byte) beserta metadata *path* berkas:
- **Struktur Node & Entri:** Setiap entri direpresentasikan oleh objek `BTreeEntry(key, value)` yang tersimpan terurut di dalam *node*.
- **Penyisipan & Split (`insert`):** Menempatkan ukuran berkas ke *leaf node* dan melakukan pemecahan *node* (*split*) secara rekursif ke atas saat kapasitas penuh.
- **Penghapusan (`delete`):** Menandai/menghapus entri ukuran berkas saat perintah `rm` dijalankan agar sinkron dengan Hash Table.
- **Pencarian Rentang (`find_range(low, high)`):** Mengembalikan tuple berisi daftar entri dalam interval $[\text{low}, \text{high}]$ beserta jumlah *node* yang dikunjungi (`visited`).
  
### 3.3 Integrasi Backend CLI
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
### 3.4 Modul Tambahan
#### Skenario & Dataset
- **Dataset:** 200 entri berkas sintetis dengan kunci ukuran kelipatan 100 (`key = i * 100` untuk $i = 1 \dots 200$, rentang `100`–`20.000` byte) dan nilai `'/file_i.dat'`.
- **Konfigurasi Uji:** `order = 3`, `order = 16`, dan `order = 128`.
- **Kueri Pencarian:** `find_range(5000, 10000)`.

---

## 4. Pengujian Fungsional & Eksperimen

### 4.1 Pengujian Fungsional CLI
Pengujian dilakukan melalui prompt `vfs>` (`py -u main.py`):
- **`put` & `ht-stats`:** Memperbarui jumlah elemen dan rasio `load_factor` secara *real-time*, termasuk memicu *resize* otomatis saat $\alpha > 0.75$.
- **`get`:** Mengembalikan metadata secara akurat untuk *path* terdaftar, serta menampilkan pesan `Path tidak ditemukan.` untuk *path* yang tidak ada.
- **`find-size`:** Mengembalikan daftar berkas secara terurut dalam batas minimum dan maksimum beserta jumlah *node* B-Tree yang dikunjungi.
- **`rm`:** Menghapus berkas dari `HashTable` dan `BTree` sehingga tidak lagi muncul pada kueri pencarian berikutnya.

### 4.2 Eksperimen 1: Performa BST
### Eksperimen 1: Perbandingan Tinggi Pohon & Node Dikunjungi pada BST (Terurut vs. Acak)

#### Skenario & Dataset
- **Dataset:** 1.000 nama berkas sintetis terformat (`file_0000.txt` hingga `file_0999.txt`) dengan indeks unik $0 \dots 999$.
- **Konfigurasi Uji:**
  1. **Penyisipan Terurut (*Sorted Insert*):** Seluruh 1.000 nama dimasukkan secara berurutan menaik ($A \rightarrow Z$).
  2. **Penyisipan Acak (*Random Insert*):** Seluruh 1.000 nama diacak terlebih dahulu (*shuffle* dengan *seed* tetap `42`) sebelum dimasukkan ke dalam pohon.
- **Kueri Pencarian:** Pencarian seluruh 1.000 kunci untuk memperoleh rata-rata kunjungan *node*, serta pengujian kasus terburuk pada elemen terakhir (`file_0999.txt`).

#### Hasil Rekapitulasi Tinggi BST & Node Dikunjungi (`visited`)

| Pola Penyisipan Data | Jumlah Data Uji | Tinggi Pohon BST ($h$) | Kunjungan Kasus Terburuk (`file_0999.txt`) | Rata-Rata Node Dikunjungi (1.000 Kueri) | Kompleksitas Empiris |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Terurut (*Sorted*)** | 1.000 | **1.000** | **1.000** | **500,50** | $O(n)$ (Linear) |
| **Acak (*Random*)** | 1.000 | **22** | **14** | **12,18** | $O(\log n)$ (Logaritmik) |

#### Analisis Perbandingan & Trade-Off
1. **Degenerasi Pohon pada Data Terurut (*Skewed Tree*):** Ketika 1.000 nama dimasukkan secara terurut dari kecil ke besar, setiap kunci baru selalu lebih besar daripada *node* sebelumnya sehingga hanya ditempatkan pada cabang kanan (`right child`). Struktur BST merosot menjadi rantai linear menyerupai *linked list* dengan tinggi maksimum $h = n = \mathbf{1.000}$, mengakibatkan rata-rata pencarian membutuhkan $\frac{n+1}{2} = \mathbf{500,50}$ kunjungan *node* ($O(n)$).
2. **Efisiensi Pencarian pada Data Acak:** Pengacakan urutan penyisipan mendistribusikan kunci secara relatif merata ke cabang kiri dan kanan. Tinggi pohon menyusut drastis sebesar **97,8%** menjadi hanya **22 tingkat** (mendekati batas teoritis optimal $\lceil \log_2(1001) \rceil = 10$), sehingga rata-rata kunjungan *node* turun menjadi **12,18 node** ($O(\log n)$).
3. **Trade-Off Implementasi Tanpa Self-Balancing:** BST standar tanpa mekanisme penyeimbang otomatis (seperti AVL atau Red-Black Tree) memiliki overhead memori kecil dan logika penyisipan sederhana, namun rentan terhadap penurunan performa drastis apabila pengguna membuat berkas berpola nama sekuensial secara berurutan (misalnya `log_001.txt`, `log_002.txt`, dan seterusnya).

---

### Eksperimen 2: Perbandingan Jumlah Node Dikunjungi pada B-Tree (`order = 3, 16, 128`)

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


