# Python Naming Convention Validator DSL (PyNameDSL)

## 1. Identitas Proyek
- **Nama DSL:** PyNameDSL (Python Naming Convention Validator DSL)
- **Nama Kelompok:** [ISI NAMA KELOMPOK]
- **Anggota Kelompok:**
  1. Ivanka Bunga Aulia (251524105)
  2. Fathia Indira Salsabila (251524098)
- **Kelas:** 2D D4
- **Topik DSL:** Python Naming Convention DSL, yaitu memvalidasi penamaan `class`, `method`, `variable`, dan `constant` sesuai konvensi Python (PEP 8).

## 2. Latar Belakang dan Tujuan
Dalam pengembangan Python secara tim, penamaan identifier yang tidak konsisten (misalnya `getData`, `Get_Data`, dan `get_data` bercampur dalam satu proyek) menurunkan keterbacaan dan mempersulit code review. Pemeriksaan manual lambat dan mudah terlewat.

Tujuan DSL ini:
1. Menyediakan bahasa deklaratif kecil untuk mendaftarkan elemen program Python (`class`, `method`, `variable`, `constant`) beserta cakupannya (global atau di dalam class).
2. Memvalidasi struktur skrip secara sintaksis dengan parser LALR(1) berbasis Lark.
3. Memvalidasi setiap nama terhadap konvensi PEP 8 lewat semantic analysis (aturan per kategori, larangan karakter ambigu, dan pelacakan duplikasi dengan Symbol Table berscope).
4. Memberi pesan galat yang jelas dan saran perbaikan nama.

## 3. Praktik atau Standar Acuan
- **Nama standar/praktik:** PEP 8 – Style Guide for Python Code, bagian *Naming Conventions*.
- **Sumber referensi:** van Rossum, G., Warsaw, B., & Coghlan, A. *PEP 8 – Style Guide for Python Code*. Python Software Foundation. https://peps.python.org/pep-0008/
- **Ketentuan yang digunakan:**

| Ketentuan PEP 8 | Diterapkan pada DSL sebagai |
|---|---|
| Class names memakai CapWords | `class` harus PascalCase |
| Function/method names `lowercase_with_underscores`; `_` awal untuk non-public; `__x__` untuk magic method | `method` harus snake_case, boleh `_private` dan `__dunder__` |
| Variable names `lowercase_with_underscores` | `variable` harus snake_case |
| Constants `UPPER_CASE_WITH_UNDERSCORES` | `constant` harus UPPER_SNAKE_CASE |
| Jangan memakai `l`, `O`, `I` sebagai nama karakter tunggal | Nama `l`, `O`, `I` ditolak untuk semua kategori |

Catatan: PEP 8 melarang `l`, `O`, `I` sebagai nama variabel satu karakter; penerapannya ke semua kategori adalah keputusan DSL ini. DSL ini juga mengizinkan satu `_` di awal nama class dan constant sebagai penanda pemakaian internal.

- **Alasan pemilihan acuan:** PEP 8 adalah panduan gaya resmi komunitas Python, dipakai luas oleh linter (pycodestyle, flake8, pylint), dan aturan penamaannya tegas serta dapat diformalkan menjadi grammar dan aturan validasi. Pemetaan lengkap ada di `docs/rancangan-dsl.md`.

## 4. Rancangan DSL
- **Karakteristik:** deklaratif, kecil, satu deklarasi per pernyataan, mendukung komentar `#`.
- **Pengguna:** developer Python, reviewer kode, dan mahasiswa yang ingin memeriksa kepatuhan penamaan.
- **Ruang lingkup:**
  - Deklarasi tingkat global: `kategori nama;`
  - Blok class: `class Nama { method x; variable y; constant Z; }`
  - Tidak mengeksekusi kode Python dan tidak membaca file `.py` langsung.

Contoh skrip:
```
class PaymentProcessor {
    constant DEFAULT_CURRENCY;
    method __init__;
}
variable total_price;
```

## 5. Grammar DSL
Grammar lengkap ada di [`grammar.lark`](grammar.lark) (Lark, LALR(1)):
```lark
start: statement+
statement: class_block | simple_decl ";"
class_block: CLASS_KW IDENTIFIER "{" member_decl* "}"
member_decl: (METHOD_KW | VARIABLE_KW | CONSTANT_KW) IDENTIFIER ";"
simple_decl: (CLASS_KW | METHOD_KW | VARIABLE_KW | CONSTANT_KW) IDENTIFIER
```
Parser memakai `lexer="basic"` agar keyword yang menempel dengan nama, seperti `classFoo;`, ditolak.

Penjelasan tiap aturan: lihat `docs/rancangan-dsl.md`.

## 6. Rules dan Semantic Analysis
Parser sengaja menerima semua identifier yang valid secara leksikal (`[a-zA-Z_][a-zA-Z0-9_]*`). Pelanggaran PEP 8 baru terdeteksi di semantic analysis, karena validitas sebuah nama bergantung pada kategori deklarasinya (konteks).

Urutan pemeriksaan di `Pep8SemanticAnalyzer`:
1. **Symbol Table** `(scope, name) -> line`: deklarasi ganda pada scope yang sama, walaupun beda kategori, menghasilkan `SEMANTIC ERROR`. Nama sama pada scope berbeda diperbolehkan.
2. **Karakter terlarang**: nama `l`, `O`, `I` menghasilkan `INVALID`.
3. **Pola regex PEP 8** per kategori. Jika gagal, `INVALID` beserta saran nama yang benar.

Tiga jenis galat: *Lexical Error* (karakter ilegal), *Syntax Error* (struktur salah), *Semantic Error/Invalid* (melanggar aturan makna).

## 7. Implementasi
- `grammar.lark`: definisi grammar.
- `main.py`: `DSLTransformer` (Parse Tree menjadi AST), `Pep8SemanticAnalyzer`, penanganan galat Lark yang dipisah menjadi lexical dan syntax, serta CLI.

Cara menjalankan:
```bash
pip install lark
python main.py                 # contoh bawaan
python main.py skrip.pydsl     # validasi file DSL
python test_cases/run_tests.py # jalankan seluruh test case
```
Kode keluar: `0` semua valid, `1` ada pelanggaran, `2` galat lexical/syntax.

## 8. Pengujian
30 test case (valid, lexical error, syntax error, semantic error) dijalankan otomatis dengan `test_cases/run_tests.py`. Hasil: **30 dari 30 lulus**. Rincian di [`test_cases/test_cases.md`](test_cases/test_cases.md).

Keluaran contoh bawaan:
```
[VALID] Baris 3 (global): constant 'MAX_CONNECTIONS' sesuai konvensi PEP 8.
[INVALID] Baris 4 (global): constant 'api_key' melanggar PEP 8, harusnya UPPER_SNAKE_CASE (contoh: MAX_RETRY). Saran: 'API_KEY'.
...
Ringkasan: 6 valid, 4 pelanggaran dari 10 deklarasi.
```

## 9. Kesimpulan
PyNameDSL memodelkan aturan penamaan PEP 8 untuk empat kategori lewat pipeline Lexer, Parser LALR, AST, lalu Semantic Analysis dengan Symbol Table berscope.

Keterbatasan:
- Memvalidasi skrip DSL, bukan file `.py` secara langsung.
- Belum mendukung class bersarang, inheritance, serta penamaan module/package.
- Regex PascalCase memakai versi sederhana; aturan nuansa seperti akronim tidak dibahas khusus.
- PEP 8 adalah panduan, sehingga proyek tertentu boleh menyimpang; DSL ini menerapkannya secara ketat.
- Pemisahan kata tidak terdeteksi, sehingga `getdata` dianggap valid.
- Nama seperti `MAX` diterima sebagai class.
- Method menerima semua nama `__nama__`, padahal PEP 8 melarang membuat dunder baru.
- Awalan `__nama` (name mangling) tidak didukung.

## 10. Referensi
1. van Rossum, G., Warsaw, B., & Coghlan, A. PEP 8 – Style Guide for Python Code. https://peps.python.org/pep-0008/
2. Lark Documentation. https://lark-parser.readthedocs.io/
3. Scott, M. L. (2015). *Programming Language Pragmatics* (4th ed.). Morgan Kaufmann.
4. Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers: Principles, Techniques, and Tools* (2nd ed.). Pearson.
