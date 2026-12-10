# AI Usage Disclosure

## 1. Informasi Proyek
- **Judul Proyek:** CLI-Based Virtual File Explorer (Virtual File System)
- **Mata Kuliah / Topik:** Struktur Data & Algoritma (Implementasi Murni Tanpa Built-in Map/Set/Sort)
- **Alat AI yang Digunakan:** Google Gemini (Guided Learning)

---

## 2. Ringkasan Penggunaan AI
Penggunaan kecerdasan buatan (AI) dalam pengerjaan proyek ini difokuskan sebagai **asisten pembelajaran (*tutoring*), peninjau logika kode (*code reviewer*), dan penyusun format dokumentasi**, sementara perancangan arsitektur, penulisan kode, *debugging* mandiri, serta pengujian dilakukan oleh anggota kelompok.

| Area / Komponen | Jenis Bantuan AI | Tingkat Kontribusi AI | Verifikasi & Tindakan Kelompok |
| :--- | :--- | :---: | :--- |
| **Struktur Data BST (`bst.py`)** | Penjelasan analogi `BSTNode` & `BST`, alur rekursi *in-order traversal*, serta peninjauan logika `insert`, `search`, dan `delete` (kasus 0, 1, dan 2 anak). | Rendah (Konseptual & Review) | Menulis kode `BSTNode` dan `BST` secara mandiri, menambahkan penyimpanan `node_id`, serta menguji pengurutan nama file untuk perintah `ls`. |
| **Directed Graph (`graph.py`)** | Peninjauan migrasi struktur dari `dict`/`set` ke `list` berbasis indeks, serta diskusi penanganan *broken link* dan deteksi *cycle* menggunakan array `in_path`. | Rendah – Sedang (Review & Hint) | Mengimplementasikan `VFSGraph`, menulis logika `add_node`, `remove_node`, dan `traverse_graph`, serta memperbaiki bug `AttributeError` dan parameter rekursi secara mandiri. |
| **Integrasi Struktur Data (`Node` & `VFSGraph`)** | Diskusi arsitektur penggabungan `children_bst` ke dalam setiap folder `Node` agar perintah `mkdir`, `touch`, `ls`, dan `rm` tetap sinkron. | Rendah (Arsitektur & Konsep) | Menghubungkan pemanggilan `BST` di dalam `add_node` dan `remove_node`, serta memvalidasi konsistensi data antarstruktur. |
| **Integrasi CLI (`main.py`)** | Tinjauan penyebab `ImportError` (`Graph` vs `VFSGraph`) dan contoh penyambungan perintah `mkdir`, `touch`, `ls`, `cd`, `ln`, `rm`, dan `tree` ke dalam loop CLI. | Referensi & Debugging | Mengintegrasikan modul Anggota A (`HashTable`, `BTree`) dan Anggota B (`BST`, `VFSGraph`) serta menguji alur perintah secara end-to-end di terminal. |
| **Eksperimen & Benchmark (`experiment.py`)** | Penyusunan skrip pengujian perbandingan tinggi BST (1.000 data terurut vs. acak) serta penghitungan kunjungan *node* pada B-Tree (`order = 3, 16, 128`). | Referensi Skrip Uji | Menjalankan eksperimen secara lokal, mencatat metrik empiris aktual, dan memvalidasi kesesuaian hasil dengan kompleksitas teoritis. |
| **Dokumentasi & Laporan (`README.md`)** | Penyusunan struktur redaksional bagian *Landasan Teori* (2.1–2.4) dan *Analisis Perbandingan & Trade-Off* dalam format GitHub Flavored Markdown. | Penyusunan Draf | Memeriksa akurasi rumus matematis, menyesuaikan angka tabel dengan hasil uji lokal, dan merapikan format untuk repositori serta laporan akhir. |

---

## 3. Pernyataan Kepatuhan & Integritas Akademik
1. **Tanpa Struktur Bawaan Terlarang:** Seluruh struktur data inti (`HashTable`, `BTree`, `BST`, dan `VFSGraph`) diimplementasikan secara murni berbasis kelas dan `list`/indeks tanpa menggunakan `dict`, `set`, maupun `.sort()` bawaan Python.
2. **Pemahaman & Validasi:** Setiap konsep dan potongan kode yang ditinjau bersama AI telah dipahami, diperbaiki celahnya secara mandiri oleh anggota tim (termasuk penyesuaian dari `dict`/`set` ke array indeks dan perbaikan bug atribut/parameter), serta diuji langsung melalui antarmuka CLI dan skrip pengujian.