# Rancangan Java Naming Convention DSL

- **Proyek:** Java Naming Convention DSL
- **Folder Proyek:** `dsl-projects/kelas-2C/java-naming-validator/`
- **Mahasiswa:** Sulthan Faazaa Akbar Riyandoro - NIM 251524088 - Individu
- **Kelas:** D4 Teknik Informatika - Kelas 2C, Politeknik Negeri Bandung
- **Tahap:** Evaluasi Kemajuan Minggu 1

---

## 1. Latar Belakang dan Tujuan Pengembangan DSL

Konsistensi penamaan identifier pada kode sumber Java berdampak langsung terhadap keterbacaan, proses peninjauan kode, serta pemeliharaan sistem jangka panjang. Pada praktik pengembangan perangkat lunak, pelanggaran konvensi penamaan kerap muncul dalam bentuk penggunaan `snake_case` pada nama class atau method, penulisan konstanta tanpa `UPPER_SNAKE_CASE`, deklarasi konstanta tanpa modifier `static final`, penggunaan karakter `$` atau garis bawah pada awalan nama, maupun penulisan akronim dengan huruf kapital seluruhnya seperti `getURL` dan `XMLHttpRequest`.

Penerapan alat static analyzer umum sering mensyaratkan konfigurasi XML yang panjang atau dependensi build tool tertentu sehingga kurang praktis untuk pembelajaran perancangan bahasa. **Java Naming Convention DSL** dikembangkan dengan tujuan sebagai berikut:

1. Menyediakan bahasa deklaratif berbasis teks yang ringkas untuk mendefinisikan kebijakan penamaan Java secara eksplisit melalui blok `policy` serta mendeklarasikan struktur simbol Java melalui blok `validate using`.
2. Menerjemahkan ketentuan resmi dari tiga standar acuan Java ke dalam tata bahasa EBNF yang dapat dikompilasi secara deterministik menggunakan parser Lark berjenis `LALR(1)`.
3. Memisahkan tahap analisis leksikal dan sintaksis dari tahap analisis semantik dua fase, yaitu validasi konsistensi internal kebijakan `PS01`-`PS05` dan validasi penamaan, ruang lingkup, serta modifier simbol Java `JN01`-`JN10`.

---

## 2. Ruang Lingkup dan Pengguna DSL

- **Pengguna Target:** Mahasiswa, pengembang perangkat lunak Java, dan peninjau kode yang membutuhkan mekanisme statis yang terstruktur untuk memeriksa kepatuhan penamaan identifier Java.
- **Ruang Lingkup Validasi:** Mencakup empat entitas utama sesuai topik tugas, yaitu `class`, `method`, `variable` termasuk parameter method dan variabel lokal, serta `constant`, beserta pengecekan kata kunci tercadang Java, karakter dan awalan terlarang, kesesuaian modifier, batas panjang identifier, penulisan akronim, dan duplikasi nama dalam ruang lingkup yang sama.
- **Batasan Non-Tujuan:** DSL ini bukan compiler bytecode Java dan tidak mengeksekusi badan ekspresi atau aliran kontrol kode Java. Fokus DSL berada pada deklarasi kebijakan penamaan serta deklarasi struktur simbol dan modifier untuk analisis statis.

---

## 3. Identifikasi dan Analisis Standar Acuan Resmi

Penyusunan grammar dan aturan validasi pada Java Naming Convention DSL didasarkan pada tiga sumber acuan resmi yang saling melengkapi.

### 3.1 Oracle Java Language Specification Java SE 17 - Section 3.8 dan Section 3.9

- **Sumber Resmi:** [https://docs.oracle.com/javase/specs/jls/se17/html/jls-3.html](https://docs.oracle.com/javase/specs/jls/se17/html/jls-3.html)
- **Ruang Lingkup dan Prinsip:** Spesifikasi bahasa resmi Java SE 17 menetapkan aturan fundamental mengenai struktur leksikal identifier dan daftar kata kunci tercadang pada compiler Java.
- **Ketentuan yang Diadopsi:**
  1. **JLS SE 17 Section 3.8 - Identifiers:** Identifier Java terdiri atas huruf, angka, garis bawah `_`, dan simbol mata uang `$`. Secara normatif, JLS menegaskan bahwa simbol `$` hanya diperuntukkan bagi kode hasil generasi mekanis atau akses kode warisan, sehingga harus dihindari pada kode buatan manusia, dan identifier tidak boleh berupa satu karakter garis bawah `_` saja sejak Java 9.
  2. **JLS SE 17 Section 3.9 - Keywords:** Kata kunci tercadang seperti `class`, `return`, `int`, `package`, `public`, `static`, `final`, serta literal boolean dan null yaitu `true`, `false`, dan `null` dilarang digunakan sebagai nama identifier.
  3. **JLS SE 17 Section 6.3 dan 6.4 - Scope of a Declaration:** Deklarasi tidak boleh menduplikasi nama identifier dalam ruang lingkup lokal yang sama seperti antar-field dalam satu class atau antar-parameter dan variabel lokal dalam satu method.

### 3.2 Oracle Code Conventions for the Java Programming Language - Section 9 Naming Conventions

- **Sumber Resmi:** [https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html](https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html)
- **Ruang Lingkup dan Prinsip:** Pedoman klasik dari Sun Microsystems dan Oracle yang menetapkan taksonomi gaya penamaan standar untuk seluruh elemen bahasa Java agar kode mudah dipahami secara seragam lintas proyek.
- **Ketentuan yang Diadopsi:**
  1. **Classes:** Menggunakan kata benda dengan gaya `UpperCamelCase` yaitu huruf pertama tiap kata berupa huruf kapital, misalnya `OrderService`.
  2. **Methods:** Menggunakan kata kerja dengan gaya `lowerCamelCase` yaitu huruf pertama berupa huruf kecil dan huruf awal kata berikutnya berupa huruf kapital, misalnya `processOrder`.
  3. **Variables:** Menggunakan gaya `lowerCamelCase`, menghindari awalan `_` atau `$`, serta mengizinkan nama satu karakter khusus untuk variabel sementara berumur pendek seperti `i`, `j`, `k`, `x`, dan `y`.
  4. **Constants:** Variabel yang dideklarasikan dengan `static final` sebagai konstanta menggunakan huruf kapital seluruhnya dengan pemisah garis bawah `UPPER_SNAKE_CASE`, misalnya `MAX_RETRY_COUNT`.

### 3.3 Google Java Style Guide - Section 5.1, Section 5.2, dan Section 5.3

- **Sumber Resmi:** [https://google.github.io/styleguide/javaguide.html](https://google.github.io/styleguide/javaguide.html)
- **Ruang Lingkup dan Prinsip:** Standar gaya penulisan kode Java modern berskala industri yang merumuskan aturan penamaan secara deterministik sehingga dapat diperiksa oleh perangkat lunak secara otomatis tanpa ambiguitas.
- **Ketentuan yang Diadopsi:**
  1. **Section 5.1 - Rules common to all identifiers:** Identifier hanya menggunakan huruf dan angka ASCII serta garis bawah khusus pada konstanta; karakter khusus maupun awalan dan akhiran garis bawah dilarang.
  2. **Section 5.2.2 hingga 5.2.7 - Rules by identifier type:** Menegaskan `UpperCamelCase` untuk class, `lowerCamelCase` untuk method, parameter, field non-konstanta, dan variabel lokal, serta `UPPER_SNAKE_CASE` khusus untuk konstanta `static final` yang bersifat immutable.
  3. **Section 5.3 - Camel case defined:** Menetapkan algoritma deterministik penulisan akronim dalam camel case, yakni akronim diperlakukan sebagai satu kata biasa dengan hanya huruf pertama yang kapital seperti `XmlHttpRequest` dan `getUrl`, bukan `XMLHttpRequest` atau `getURL`.

### 3.4 Argumentasi Logis Pemilihan dan Kombinasi Ketiga Acuan

Penggunaan satu standar saja tidak memadai untuk merancang validator statis yang lengkap dan akurat:

- **JLS SE 17** diperlukan karena menyediakan batas validitas bahasa formal terkait kata kunci tercadang, simbol `$`, dan aturan ruang lingkup yang tidak dibahas secara formal oleh pedoman gaya saja.
- **Oracle Code Conventions** menyediakan klasifikasi konseptual keempat target utama tugas yaitu `class`, `method`, `variable`, dan `constant` beserta pengecualian variabel loop satu karakter.
- **Google Java Style Guide** melengkapi Oracle Code Conventions yang bersifat umum dengan definisi operasional yang deterministik, terutama pada perlakuan akronim di Section 5.3 serta ketegasan penggunaan garis bawah dan modifier `static final` pada konstanta di Section 5.2.4.

Kombinasi ketiganya menghasilkan aturan yang sah secara spesifikasi bahasa, relevan secara industri, dan dapat diterjemahkan secara langsung ke dalam aturan `grammar.lark` serta pemeriksaan semantik deterministik.

---

## 4. Matriks Keterkaitan Standar Acuan ke Grammar dan Rules DSL

### 4.1 Aturan Semantik Kebijakan - Pass 1

| Rule ID | Sumber Acuan / Rasional | Konstruksi di `grammar.lark` | Ketentuan Validasi Rencana Minggu 2 | Status |
|---|---|---|---|---|
| `PS01` | Integritas definisi kebijakan DSL | `policy_block`, `rule_block`, `TARGET_KIND` | Menolak nama `policy` yang duplikat dan menolak lebih dari satu blok `rule for <target>` untuk target yang sama dalam satu policy | Dirancang - Minggu 2 |
| `PS02` | Konsistensi batasan numerik | `length_directive`, `SIGNED_INT` | Memastikan nilai `min >= 1` dan `min <= max` pada `length <min> .. <max>` | Dirancang - Minggu 2 |
| `PS03` | Resolusi simbol kebijakan | `validate_block`, `policy_block` | Memastikan nama policy pada `validate using <PolicyName>` telah didefinisikan sebelumnya pada berkas DSL | Dirancang - Minggu 2 |
| `PS04` | Konsistensi antar-direktif aturan | `directive`, `allow_single_char_directive`, `forbid_char_directive`, `forbid_prefix_directive` | Menolak duplikasi direktif tunggal seperti `case`, `length`, atau `strict_acronym` dalam satu rule, serta menolak konflik karakter yang masuk `allow_single_char` sekaligus `forbid_char` atau `forbid_prefix` | Dirancang - Minggu 2 |
| `PS05` | JLS SE 17 - Modifier compatibility | `require_modifier_directive`, `modifier_list`, `MODIFIER` | Menolak kombinasi modifier wajib yang saling meniadakan seperti lebih dari satu access modifier atau kombinasi `abstract` bersama `final` | Dirancang - Minggu 2 |

### 4.2 Aturan Validasi Simbol Java - Pass 2

| Rule ID | Sumber Acuan Resmi | Konstruksi di `grammar.lark` | Ketentuan Validasi Rencana Minggu 2 | Status |
|---|---|---|---|---|
| `JN01` | JLS SE 17 Sec. 3.9 - Keywords | `IDENT` pada `class_decl`, `method_decl`, `variable_decl`, `constant_decl`, `param_decl` | Menolak seluruh reserved keyword Java dan literal `true`, `false`, `null` sebagai nama simbol | Dirancang - Minggu 2 |
| `JN02` | JLS SE 17 Sec. 3.8; Google Sec. 5.1 | `forbid_char_directive`, `IDENT` | Menolak identifier yang memuat karakter terlarang seperti `$` atau `_` sesuai aturan target dan menolak identifier tunggal `_` | Dirancang - Minggu 2 |
| `JN03` | Oracle Sec. 9; Google Sec. 5.2.2 | `class_decl`, `case_directive` dengan `UpperCamelCase` | Memvalidasi nama `class` agar memenuhi pola `UpperCamelCase` | Dirancang - Minggu 2 |
| `JN04` | Oracle Sec. 9; Google Sec. 5.2.3 | `method_decl`, `case_directive` dengan `lowerCamelCase` | Memvalidasi nama `method` agar memenuhi pola `lowerCamelCase` | Dirancang - Minggu 2 |
| `JN05` | Oracle Sec. 9; Google Sec. 5.2.5-5.2.7 | `variable_decl`, `param_decl`, `local_decl`, `case_directive` dengan `lowerCamelCase` | Memvalidasi field non-konstanta, parameter method, dan variabel lokal agar memenuhi `lowerCamelCase` | Dirancang - Minggu 2 |
| `JN06` | Oracle Sec. 9; Google Sec. 5.2.4 | `constant_decl`, `case_directive` dengan `UPPER_SNAKE_CASE` | Memvalidasi nama `constant` agar memenuhi pola `UPPER_SNAKE_CASE` | Dirancang - Minggu 2 |
| `JN07` | Oracle Sec. 9; Google Sec. 5.2.4 | `constant_decl`, `modifiers`, `require_modifier_directive` | Memvalidasi kesesuaian modifier terhadap peran konstanta yaitu mewajibkan `static` dan `final` pada deklarasi `constant` level class | Dirancang - Minggu 2 |
| `JN08` | Oracle Sec. 9; Google Sec. 5.2.7 | `length_directive`, `forbid_prefix_directive`, `allow_single_char_directive` | Memvalidasi panjang identifier dalam rentang `min .. max`, menolak awalan pada `forbid_prefix`, dan mengizinkan nama satu karakter hanya jika terdaftar pada `allow_single_char` | Dirancang - Minggu 2 |
| `JN09` | Google Sec. 5.3 - Camel case defined | `strict_acronym_directive`, `IDENT` pada `UpperCamelCase` atau `lowerCamelCase` | Saat `strict_acronym true`, menolak urutan dua atau lebih huruf kapital beruntun pada akronim seperti `XMLHttpRequest` atau `getURL` | Dirancang - Minggu 2 |
| `JN10` | JLS SE 17 Sec. 6.3-6.4 - Scope | `class_decl`, `method_decl`, `member_decl`, `param_decl`, `local_decl` | Mendeteksi duplikasi nama identifier dalam ruang lingkup yang sama menggunakan scoped symbol table | Dirancang - Minggu 2 |

---

## 5. Rancangan Grammar EBNF - `grammar.lark`

### 5.1 Struktur Leksikal dan Non-Terminal

Grammar disusun dalam format EBNF Lark untuk parser `LALR(1)` dengan keputusan desain teknis sebagai berikut:

1. **Pemfaktoran Awalan Modifier:** Deklarasi `class`, `constant`, `variable`, dan `method` berbagi awalan opsional `modifiers`. Pemfaktoran `member_decl: modifiers member_body` serta `local_decl: modifiers local_body` menghilangkan potensi konflik reduce-reduce pada tabel parsing `LALR(1)`.
2. **Penerimaan Identifier Umum pada Level Lexer:** Terminal `IDENT` didefinisikan sebagai `/[A-Za-z_$][A-Za-z0-9_$]*/` sehingga nama dengan awalan `_`, karakter `$`, maupun Java reserved keywords seperti `return`, `int`, dan `package` tetap diterima pada tahap parsing. Strategi ini memungkinkan tahap analisis semantik di Minggu 2 melaporkan pelanggaran `JN01` dan `JN02` beserta nomor baris dan kolom secara presisi.
3. **Dukungan Spesifikasi Tipe Java:** Aturan `type_spec` mendukung tipe primitif, nama terkualifikasi dengan titik, argumen generik bersarang seperti `List<Order>`, dan dimensi array seperti `String[]`.
4. **Dukungan Komentar:** Komentar satu baris bergaya `//` dan `#` diabaikan melalui `%ignore`.

### 5.2 Definisi Lengkap `grammar.lark` - Draft v0.1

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

---

## 6. Rancangan Tahapan Semantic Analysis - Rencana Minggu 2

Setelah parse tree dihasilkan oleh Lark dengan opsi `propagate_positions=True`, implementasi pada Minggu 2 akan mengeksekusi dua fase analisis semantik secara berurutan.

### 6.1 Pass 1 - Analisis Semantik Policy

1. Mengubah parse tree menjadi representasi struktur data AST Python menggunakan kelas turunan `lark.Transformer` yang mempertahankan informasi baris dan kolom.
2. Membangun registri policy `dict[str, Policy]` sambil memeriksa `PS01` untuk duplikasi nama policy dan duplikasi target rule.
3. Memverifikasi konsistensi setiap direktif dalam rule terhadap `PS02` untuk validitas rentang `length`, `PS04` untuk duplikasi dan kontradiksi antar-direktif, serta `PS05` untuk kombinasi modifier wajib yang saling meniadakan.
4. Memastikan setiap blok `validate using <PolicyName>` merujuk pada policy yang terdaftar sesuai `PS03`.

### 6.2 Pass 2 - Analisis Semantik Deklarasi Java dan Scoped Symbol Table

1. Membangun scoped symbol table bertingkat yang memisahkan ruang lingkup global deklarasi class, ruang lingkup anggota class untuk field dan method, serta ruang lingkup lokal method untuk parameter dan variabel lokal guna menegakkan `JN10`.
2. Memeriksa setiap identifier terhadap daftar reserved keyword dan literal khusus Java sesuai `JN01` sebelum menerapkan aturan gaya penamaan.
3. Menerapkan aturan policy sesuai target simbol yaitu `class` untuk `JN03`, `method` untuk `JN04`, `variable` dan `param` untuk `JN05`, serta `constant` untuk `JN06` dan `JN07`.
4. Memeriksa pelanggaran karakter terlarang `JN02`, batas panjang, awalan terlarang, serta pengecualian satu karakter `JN08`, dan deteksi akronim kapital berurutan saat `strict_acronym true` sesuai `JN09`.
5. Mengumpulkan seluruh temuan pelanggaran secara terstruktur dengan kode aturan, tingkat keparahan, baris, kolom, dan pesan diagnostik yang eksplisit.

---

## 7. Peta Jalan Pengerjaan 3 Minggu

| Minggu | Fokus Tahapan | Luaran Utama | Status |
|---|---|---|---|
| Minggu 1 | Evaluasi Kemajuan - Standar Acuan, Grammar, dan Rancangan | `docs/rancangan-dsl.md`, `grammar.lark` Draft v0.1 terverifikasi `LALR(1)`, kerangka awal `main.py`, `test_cases/contoh_draf.dsl`, rencana `test_cases/test_cases.md`, dan `README.md` | Selesai pada 2026-12-18 |
| Minggu 2 | Implementasi Core Engine di `main.py` | Implementasi Lark `Transformer`, Pass 1 semantic validator `PS01`-`PS05`, Pass 2 scoped symbol table dan naming validator `JN01`-`JN10`, serta CLI pelaporan diagnostik | Direncanakan |
| Minggu 3 | Pengujian Menyeluruh, Penyempurnaan, dan Pengumpulan Akhir | Eksekusi penuh seluruh skenario valid dan invalid, pembaruan hasil aktual pada `test_cases/test_cases.md` dan `README.md`, sinkronisasi dengan `upstream`, serta pengajuan Pull Request resmi | Direncanakan |
