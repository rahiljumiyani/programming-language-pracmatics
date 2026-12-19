# DSL Data Transformation & Validation

## 1. Identitas Proyek
- Nama DSL: DataRapi
- Nama Kelompok: (isi)
- Anggota Kelompok: (isi)
- Kelas: 2C
- Topik DSL: Data Transformation & Validation

## 2. Latar Belakang dan Tujuan
Data pendaftaran mahasiswa sering berantakan, misalnya ada spasi berlebih, huruf kapital tidak konsisten, umur tidak masuk akal, atau email salah. Memeriksanya satu per satu memakan waktu.

Tujuan DataRapi adalah menyediakan bahasa sederhana untuk menulis aturan perapian dan pemeriksaan data, tanpa harus mengubah kode program setiap kali batas nilai berubah.

## 3. Praktik atau Standar Acuan
| Nama | Sumber | Ketentuan yang digunakan | Alasan |
|------|--------|--------------------------|--------|
| JSON Schema | https://json-schema.org | Konsep `minimum` dan `maximum` (batas ikut dihitung) untuk `BETWEEN` | Cara yang umum untuk menyatakan rentang angka |
| RFC 5322 | https://www.rfc-editor.org/rfc/rfc5322 | Alamat email memakai `@`. Disederhanakan: hanya keberadaan karakter yang dicek | Acuan resmi format pesan dan alamat email |

## 4. Rancangan DSL
- Karakteristik: deklaratif, satu perintah menyatakan satu aturan, dan mendukung komentar `#`.
- Pengguna: orang yang mengelola data, misalnya petugas pendaftaran.
- Ruang lingkup: data CSV dengan kolom `nama` (teks), `umur` (angka), dan `email` (teks).

| Perintah | Fungsi |
|----------|--------|
| `TRANSFORM kolom TRIM` | Menghapus spasi di awal dan akhir |
| `TRANSFORM kolom TITLECASE` | Huruf pertama tiap kata menjadi kapital |
| `VALIDATE kolom BETWEEN a AND b` | Angka harus dalam rentang a sampai b |
| `VALIDATE kolom CONTAINS "x"` | Teks harus mengandung x |

## 5. Grammar DSL
```lark
// Sebuah program berisi satu atau lebih perintah
start: perintah+

?perintah: transform | validate

transform: "TRANSFORM" NAMA OPERASI
validate: "VALIDATE" NAMA "BETWEEN" ANGKA "AND" ANGKA  -> between
        | "VALIDATE" NAMA "CONTAINS" TEKS              -> contains

OPERASI: "TRIM" | "TITLECASE"

%import common.CNAME -> NAMA
%import common.INT -> ANGKA
%import common.ESCAPED_STRING -> TEKS
%import common.WS
%ignore WS
%ignore /#[^\n]*/
```

## 6. Rules dan Semantic Analysis
1. Nama kolom harus dikenal.
2. `BETWEEN` hanya untuk kolom angka.
3. `TRIM`, `TITLECASE`, dan `CONTAINS` hanya untuk kolom teks.
4. Batas bawah `BETWEEN` tidak boleh lebih besar dari batas atas.

## 7. Implementasi
Dibuat dengan Python dan Lark (parser LALR). Alurnya: parsing, semantic analysis (`cek_semantik`), lalu eksekusi per baris data (`jalankan`).

    pip install -r requirements.txt
    python main.py aturan.dsl data.csv

## 8. Pengujian
Daftar kasus valid, tidak valid, dan hasilnya ada di `test_cases/test_cases.md`.

## 9. Kesimpulan
DataRapi dapat merapikan dan memeriksa data sederhana. Keterbatasannya:
- Daftar kolom masih ditulis tetap di `main.py`.
- Pengecekan email belum lengkap (`abc@` masih lolos).
- Baru tersedia dua operasi transformasi dan dua jenis validasi.

## 10. Referensi
- JSON Schema: https://json-schema.org
- RFC 5322: https://www.rfc-editor.org/rfc/rfc5322
- Dokumentasi Lark: https://lark-parser.readthedocs.io
