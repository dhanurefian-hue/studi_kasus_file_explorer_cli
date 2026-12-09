# studi_kasus_file_explorer_cli

Implementasi sistem berkas virtual berbasis *Command-Line Interface* (CLI) menggunakan struktur data **Hash Table**, **B-Tree**, **Binary Search Tree (BST)**, dan **Directed Graph**.

> **Program Studi:** Sistem dan Teknologi Informasi  
> **Fakultas:** Fakultas Teknik — Universitas Negeri Jakarta  
> **Tahun:** 2026

| Nama | NIM |
| :--- | :---: |
| **Dhanu Refian Majid** |
| **Muhammad Fadhil** |`1519625061` |

---

## 1. Pendahuluan

### 1.2 Rumusan Masalah

### 1.3 Tujuan

---

## 2. Landasan Teori

### 2.1 Hash Table

### 2.2 B-Tree

### 2.3 Binary Search Tree (BST)

### 2.4 Directed Graph & Penanganan Cycle

---

## 3. Perancangan & Implementasi Sistem

### 3.1 Modul Hash Table

### 3.2 Modul B-Tree

### 3.3 Integrasi Backend CLI

### 3.4 Modul Tambahan

---

## 4. Pengujian Fungsional & Eksperimen

### 4.1 Pengujian Fungsional CLI

### 4.2 Eksperimen 1: Performa BST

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
