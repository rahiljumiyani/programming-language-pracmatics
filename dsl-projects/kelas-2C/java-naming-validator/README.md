# Java Naming Convention DSL

## 1. Identitas Proyek
- Nama DSL: Java Naming Convention DSL
- Nama Kelompok: Individu - Sulthan 088
- Anggota Kelompok: Sulthan Faazaa Akbar Riyandoro - 251524088
- Kelas: 2C
- Topik DSL: Java Naming Convention DSL - Memvalidasi penamaan `class`, `method`, `variable`, dan `constant` sesuai konvensi Java

## 2. Latar Belakang dan Tujuan
Penulisan kode Java yang tidak konsisten dalam penamaan `class`, `method`, `variable`, dan `constant` menurunkan keterbacaan program serta memperlambat proses peninjauan kode. Kesalahan umum mencakup penggunaan `snake_case` pada class atau method, pelanggaran `UPPER_SNAKE_CASE` pada konstanta, ketiadaan modifier `static final` pada konstanta, penggunaan karakter terlarang seperti `$` atau awalan `_`, pemakaian kata kunci tercadang Java sebagai identifier, serta penulisan akronim kapital berurutan pada camel case.

Java Naming Convention DSL dikembangkan untuk menyediakan bahasa deklaratif berbasis teks yang dapat mendefinisikan kebijakan penamaan Java melalui blok `policy` dan memvalidasi deklarasi simbol Java melalui blok `validate using` menggunakan Python dan parser Lark. Rancangan lengkap terdokumentasi pada [docs/rancangan-dsl.md](docs/rancangan-dsl.md).

## 3. Praktik atau Standar Acuan
- Nama standar/praktik:
  1. Oracle Java Language Specification Java SE 17 - Section 3.8 Identifiers, Section 3.9 Keywords, dan Section 6.3-6.4 Scope
  2. Oracle Code Conventions for the Java Programming Language - Section 9 Naming Conventions
  3. Google Java Style Guide - Section 5.1, Section 5.2, dan Section 5.3
- Sumber referensi:
  - Oracle JLS SE 17: [https://docs.oracle.com/javase/specs/jls/se17/html/jls-3.html](https://docs.oracle.com/javase/specs/jls/se17/html/jls-3.html)
  - Oracle Code Conventions: [https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html](https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html)
  - Google Java Style Guide: [https://google.github.io/styleguide/javaguide.html](https://google.github.io/styleguide/javaguide.html)
- Ketentuan yang digunakan:
  - Larangan Java reserved keywords dan simbol `$` serta aturan ruang lingkup deklarasi dari JLS SE 17.
  - Konvensi `UpperCamelCase` untuk `class`, `lowerCamelCase` untuk `method`, `variable`, dan `param`, pengecualian variabel sementara satu karakter seperti `i`, `j`, `k`, serta `UPPER_SNAKE_CASE` dan modifier `static final` untuk `constant` dari Oracle Code Conventions dan Google Java Style Guide.
  - Aturan penulisan akronim deterministik pada camel case dari Google Java Style Guide Section 5.3.
- Alasan pemilihan acuan: Ketiga dokumen merupakan standar resmi dan industri yang saling melengkapi, yakni validitas leksikal dan kata kunci dari JLS SE 17, taksonomi penamaan dari Oracle Code Conventions, serta aturan operasional yang dapat diperiksa secara mekanis dari Google Java Style Guide.

## 4. Rancangan DSL
- Karakteristik: External declarative DSL berbasis teks dengan dua blok utama, yaitu `policy <PolicyName> { ... }` untuk konfigurasi aturan dan `validate using <PolicyName> { ... }` untuk deklarasi simbol Java berlingkup.
- Pengguna: Mahasiswa, pengembang Java, dan peninjau kode yang memerlukan validasi konvensi penamaan secara statis dan terdokumentasi.
- Ruang lingkup: Validasi penamaan, kata kunci tercadang, karakter dan awalan terlarang, batas panjang, akronim, modifier, serta duplikasi ruang lingkup pada empat entitas Java yaitu `class`, `method`, `variable` termasuk parameter dan lokal, serta `constant`.

## 5. Grammar DSL
Definisi grammar Draft v0.1 untuk parser `LALR(1)` terdapat pada [grammar.lark](grammar.lark):

```lark
// =============================================================================
// Java Naming Convention DSL - Grammar EBNF (Draft v0.1, LALR(1))
// Proyek EAS Programming Language Pragmatics (PLP) - Kelas 2C
// Topik #2: Java Naming Convention DSL
// =============================================================================

start: statement+

statement: policy_block
         | validate_block

// -----------------------------------------------------------------------------
// 1. Blok Kebijakan Penamaan (Policy Block)
// -----------------------------------------------------------------------------

policy_block: "policy" IDENT "{" rule_block+ "}"

rule_block: "rule" "for" TARGET_KIND "{" directive+ "}"

directive: case_directive
         | length_directive
         | forbid_char_directive
         | forbid_prefix_directive
         | require_modifier_directive
         | allow_single_char_directive
         | strict_acronym_directive

case_directive: "case" CASE_STYLE ";"
length_directive: "length" SIGNED_INT ".." SIGNED_INT ";"
forbid_char_directive: "forbid_char" string_list ";"
forbid_prefix_directive: "forbid_prefix" string_list ";"
require_modifier_directive: "require_modifier" modifier_list ";"
allow_single_char_directive: "allow_single_char" string_list ";"
strict_acronym_directive: "strict_acronym" BOOL ";"

string_list: STRING ("," STRING)*
modifier_list: MODIFIER ("," MODIFIER)*

// -----------------------------------------------------------------------------
// 2. Blok Validasi Deklarasi Java (Validate Block)
// -----------------------------------------------------------------------------

validate_block: "validate" "using" IDENT "{" member_decl+ "}"

member_decl: modifiers member_body

modifiers: MODIFIER*

member_body: class_decl
           | constant_decl
           | variable_decl
           | method_decl

class_decl: "class" IDENT "{" member_decl* "}"
constant_decl: "constant" type_spec IDENT ";"
variable_decl: "variable" type_spec IDENT ";"
method_decl: "method" type_spec IDENT "(" param_list? ")" "{" local_decl* "}"

param_list: param_decl ("," param_decl)*
param_decl: "param" type_spec IDENT

local_decl: modifiers local_body

local_body: constant_decl
          | variable_decl

// Spesifikasi tipe Java: primitif, objek, qualified name, generik, dan array
type_spec: qualified_name generic_args? array_dim*
qualified_name: IDENT ("." IDENT)*
generic_args: "<" type_spec ("," type_spec)* ">"
array_dim: "[" "]"

// -----------------------------------------------------------------------------
// 3. Terminal dan Aturan Leksikal
// -----------------------------------------------------------------------------

TARGET_KIND: "class" | "method" | "variable" | "constant"

CASE_STYLE: "UpperCamelCase" | "lowerCamelCase" | "UPPER_SNAKE_CASE"

MODIFIER: "public" | "protected" | "private" | "static" | "final" | "abstract"

BOOL: "true" | "false"

// Identifier ASCII umum (menerima '_', '$', dan keyword Java di level lexer
// agar pelanggaran semantik dilaporkan dengan baris dan kolom yang akurat).
IDENT: /[A-Za-z_$][A-Za-z0-9_$]*/

STRING: ESCAPED_STRING

LINE_COMMENT: /\/\/[^\n]*/
HASH_COMMENT: /#[^\n]*/

%import common.ESCAPED_STRING
%import common.SIGNED_INT
%import common.WS

%ignore WS
%ignore LINE_COMMENT
%ignore HASH_COMMENT
```

## 6. Rules dan Semantic Analysis
Tahap analisis semantik dirancang dalam dua fase yang dijadwalkan untuk diimplementasikan pada Minggu 2:

- **Pass 1 - Policy Semantics:** `PS01` duplikasi nama policy atau target rule, `PS02` validitas rentang `length min .. max`, `PS03` resolusi referensi `validate using <PolicyName>`, `PS04` konflik atau duplikasi direktif dalam satu rule, dan `PS05` kombinasi `require_modifier` yang saling meniadakan.
- **Pass 2 - Java Symbol Naming, Scope, dan Modifiers:** `JN01` larangan Java reserved keyword, `JN02` karakter terlarang termasuk `$` dan `_`, `JN03` penamaan class `UpperCamelCase`, `JN04` penamaan method `lowerCamelCase`, `JN05` penamaan variable dan parameter `lowerCamelCase`, `JN06` penamaan constant `UPPER_SNAKE_CASE`, `JN07` kewajiban modifier `static final` pada constant level class, `JN08` batas panjang, awalan terlarang, serta pengecualian satu karakter, `JN09` aturan akronim `strict_acronym`, dan `JN10` deteksi duplikasi identifier pada ruang lingkup yang sama menggunakan scoped symbol table.

Pemetaan lengkap antara klausul standar resmi, kode aturan, dan konstruksi grammar tersedia pada [docs/rancangan-dsl.md](docs/rancangan-dsl.md).

## 7. Implementasi
Pada tahap Evaluasi Kemajuan Minggu 1, berkas [main.py](main.py) masih berupa kerangka awal yang memuat [grammar.lark](grammar.lark) menggunakan `Lark.open(..., parser="lalr", propagate_positions=True)` untuk memverifikasi bahwa definisi grammar bebas dari konflik `LALR(1)`.

Implementasi penuh `Transformer`, analisis semantik Pass 1 `PS01`-`PS05`, scoped symbol table dan mesin validasi Pass 2 `JN01`-`JN10`, serta antarmuka CLI pelaporan pelanggaran dijadwalkan pada Minggu 2.

Cara memverifikasi pemuatan grammar saat ini:
```powershell
python main.py
```

## 8. Pengujian
Dokumentasi verifikasi parsing Minggu 1 dan matriks skenario uji terencana tersedia pada [test_cases/test_cases.md](test_cases/test_cases.md) dengan berkas contoh input [test_cases/contoh_draf.dsl](test_cases/contoh_draf.dsl).

- **Terverifikasi pada Minggu 1:** Pemuatan `grammar.lark` melalui `main.py` dan parsing sintaksis `test_cases/contoh_draf.dsl` menghasilkan parse tree `LALR(1)` yang lengkap tanpa galat.
- **Dijadwalkan pada Minggu 2-3:** Eksekusi penuh seluruh 10 skenario uji `TC-01` hingga `TC-10` yang mencakup kasus valid, pelanggaran seluruh target penamaan, pelanggaran kata kunci dan ruang lingkup, kontradiksi policy, serta kesalahan sintaksis DSL.

## 9. Kesimpulan
Pada Minggu 1, fondasi Java Naming Convention DSL telah tersusun secara lengkap meliputi analisis tiga standar acuan resmi Java, pemetaan 15 aturan validasi `PS01`-`PS05` dan `JN01`-`JN10`, definisi `grammar.lark` Draft v0.1 yang terverifikasi bebas konflik `LALR(1)`, berkas contoh `test_cases/contoh_draf.dsl`, kerangka awal `main.py`, serta matriks pengujian terencana.

Keterbatasan pada tahap ini adalah logika `Transformer`, validator semantik dua tahap, dan eksekusi otomatis seluruh test case belum diimplementasikan karena dijadwalkan pada Minggu 2 dan Minggu 3.

## 10. Referensi
1. Oracle. *The Java Language Specification, Java SE 17 Edition - Chapter 3: Lexical Structure, Section 3.8 Identifiers dan Section 3.9 Keywords*, serta *Chapter 6: Names*. [https://docs.oracle.com/javase/specs/jls/se17/html/jls-3.html](https://docs.oracle.com/javase/specs/jls/se17/html/jls-3.html)
2. Oracle. *Code Conventions for the Java Programming Language - Section 9: Naming Conventions*. [https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html](https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html)
3. Google. *Google Java Style Guide - Section 5: Naming*. [https://google.github.io/styleguide/javaguide.html](https://google.github.io/styleguide/javaguide.html)
4. Lark Parser Documentation. [https://lark-parser.readthedocs.io/](https://lark-parser.readthedocs.io/)
