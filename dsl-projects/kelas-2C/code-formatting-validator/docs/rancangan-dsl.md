# Rancangan DSL — Code Formatting Validator

## 1. Rancangan Sintaks DSL

DSL menggunakan konfigurasi sederhana untuk menentukan aturan formatting source code Python.

Contoh sintaks:

```text
format python {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: false
}
```

Keterangan setiap elemen sintaks:

| Elemen | Fungsi |
|---|---|
| `format python` | Menunjukkan bahwa konfigurasi digunakan untuk source code Python. |
| `indentation: spaces 4` | Menentukan penggunaan 4 spasi untuk indentasi. |
| `max_line_length: 79` | Menentukan panjang maksimal baris sebanyak 79 karakter. |
| `trailing_whitespace: false` | Menunjukkan bahwa whitespace di akhir baris tidak diperbolehkan. |
| `{ }` | Membatasi bagian konfigurasi DSL. |

## 2. Aturan Formatting

DSL memiliki tiga aturan utama untuk memeriksa format source code Python.

### 2.1 Indentation

Indentation mengatur jumlah spasi pada awal baris untuk menunjukkan struktur blok kode. Aturan yang digunakan adalah 4 spasi untuk setiap tingkat indentasi.

Contoh:

**Sesuai aturan:**

```python
def greeting():
    print("Hello")
```

**Tidak sesuai aturan:**

```python
def greeting():
  print("Hello")
```

### 2.2 Maximum Line Length

Maximum Line Length membatasi panjang setiap baris kode maksimal 79 karakter. Baris yang melebihi batas tersebut dianggap melanggar aturan.

### 2.3 Trailing Whitespace

Trailing Whitespace merupakan karakter spasi atau tab yang terdapat setelah karakter terakhir pada suatu baris.

Pengaturan `trailing_whitespace` memiliki dua nilai:

| Nilai | Arti |
|---|---|
| `false` | Whitespace di akhir baris tidak diperbolehkan. |
| `true` | Whitespace di akhir baris diperbolehkan. |

Kedua nilai tersebut merupakan pilihan konfigurasi yang valid, tetapi menghasilkan perilaku validator yang berbeda.

## 3. Rancangan Grammar DSL

Grammar DSL digunakan untuk menentukan struktur dan aturan penulisan konfigurasi agar dapat dikenali oleh parser Lark.

Grammar yang digunakan dalam proyek ini adalah:

```lark
start: "format" LANGUAGE "{" rule+ "}"

?rule: indentation_rule
     | max_line_rule
     | trailing_rule

indentation_rule: "indentation" ":" "spaces" INT

max_line_rule: "max_line_length" ":" INT

trailing_rule: "trailing_whitespace" ":" BOOL

LANGUAGE: "python"

BOOL: "true" | "false"

%import common.INT
%import common.WS
%ignore WS
```

Penjelasan setiap aturan grammar:

| Aturan | Fungsi |
|---|---|
| `start` | Menentukan struktur utama konfigurasi DSL. |
| `rule+` | Menunjukkan bahwa konfigurasi harus memiliki minimal satu aturan formatting. |
| `?rule` | Menentukan pilihan aturan formatting yang dapat digunakan. |
| `indentation_rule` | Mengenali konfigurasi indentation. |
| `max_line_rule` | Mengenali konfigurasi maximum line length. |
| `trailing_rule` | Mengenali konfigurasi trailing whitespace. |
| `LANGUAGE` | Menentukan bahasa pemrograman yang diterima, yaitu Python. |
| `BOOL` | Mengenali nilai boolean `true` atau `false`. |
| `%import common.INT` | Menggunakan token bilangan bulat bawaan Lark. |
| `%import common.WS` | Menggunakan token whitespace bawaan Lark. |
| `%ignore WS` | Mengabaikan whitespace selama proses parsing. |

Penggunaan `rule+` berarti konfigurasi harus memiliki minimal satu aturan formatting. Namun, grammar tersebut belum memastikan bahwa seluruh tiga aturan wajib telah didefinisikan. Pemeriksaan kelengkapan aturan dilakukan melalui semantic analysis.

Grammar tersebut digunakan oleh parser untuk mengenali konfigurasi DSL berdasarkan struktur sintaks yang telah ditentukan.

## 4. Rancangan Semantic Analysis

Semantic analysis merupakan proses pemeriksaan untuk memastikan bahwa konfigurasi yang berhasil diparsing memiliki nilai dan kelengkapan aturan yang sesuai dengan ketentuan DSL.

Pemeriksaan yang dirancang meliputi:

### 4.1 Validasi Nilai Aturan

Memastikan nilai yang diberikan pada setiap aturan sesuai dengan ketentuan.

| Aturan | Nilai | Hasil yang Diharapkan |
|---|---|---|
| Indentation | 4 | Valid |
| Indentation | 0 | Invalid |
| Maximum Line Length | 79 | Valid |
| Maximum Line Length | 0 | Invalid |
| Trailing Whitespace | `true` | Valid |
| Trailing Whitespace | `false` | Valid |

Nilai `true` dan `false` sama-sama valid untuk aturan trailing whitespace karena keduanya menentukan pilihan perilaku validator.

### 4.2 Pemeriksaan Aturan Duplikat

Memastikan setiap aturan formatting tidak dideklarasikan lebih dari satu kali dalam satu konfigurasi.

Contohnya, apabila aturan indentation dituliskan dua kali, konfigurasi harus ditolak.

### 4.3 Pemeriksaan Kelengkapan Aturan

Memastikan seluruh aturan wajib telah didefinisikan dalam konfigurasi, yaitu:

1. Indentation.
2. Maximum Line Length.
3. Trailing Whitespace.

Apabila salah satu aturan tersebut tidak tersedia, konfigurasi dinyatakan tidak lengkap.

Pemeriksaan nilai, duplikasi, dan kelengkapan tersebut merupakan bagian dari rancangan semantic analysis yang belum diimplementasikan.

## 5. Alur Kerja DSL

Proses kerja Code Formatting Validator DSL dirancang melalui tahapan berikut:

1. **Membuat konfigurasi DSL**

   Pengguna menuliskan konfigurasi yang berisi aturan formatting untuk source code Python.

2. **Proses Parsing**

   Parser Lark membaca konfigurasi dan memeriksa kesesuaian sintaks berdasarkan grammar yang telah dibuat. Tahap parsing konfigurasi sudah diimplementasikan dan diuji.

3. **Semantic Analysis**

   Konfigurasi yang berhasil diparsing diperiksa kembali untuk memastikan nilai, kelengkapan, dan deklarasi aturan sudah sesuai. Tahap ini masih berupa rancangan.

4. **Membaca Source Code Python**

   Program menerima source code Python yang akan diperiksa. Tree-sitter Python direncanakan digunakan untuk membantu membaca struktur sintaks source code.

5. **Validasi Formatting**

   Program memeriksa source code berdasarkan aturan indentation, maximum line length, dan trailing whitespace. Validasi ketiga aturan formatting belum selesai diimplementasikan.

6. **Menampilkan Hasil Validasi**

   Program menampilkan informasi apakah source code sudah sesuai atau masih memiliki pelanggaran formatting.

## 6. Contoh Skenario Penggunaan

Contoh berikut menggambarkan hasil yang diharapkan dari sistem setelah seluruh tahap validasi diimplementasikan.

### 6.1 Konfigurasi Valid

**Input:**

```text
format python {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: false
}
```

**Hasil yang diharapkan:**

Konfigurasi diterima karena memiliki struktur sintaks yang sesuai, seluruh aturan wajib telah didefinisikan, dan nilai aturannya memenuhi ketentuan DSL.

### 6.2 Bahasa Tidak Dikenali

**Input:**

```text
format java {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: false
}
```

**Hasil yang diharapkan:**

Konfigurasi ditolak pada proses parsing karena grammar hanya menerima deklarasi bahasa Python.

### 6.3 Nilai Indentation Tidak Valid

**Input:**

```text
format python {
    indentation: spaces 0
    max_line_length: 79
    trailing_whitespace: false
}
```

**Hasil yang diharapkan:**

Konfigurasi dapat dikenali secara sintaks, tetapi ditolak pada tahap semantic analysis karena jumlah spasi indentation harus bernilai positif.

### 6.4 Aturan Tidak Lengkap

**Input:**

```text
format python {
    indentation: spaces 4
    max_line_length: 79
}
```

**Hasil yang diharapkan:**

Konfigurasi dapat dikenali secara sintaks, tetapi ditolak pada tahap semantic analysis karena aturan trailing whitespace belum didefinisikan.

### 6.5 Rencana Pengujian Parser

Pada pengujian awal menggunakan Lark, terdapat dua konfigurasi yang diuji:

1. Konfigurasi dengan deklarasi `format python` diharapkan berhasil diparsing.
2. Konfigurasi dengan deklarasi `format java` ditolak karena tidak sesuai dengan grammar.

Pengujian tersebut membuktikan bahwa parser dapat mengenali deklarasi bahasa yang sesuai dan menolak deklarasi bahasa yang tidak dikenali.

Pengujian semantic analysis dan validasi formatting source code masih memerlukan implementasi lebih lanjut.