# AI Usage Disclosure

Dokumen ini mencatat penggunaan alat bantu AI sebagai *pairing partner* dan referensi teknis selama pengembangan proyek **CLI-Based Virtual File Explorer**, sesuai aturan penggunaan AI pada mata kuliah.

## Tautan Sesi AI Chat
- **Dhanu Refian Majid (`1519625059`):**
- **Muhammad Fadhil (`1519625061`):**

Log Penggunaan AI

| File / function | Tool dan prompt persis | Output AI | Kesalahan atau keterbatasan (input, expected vs. actual) | Perubahan kalian (commit subject) | Verifikasi |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `bst.py` — `BST.delete()` |
| `graph.py` — `VFSGraph.traverse_graph()` |
| `main.py` — `main()` *(Dhanu & Fadhil)* | Gemini: *"Saat menghubungkan modul VFSGraph dan perintah CLI di main.py, muncul ImportError karena perbedaan nama kelas dan alur argumen. Bagaimana cara menelusuri titik mismatch import-nya?"* | Penjelasan: periksa nama kelas yang diekspor di `graph.py` (`VFSGraph`) dan urutan pemanggilan fungsi pada *command loop*. | Input: menjalankan `main.py` dengan perintah `mkdir`, `touch`, `ls`, `cd`, `ln`, `rm`, `tree`. Expected: perintah tereksekusi di CLI. Actual: `ImportError` dan argumen belum tersambung penuh. | Menyesuaikan impor `VFSGraph` dan menyambungkan perintah CLI ke modul struktur data (`"Connect VFSGraph and CLI commands in main.py"`). | Pengujian perintah `mkdir`, `touch`, `ls`, `cd`, `ln`, `rm`, dan `tree` langsung di terminal CLI. |
| `experiment.py` — `run_experiments()` |
