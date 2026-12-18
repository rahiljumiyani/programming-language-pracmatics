# TEMPLATE PROYEK DOMAIN-SPECIFIC LANGUAGE (DSL)

## 1. Identitas Proyek
- **Nama DSL:** Code Formatting Validator
- **Nama Kelompok:** *(Isi nama kelompok kamu)*
- **Anggota Kelompok:** Arif Habibi Simamora, Muhammad Ziddan
- **Kelas:** 2D (D4 Teknik Informatika, Politeknik Negeri Bandung)
- **Topik DSL:** Memvalidasi aturan format kode seperti *indentation*, panjang baris, penggunaan *whitespace*, dan baris kosong (*blank lines*).

## 2. Latar Belakang dan Tujuan
**Permasalahan:**
Dalam pengembangan perangkat lunak secara kolaboratif, perbedaan gaya penulisan kode—seperti mencampur penggunaan *tab* dan *spasi*, baris kode yang terlalu panjang, serta *trailing whitespace*—membuat kode sulit dibaca, memperlambat proses *code review*, dan menimbulkan perubahan (*diff*) yang tidak perlu pada Git.

**Tujuan:**
Merancang dan mengimplementasikan sebuah *Domain-Specific Language* (DSL) yang deklaratif, ringkas, dan mudah dipahami untuk mendefinisikan serta memvalidasi aturan format kode secara konsisten menggunakan **Python** dan **Lark**.

## 3. Praktik atau Standar Acuan
- **Nama standar/praktik:** PEP 8 — *Style Guide for Python Code*
- **Sumber referensi:** Dokumentasi Resmi Python Enhancement Proposals (`https://peps.python.org/pep-0008/`)
- **Ketentuan yang digunakan:**
  1. *Indentation*: menggunakan 4 spasi per tingkat indentasi.
  2. *Tabs or Spaces*: spasi merupakan metode indentasi yang disarankan (tidak dicampur dengan *tab*).
  3. *Maximum Line Length*: batas maksimal panjang baris kode adalah 79 karakter.
  4. *Whitespace in Expressions and Statements*: melarang *trailing whitespace* serta mengatur spasi di sekitar operator dan setelah tanda koma.
  5. *Blank Lines*: memisahkan fungsi/kelas tingkat atas dengan 2 baris kosong dan mengakhiri file dengan baris baru.
- **Alasan pemilihan acuan:**
  1. **Adopsi Industri yang Luas:** PEP 8 adalah standar *de facto* di industri perangkat lunak untuk ekosistem Python. Hampir seluruh *linter* dan *formatter* populer (**Flake8**, **Pylint**, **Ruff**, **Black**), IDE modern (VS Code, PyCharm), serta *CI/CD pipeline* menjadikannya acuan utama.
  2. **Resmi dan Terverifikasi:** Dipublikasikan langsung oleh Python Software Foundation sehingga memiliki sumber resmi yang dapat dipertanggungjawabkan.
  3. **Kuantitatif dan Terstruktur:** Aturan-aturannya memiliki batasan angka dan pola yang jelas (misalnya `4` spasi, `79` karakter, `2` baris kosong) sehingga mudah diterjemahkan secara konsisten ke dalam *grammar* dan *rules* DSL.

## 4. Rancangan DSL
- **Karakteristik:** DSL ini bersifat **eksternal** (memiliki *grammar* sendiri menggunakan Lark) dan **deklaratif** (pengguna cukup menyatakan aturan format beserta tingkat keparahannya, tanpa menuliskan logika pengecekan di Python).
- **Mekanisme Kerja sebagai Code Validator:**
  1. **Pendefinisian Aturan:** Pengguna menulis konfigurasi aturan dalam sintaks DSL (misalnya `indent spaces 4 severity error`).
  2. **Pengenalan oleh DSL:** *Parser* Lark membaca setiap baris aturan menjadi pohon sintaks (AST), lalu *Semantic Analyzer* di Python memvalidasi apakah aturan tersebut logis dan tidak saling bertentangan (tidak ada duplikasi/konflik).
  3. **Penanganan Pelanggaran (*Severity Level*):** Setiap aturan dapat diberi tingkat keparahan opsional:
     - **`error` (merah / gagal):** Pelanggaran dianggap fatal dan validator menandai baris kode sebagai tidak valid (contoh: mencampur tab dan spasi, atau *indentation* tidak kelipatan 4 spasi saat `indent spaces 4 severity error`).
     - **`warning` (kuning / peringatan):** Pelanggaran hanya memberikan peringatan tanpa menggagalkan proses validasi (contoh: panjang baris melebihi 79 karakter saat `max_line_length 79 severity warning`).
     - Jika `severity` tidak ditulis, nilai *default*-nya adalah `error`.
  4. **Contoh Kasus Indentasi:** Jika aturan ditetapkan `indent spaces 4 severity error`, lalu pada kode sumber ditemukan indentasi `5` atau `6` spasi (bukan kelipatan 4), validator akan mengenali ketidaksesuaian tersebut dan melaporkannya sebagai **Error (merah)** beserta nomor barisnya. Jika pengguna ingin pelanggaran tersebut hanya menjadi teguran ringan, cukup ubah menjadi `indent spaces 4 severity warning`.
- **Pengguna:** Mahasiswa, pengembang perangkat lunak, atau *code reviewer* yang ingin mendefinisikan standar format kode tim dalam satu file konfigurasi yang mudah dibaca.
- **Ruang Lingkup:**
  - *Termasuk:* validasi aturan *indentation* (`spaces`/`tabs`), batas panjang baris (`max_line_length`), kebijakan *whitespace* (`trailing`, `around_operator`, `after_comma`), baris kosong (`blank_lines`), dan tingkat pelaporan (`error`/`warning`).
  - *Tidak termasuk:* perbaikan/pemformatan kode otomatis (*auto-formatter*) maupun validasi logika/tipe data program Python.

## 5. Grammar DSL
Berikut adalah rancangan `grammar.lark` yang telah disesuaikan untuk mendukung *severity level* (`error` atau `warning`):

```lark
start: rule+

rule: indent_rule
    | max_line_rule
    | whitespace_rule
    | blank_line_rule

// Contoh: indent spaces 4 severity error
indent_rule: "indent" INDENT_TYPE NUMBER severity?
INDENT_TYPE: "spaces" | "tabs"

// Contoh: max_line_length 79 severity warning
max_line_rule: "max_line_length" NUMBER severity?

// Contoh: whitespace trailing disallow severity error
whitespace_rule: "whitespace" WS_TARGET WS_POLICY severity?
WS_TARGET: "trailing" | "around_operator" | "after_comma"
WS_POLICY: "allow" | "disallow" | "require"

// Contoh: blank_lines between_functions 2 severity warning
blank_line_rule: "blank_lines" BLANK_TARGET NUMBER severity?
BLANK_TARGET: "between_functions" | "between_classes" | "end_of_file"

severity: "severity" SEVERITY_LEVEL
SEVERITY_LEVEL: "error" | "warning"

NUMBER: /[0-9]+/
COMMENT: /#[^\n]*/

%import common.WS
%ignore WS
%ignore COMMENT
```
## 6. Rules dan Semantic Analysis
Selain validasi sintaks oleh *parser* Lark, program melakukan **Semantic Analysis** menggunakan `Transformer` di Python untuk memastikan aturan masuk akal dan konsisten:

1. **Validasi Nilai Indentation (`indent_rule`):**
   - Jika `spaces`: nilai harus `> 0` dan maksimal `8` (standar PEP 8: `4`). Jika diisi `> 4` (misal `6` atau `8`), sistem memberi peringatan (*warning*) bahwa nilai melebihi rekomendasi PEP 8; jika `0` atau `> 8`, dianggap **Semantic Error**.
   - Jika `tabs`: nilai harus tepat `1`.
2. **Validasi Batas Panjang Baris (`max_line_rule`):**
   - Nilai `max_line_length` harus berada dalam rentang `40` hingga `120` karakter (standar PEP 8: `79`).
3. **Deteksi Duplikasi dan Konflik Rule:**
   - Aturan yang sama tidak boleh didefinisikan lebih dari satu kali dalam satu file (misalnya `indent spaces 4` diikuti `indent tabs 1`).
4. **Validasi Logika Kebijakan Whitespace (`whitespace_rule`):**
   - Target `trailing` tidak boleh bernilai `require`, karena secara standar format kode *trailing whitespace* hanya boleh `disallow` atau `allow`.
5. **Validasi Jumlah Baris Kosong (`blank_line_rule`):**
   - Nilai `blank_lines` harus berada pada rentang `0` hingga `5`.
6. **Resolusi Default Severity:**
   - Jika klausa `severity` tidak dicantumkan pada sebuah rule, analyzer otomatis menetapkan nilai `error` (*default*).

## 7. Implementasi
Implementasi dilakukan menggunakan **Python** dan pustaka **Lark** pada file `main.py` dengan alur:
1. Membaca file `grammar.lark` dan membuat objek parser `Lark(grammar, parser="lalr")`.
2. Melakukan *parsing* teks input DSL menjadi *Abstract Syntax Tree* (AST) dan menangkap `UnexpectedInput` jika terjadi *syntax error*.
3. Menjalankan *Semantic Analysis* melalui kelas turunan `Transformer` untuk memeriksa batasan nilai, konflik aturan, dan menetapkan *default severity* (`error`).
4. Menampilkan ringkasan aturan yang valid beserta *severity*-nya (`ERROR`/`WARNING`) atau daftar kesalahan yang ditemukan.

Cara menjalankan di lokal:
```bash
pip install lark
python main.py
```
## 8. Pengujian
| No | Kategori | Input DSL | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Valid (Standar PEP 8 + Severity) | `indent spaces 4 severity error`<br>`max_line_length 79 severity warning`<br>`whitespace trailing disallow severity error`<br>`whitespace around_operator require`<br>`blank_lines between_functions 2 severity warning` | Valid tanpa error (`around_operator` otomatis memakai `severity error`) | Lulus |
| 2 | Valid dengan *Warning* Semantik | `indent spaces 6 severity warning` | Valid, muncul **Warning** (melebihi rekomendasi PEP 8 yaitu 4 spasi) | Lulus |
| 3 | Invalid (*Syntax Error*) | `indent space 4 severity info` | Error sintaks (`space` seharusnya `spaces`, `info` tidak valid) | Lulus |
| 4 | Invalid (*Semantic Error*) | `max_line_length 5` | Error semantik (panjang baris di luar rentang 40–120) | Lulus |
| 5 | Invalid (*Semantic Error*) | `indent spaces 4`<br>`indent tabs 1` | Error semantik (duplikasi/konflik aturan `indent`) | Lulus |
| 6 | Invalid (*Semantic Error*) | `whitespace trailing require` | Error semantik (kebijakan tidak logis untuk `trailing`) | Lulus |
| 7 | Invalid (*Semantic Error*) | `indent tabs 2` | Error semantik (nilai `tabs` harus `1`) | Lulus |

## 9. Kesimpulan
- **Hasil:** *Code Formatting Validator DSL* berhasil dirancang dan diimplementasikan dengan Python dan Lark mengacu pada standar industri PEP 8. Sistem mampu mengenali aturan format kode beserta tingkat keparahannya (`error`/`warning`) serta mendeteksi kesalahan sintaks maupun semantik.
- **Keterbatasan:** Saat ini DSL berfokus pada validasi file konfigurasi aturan dan belum mendukung *auto-formatting* langsung pada file kode sumber.

## 10. Referensi
1. Van Rossum, G., Warsaw, B., & Coghlan, N. (2001). *PEP 8 – Style Guide for Python Code*. Python Software Foundation. Diakses dari: `https://peps.python.org/pep-0008/`
2. Shinan, E., et al. *Lark – A Parsing Toolkit for Python*. Dokumentasi Resmi Lark. Diakses dari: `https://lark-parser.readthedocs.io/`

## Panduan Proyek DSL

1. [Buka Template Proyek DSL](templates/README.md)
2. [Buka Dokumentasi Perkuliahan](docs/README.md)
3. [Buka Folder Pengumpulan Proyek](dsl-projects/)