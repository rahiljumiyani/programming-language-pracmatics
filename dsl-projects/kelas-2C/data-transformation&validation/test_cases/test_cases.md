# Test Cases DataRapi

Semua kasus dijalankan dengan:

    python main.py <file-aturan> data.csv

Isi `data.csv` yang dipakai:

| nama | umur | email |
|------|------|-------|
| `"  andi WIJAYA "` | 19 | andi@gmail.com |
| `siti` | 150 | sitigmail.com |

Kolom yang dikenal: `nama` (teks), `umur` (angka), `email` (teks).

## A. Kasus Valid

Program berjalan sampai selesai (exit code 0). Hasil LOLOS atau DITOLAK per baris
bergantung pada isi data, bukan pada kesalahan aturan.

| No | File | Tujuan | Hasil yang diharapkan | Hasil aktual | Status |
|----|------|--------|-----------------------|--------------|--------|
| V1 | `aturan.dsl` | Gabungan TRIM, TITLECASE, BETWEEN, CONTAINS | Baris 1 LOLOS dengan nama `Andi Wijaya`. Baris 2 DITOLAK karena umur dan email. | Sesuai | Lulus |
| V2 | `valid_titlecase.dsl` | TITLECASE saja, tanpa validasi | Semua baris LOLOS. Nama diubah menjadi `  Andi Wijaya ` (spasi tetap ada karena tidak ada TRIM). | Sesuai | Lulus |
| V3 | `valid_validasi_saja.dsl` | Hanya VALIDATE, data tidak diubah | Baris 1 LOLOS. Baris 2 DITOLAK (umur 150, email tanpa `@`). Nama tidak berubah. | Sesuai | Lulus |
| V4 | `valid_batas_sama.dsl` | Batas bawah sama dengan batas atas (`19 AND 19`) | Aturan diterima (tidak dianggap terbalik). Baris 1 LOLOS, baris 2 DITOLAK. | Sesuai | Lulus |

Keluaran V1:

    Baris 1: LOLOS {'nama': 'Andi Wijaya', 'umur': '19', 'email': 'andi@gmail.com'}
    Baris 2: DITOLAK {'nama': 'Siti', 'umur': '150', 'email': 'sitigmail.com'}
      - umur '150' harus antara 17 dan 60
      - email 'sitigmail.com' harus mengandung '@'

## B. Kasus Tidak Valid: Semantic Error

Grammar benar, tetapi aturan tidak masuk akal. Program berhenti sebelum data diproses (exit code 1).

| No | File | Isi aturan | Pesan error aktual | Aturan yang dilanggar | Status |
|----|------|-----------|--------------------|-----------------------|--------|
| S1 | `salah_kolom.dsl` | `TRANSFORM alamat TRIM` | `Kolom 'alamat' tidak dikenal` | Rule 1: kolom harus dikenal | Lulus |
| S2 | `salah_tipe.dsl` | `TRANSFORM umur TRIM` | `TRIM hanya untuk teks, 'umur' bertipe angka` | Rule 3: operasi teks hanya untuk kolom teks | Lulus |
| S3 | `salah_between_di_teks.dsl` | `VALIDATE nama BETWEEN 1 AND 10` | `BETWEEN hanya untuk angka, 'nama' bertipe teks` | Rule 2: BETWEEN hanya untuk kolom angka | Lulus |
| S4 | `salah_contains_di_angka.dsl` | `VALIDATE umur CONTAINS "1"` | `CONTAINS hanya untuk teks, 'umur' bertipe angka` | Rule 3 | Lulus |
| S5 | `salah_batas_terbalik.dsl` | `VALIDATE umur BETWEEN 60 AND 17` | `Batas BETWEEN terbalik: 60 AND 17` | Rule 4: batas bawah tidak boleh lebih besar dari batas atas | Lulus |
| S6 | `salah_banyak_error.dsl` | `VALIDATE alamat CONTAINS "x"` dan `TRANSFORM umur TRIM` | Dua error sekaligus: `Kolom 'alamat' tidak dikenal` dan `TRIM hanya untuk teks, 'umur' bertipe angka` | Rule 1 dan Rule 3 | Lulus |

## C. Kasus Tidak Valid: Syntax Error

Susunan perintah salah sehingga ditolak oleh parser (exit code 1).

| No | File | Isi aturan | Penyebab | Pesan error aktual (ringkas) | Status |
|----|------|-----------|----------|------------------------------|--------|
| Y1 | `syntax_operasi_hilang.dsl` | `TRANSFORM nama` | Operasi tidak ditulis | `Unexpected token $END ... Expected: OPERASI` | Lulus |
| Y2 | `syntax_operasi_tidak_ada.dsl` | `TRANSFORM nama UPPERCASE` | Operasi tidak dikenal | `Unexpected token NAMA 'UPPERCASE' ... Expected: OPERASI` | Lulus |
| Y3 | `syntax_and_hilang.dsl` | `VALIDATE umur BETWEEN 17 60` | Kata `AND` hilang | `Unexpected token ANGKA '60' ... Expected: AND` | Lulus |
| Y4 | `syntax_teks_tanpa_kutip.dsl` | `VALIDATE email CONTAINS @` | Teks tidak memakai tanda kutip | `No terminal matches '@' ... Expected: TEKS` | Lulus |
| Y5 | `syntax_kosong.dsl` | (hanya komentar) | Program harus punya minimal satu perintah | `Unexpected token $END ... Expected: TRANSFORM, VALIDATE` | Lulus |

## D. Ringkasan

| Kategori | Jumlah kasus | Lulus |
|----------|--------------|-------|
| Valid | 4 | 4 |
| Semantic error | 6 | 6 |
| Syntax error | 5 | 5 |
| **Total** | **15** | **15** |

## E. Catatan

- Aturan dijalankan sesuai urutan penulisan. Pada V2, nama masih memiliki spasi karena tidak ada `TRIM`.
- Pada V3 dan V4, status DITOLAK adalah hasil pemeriksaan data. Itu bukan kesalahan aturan.
- Pengecekan email masih sederhana: nilai seperti `abc@` masih lolos `CONTAINS "@"`.
