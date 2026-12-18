# CleanCheck DSL - Clean Code Analyzer

## 1. Identitas Proyek

- Nama DSL: CleanCheck DSL
- Nama Kelompok: Tim CleanCheck
- Anggota Kelompok:
  - Febiana Afra Nabila Rachman - 251524099
  - Mohammad Haafiz Mawla Nayyara - 251524112
- Kelas: 2D - D4 Teknik Informatika
- Topik DSL: CLEAN CODE ANALYZER DSL - Memvalidasi aturan penulisan kode berdasarkan prinsip Clean Code

## 2. Latar Belakang dan Tujuan

Pelanggaran prinsip *Clean Code* seperti penamaan yang tidak konsisten, fungsi yang terlalu panjang, parameter berlebihan, blok bersarang (*nesting*) yang terlalu dalam, dan penggunaan *magic numbers* sering menurunkan keterbacaan serta menyulitkan pemeliharaan kode.

Tujuan pengembangan **CleanCheck DSL** adalah menyediakan bahasa deklaratif sederhana untuk mendeskripsikan struktur kode beserta konfigurasi batas aturan, lalu memvalidasi kepatuhannya terhadap prinsip *Clean Code* secara otomatis menggunakan parser **Lark** dan *semantic analyzer* **Python**.

## 3. Praktik atau Standar Acuan

- Nama standar/praktik: Prinsip *Clean Code*
- Sumber referensi: Robert C. Martin, *Clean Code: A Handbook of Agile Software Craftsmanship* (Prentice Hall, 2008).
- Ketentuan yang digunakan:
  - **Bab 2 (*Meaningful Names*):** Penamaan class (`PascalCase`), penamaan fungsi/variabel (`snake_case`), konstanta (`UPPER_SNAKE_CASE`), serta nama yang bermakna dan deskriptif.
  - **Bab 3 (*Functions*):** Ukuran fungsi ringkas (`<= 20` baris), batas parameter (`<= 3`), dan kedalaman nesting (`<= 3`).
  - **Bab 17 (*Smells and Heuristics*, G25):** Mengganti *magic numbers* dengan konstanta bernama.
- Alasan pemilihan acuan: Acuan ini merupakan standar industri yang jelas, memiliki metrik konkret yang dapat divalidasi secara otomatis pada tahap *semantic analysis*, dan cocok diterapkan dalam DSL statis.

## 4. Rancangan DSL

- **Karakteristik:** DSL deklaratif (berbasis teks) yang merepresentasikan struktur kode (`module`, `const`, `class`, `function`, `lines`, `nesting`, `vars`, `literals`) serta blok `config` opsional untuk batas aturan.
- **Pengguna:** Mahasiswa, pengembang pemula, dan pengajar yang ingin memvalidasi struktur kode berdasarkan prinsip *Clean Code*.
- **Ruang Lingkup:** Validasi 7 aturan *Clean Code* (`CC01-CC07`) dengan konvensi `snake_case` untuk fungsi, parameter, dan variabel. Rincian arsitektur dan spesifikasi lengkap tersedia di [docs/rancangan-dsl.md](docs/rancangan-dsl.md).

## 5. Grammar DSL

Grammar DSL didefinisikan di [grammar.lark](grammar.lark) menggunakan format Lark EBNF (`LALR(1)`).

Secara rancangan bahasa, token `IDENT` sengaja menerima seluruh format identifier yang valid secara umum agar pelanggaran penamaan (`CC01`, `CC02`, `CC03`) terdeteksi pada tahap *semantic analysis*, sedangkan parser Lark fokus memvalidasi struktur sintaks (`config`, `module`, `const`, `class`, `function`, `lines`, `nesting`, `vars`, `literals`).

```lark
// CleanCheck DSL Grammar (Lark EBNF)
// Memisahkan validasi struktur (sintaks) dari validasi aturan Clean Code (semantik CC01-CC07).

start: config_block? module_decl+

config_block: "config" "{" config_item+ "}"
config_item: CONFIG_KEY ":" INT
CONFIG_KEY: "max_params" | "max_lines" | "max_nesting"

module_decl: "module" IDENT "{" module_member* "}"
?module_member: const_decl
              | class_decl
              | function_decl

const_decl: "const" IDENT "=" SIGNED_NUMBER

class_decl: "class" IDENT "{" class_member* "}"
?class_member: const_decl
             | function_decl

function_decl: "function" IDENT "(" param_list? ")" "{" function_prop+ "}"
param_list: IDENT ("," IDENT)*

?function_prop: lines_prop
              | nesting_prop
              | vars_prop
              | literals_prop

lines_prop: "lines" ":" INT
nesting_prop: "nesting" ":" INT
vars_prop: "vars" ":" ident_list
literals_prop: "literals" ":" number_list

ident_list: IDENT ("," IDENT)*
number_list: SIGNED_NUMBER ("," SIGNED_NUMBER)*

IDENT: /[A-Za-z_][A-Za-z0-9_]*/
COMMENT: /#[^\n]*/

%import common.INT
%import common.SIGNED_NUMBER
%import common.WS
%ignore WS
%ignore COMMENT
```

## 6. Rules dan Semantic Analysis

CleanCheck DSL menerapkan 7 aturan validasi pada tahap *semantic analysis* (`CC01-CC07`):

1. `CC01`: Class Naming (`PascalCase`)
2. `CC02`: Function & Variable Naming (`snake_case`, konstanta `UPPER_SNAKE_CASE`)
3. `CC03`: Meaningful Names (minimal 3 karakter kecuali `i`/`j`/`k`, serta melarang nama generik seperti `temp`, `data`, `foo`, `bar`, `obj`)
4. `CC04`: Max Function Parameters (`<= 3`, dapat dikonfigurasi)
5. `CC05`: Small Function (`<= 20` baris, dapat dikonfigurasi)
6. `CC06`: Max Nesting Depth (`<= 3` level, dapat dikonfigurasi)
7. `CC07`: No Magic Numbers (hanya `0`, `1`, `-1` yang diperbolehkan langsung; angka khusus wajib menjadi konstanta bernama)

Detail ketentuan dan contoh valid/tidak valid terdapat di [docs/rancangan-dsl.md](docs/rancangan-dsl.md). *(Implementasi semantic analysis akan dilengkapi pada Tahap 5.)*

## 7. Implementasi

*(Akan dilengkapi pada Tahap 5 setelah implementasi `main.py` selesai.)*

## 8. Pengujian

*(Akan dilengkapi pada Tahap 6 setelah pengujian `test_cases/` selesai.)*

## 9. Kesimpulan

*(Akan dilengkapi pada Tahap 7 setelah seluruh pengujian selesai.)*

## 10. Referensi

1. Martin, R. C. (2008). *Clean Code: A Handbook of Agile Software Craftsmanship*. Prentice Hall.
2. Lark Parser Documentation. https://lark-parser.readthedocs.io/
