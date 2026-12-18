# Test Cases Code Formatting Validator DSL

## 1. Tujuan Pengujian

Pengujian dilakukan untuk memastikan bahwa Code Formatting Validator DSL dapat membaca konfigurasi, memeriksa nilai aturan, dan memvalidasi formatting source code Python sesuai dengan ketentuan yang telah ditentukan.

Pengujian dibagi menjadi dua bagian utama:

1. Pengujian konfigurasi DSL untuk memeriksa kesesuaian sintaks dan nilai aturan.
2. Pengujian source code Python untuk memeriksa pelanggaran formatting berdasarkan konfigurasi DSL.

## 2. Ruang Lingkup Pengujian

Pengujian mencakup tiga aturan formatting berdasarkan PEP 8:

| No. | Aturan | Ketentuan |
|---|---|---|
| 1 | Indentation | Menggunakan 4 spasi untuk setiap tingkat indentasi. |
| 2 | Maximum Line Length | Panjang baris kode maksimal 79 karakter. |
| 3 | Trailing Whitespace | Tidak terdapat spasi atau tab di akhir baris. |

Selain itu, pengujian konfigurasi DSL mencakup pemeriksaan struktur sintaks, nilai aturan, deklarasi berulang, dan kelengkapan konfigurasi.

## 3. Pengujian Konfigurasi DSL

Pengujian ini bertujuan memastikan konfigurasi dapat dikenali oleh grammar Lark dan memenuhi ketentuan semantic analysis.

### A. Test Case Valid

#### TC-DSL-01 — Konfigurasi Lengkap

**Input:**

```text
format python {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: false
}
```

**Hasil yang diharapkan:**

Konfigurasi berhasil dikenali oleh parser karena menggunakan struktur sintaks yang sesuai dengan grammar DSL. Pemeriksaan kelengkapan dan nilai aturan dilakukan pada tahap semantic analysis.

### B. Test Case Invalid

#### TC-DSL-02 — Bahasa Pemrograman Tidak Dikenali

**Input:**

```text
format java {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: false
}
```

**Hasil yang diharapkan:**

Konfigurasi ditolak karena DSL hanya mendukung deklarasi bahasa Python.

#### TC-DSL-03 — Jumlah Indentasi Bernilai Nol

**Input:**

```text
format python {
    indentation: spaces 0
    max_line_length: 79
    trailing_whitespace: false
}
```

**Hasil yang diharapkan:**

Konfigurasi ditolak pada tahap semantic analysis karena jumlah spasi indentasi harus bernilai positif.

#### TC-DSL-04 — Maximum Line Length Bernilai Nol

**Input:**

```text
format python {
    indentation: spaces 4
    max_line_length: 0
    trailing_whitespace: false
}
```

**Hasil yang diharapkan:**

Konfigurasi ditolak pada tahap semantic analysis karena batas panjang baris harus bernilai positif.

#### TC-DSL-05 — Nilai Trailing Whitespace Tidak Valid

**Input:**

```text
format python {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: yes
}
```

**Hasil yang diharapkan:**

Konfigurasi ditolak karena nilai trailing whitespace hanya menerima `true` atau `false`.

#### TC-DSL-06 — Deklarasi Aturan Berulang

**Input:**

```text
format python {
    indentation: spaces 4
    indentation: spaces 2
    max_line_length: 79
    trailing_whitespace: false
}
```

**Hasil yang diharapkan:**

Konfigurasi ditolak pada tahap semantic analysis karena aturan indentation dideklarasikan lebih dari satu kali.

#### TC-DSL-07 — Aturan Wajib Tidak Didefinisikan

**Input:**

```text
format python {
    indentation: spaces 4
    max_line_length: 79
}
```

**Hasil yang diharapkan:**

Konfigurasi ditolak pada tahap semantic analysis karena aturan trailing whitespace belum didefinisikan.

#### TC-DSL-08 — Struktur Konfigurasi Tidak Lengkap

**Input:**

```text
format python {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: false
```

**Hasil yang diharapkan:**

Konfigurasi ditolak pada tahap parsing karena tanda kurung kurawal penutup tidak tersedia.

## 4. Pengujian Formatting Source Code Python

Pengujian ini bertujuan memeriksa apakah source code Python sudah sesuai dengan aturan formatting yang ditentukan dalam konfigurasi DSL.

### A. Test Case Valid

#### TC-PY-01 — Indentation Sesuai

**Input:**

```python
def greeting():
    print("Hello")
```

**Hasil yang diharapkan:**

Source code diterima karena menggunakan 4 spasi untuk indentasi.

#### TC-PY-02 — Panjang Baris Sesuai

**Input:**

```python
name = "Elsa"
print(name)
```

**Hasil yang diharapkan:**

Source code diterima karena panjang setiap baris tidak melebihi 79 karakter.

#### TC-PY-03 — Tidak Terdapat Trailing Whitespace

**Input:**

```python
name = "Python"
print(name)
```

**Hasil yang diharapkan:**

Source code diterima karena tidak terdapat spasi atau tab di akhir baris.

### B. Test Case Invalid

#### TC-PY-04 — Indentation Tidak Sesuai

**Input:**

```python
def greeting():
  print("Hello")
```

**Hasil yang diharapkan:**

Source code ditandai memiliki pelanggaran indentation karena menggunakan 2 spasi, bukan 4 spasi untuk tingkat indentasi tersebut.

#### TC-PY-05 — Panjang Baris Melebihi Batas

**Input:**

```python
message = "Ini merupakan contoh baris kode yang sengaja dibuat sangat panjang untuk menguji batas maksimal panjang baris"
```

**Hasil yang diharapkan:**

Source code ditandai memiliki pelanggaran maximum line length karena panjang baris melebihi 79 karakter.

#### TC-PY-06 — Terdapat Trailing Whitespace

**Input:**

```python
name = "Python"    
print(name)
```

**Hasil yang diharapkan:**

Source code ditandai memiliki pelanggaran trailing whitespace karena terdapat spasi setelah karakter terakhir pada baris pertama.

Catatan: Pada baris pertama terdapat 4 karakter spasi setelah tanda kutip penutup. Spasi tersebut merupakan trailing whitespace yang sengaja ditambahkan untuk pengujian.

## 5. Format Pencatatan Hasil Pengujian

Hasil pengujian akan dicatat menggunakan format berikut:

| ID Test Case | Jenis Pengujian | Hasil yang Diharapkan | Hasil Aktual | Status |
|---|---|---|---|---|
| TC-DSL-01 | Konfigurasi valid | Diterima | Konfigurasi Python berhasil diparsing. | Passed |
| TC-DSL-02 | Bahasa tidak dikenali | Ditolak | Konfigurasi Java ditolak oleh parser. | Passed |
| TC-DSL-03 | Indentasi bernilai nol | Ditolak | Belum diuji | Pending |
| TC-DSL-04 | Panjang baris bernilai nol | Ditolak | Belum diuji | Pending |
| TC-DSL-05 | Boolean tidak valid | Ditolak | Belum diuji | Pending |
| TC-DSL-06 | Aturan berulang | Ditolak | Belum diuji | Pending |
| TC-DSL-07 | Aturan wajib tidak tersedia | Ditolak | Belum diuji | Pending |
| TC-DSL-08 | Struktur tidak lengkap | Ditolak | Belum diuji | Pending |
| TC-PY-01 | Indentation valid | Diterima | Belum diuji | Pending |
| TC-PY-02 | Panjang baris valid | Diterima | Belum diuji | Pending |
| TC-PY-03 | Trailing whitespace valid | Diterima | Belum diuji | Pending |
| TC-PY-04 | Indentation invalid | Ditandai melanggar | Belum diuji | Pending |
| TC-PY-05 | Panjang baris invalid | Ditandai melanggar | Belum diuji | Pending |
| TC-PY-06 | Trailing whitespace invalid | Ditandai melanggar | Belum diuji | Pending |

## 6. Catatan Pengujian

Test case pada dokumen ini mencakup pengujian konfigurasi DSL dan formatting source code Python.

Pengujian awal konfigurasi DSL telah dilakukan menggunakan parser Lark. Hasil pengujian menunjukkan bahwa konfigurasi dengan deklarasi `format python` berhasil diparsing, sedangkan konfigurasi dengan deklarasi `format java` ditolak karena tidak sesuai dengan grammar.

Pengujian semantic analysis dan validasi formatting source code Python belum dilakukan karena fitur tersebut masih dalam tahap pengembangan.

Hasil aktual setiap test case akan diperbarui berdasarkan hasil eksekusi program.