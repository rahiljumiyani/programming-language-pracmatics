# Rancangan SQL Query Validation DSL

**Mata Kuliah:** Programming Language Pragmatics (PLP) Praktik  
**Nama Proyek:** SQL Query Validation DSL  
**Anggota Kelompok:** Nesya dan Syaqila  
**Status Dokumen:** Rancangan awal — perlu disesuaikan setelah pengujian implementasi

---

## 1. Latar Belakang

SQL digunakan untuk mengambil dan mengelola data pada basis data. Dalam penulisan query, programmer perlu memperhatikan struktur sintaks dan aturan tertentu agar query mudah dibaca, konsisten, serta sesuai dengan kebutuhan sistem.

Dalam praktiknya, query dapat memiliki struktur yang tidak lengkap atau melanggar kebijakan penulisan tertentu. Contohnya adalah penggunaan `SELECT *` ketika kolom seharusnya ditulis secara eksplisit, kondisi `WHERE` yang tidak lengkap, atau penggunaan `JOIN` tanpa kondisi penghubung yang diwajibkan oleh proyek.

Oleh karena itu, kelompok mengembangkan **SQL Query Validation DSL**, yaitu bahasa khusus dengan ruang lingkup terbatas untuk memeriksa struktur dan aturan penulisan query SQL. Validator akan menerima query, memeriksa struktur berdasarkan grammar, menjalankan pemeriksaan tambahan yang diperlukan, lalu menampilkan status dan pesan kesalahan.

> **Batas klaim:** validator ini memeriksa query berdasarkan subset SQL dan kebijakan yang ditentukan kelompok. Hasil `VALID` berarti query lolos pemeriksaan DSL, bukan jaminan bahwa query pasti dapat dijalankan pada suatu database atau bahwa query sepenuhnya aman.

## 2. Tujuan Pengembangan

Tujuan proyek ini adalah:

1. Merancang bahasa dengan grammar yang mendefinisikan subset sintaks SQL yang didukung.
2. Membuat aturan validasi untuk `SELECT`, `WHERE`, `JOIN`, dan pembatasan jenis query.
3. Mengimplementasikan parser dan proses validasi menggunakan Python dan Lark.
4. Menerapkan semantic analysis sesuai kebutuhan, terutama untuk memeriksa konsistensi referensi tabel dalam query.
5. Menyediakan test case valid dan tidak valid serta pesan kesalahan yang informatif.

## 3. Standar dan Praktik Acuan

Proyek menggunakan tiga referensi yang mempunyai fungsi berbeda.

### 3.1 PostgreSQL Documentation

**Sumber:**  
https://www.postgresql.org/docs/current/sql-select.html

**Bagian yang dipelajari:**

- Struktur perintah `SELECT`.
- Daftar ekspresi atau kolom yang dipilih.
- Klausa `FROM`.
- Klausa `WHERE`.
- Struktur penggabungan tabel (`JOIN`).

**Penerapan dalam proyek:**

Dokumentasi PostgreSQL digunakan sebagai acuan untuk memahami sintaks SQL yang akan didukung. Proyek tidak bermaksud mengimplementasikan seluruh fitur SQL atau seluruh sintaks PostgreSQL.

Untuk pembahasan `JOIN`, dokumentasi table expressions juga relevan:  
https://www.postgresql.org/docs/current/queries-table-expressions.html

### 3.2 SQL Style Guide

**Sumber:**  
https://www.sqlstyle.guide/

**Praktik yang dipelajari:**

- Konsistensi penggunaan huruf kapital pada keyword.
- Penggunaan whitespace dan indentation.
- Keterbacaan dan konsistensi penulisan query.
- Penamaan identifier yang deskriptif.

**Penerapan dalam proyek:**

Style guide digunakan sebagai referensi praktik penulisan agar query lebih konsisten dan mudah dibaca. Tidak semua rekomendasi style guide harus menjadi aturan wajib pada versi awal DSL.

### 3.3 SQLFluff Rules Documentation

**Sumber:**  
https://docs.sqlfluff.com/en/stable/reference/rules.html

SQLFluff digunakan sebagai referensi contoh pemeriksaan atau linting SQL, bukan sebagai standar SQL formal.

Aturan yang dipelajari:

| Kode | Pokok aturan | Hubungan dengan proyek |
|---|---|---|
| CV03 | Select trailing comma | Menjadi referensi untuk aturan daftar kolom `SELECT` yang tidak boleh diakhiri koma. |
| CV09 | Blocked words | Menjadi referensi untuk gagasan pembatasan kata atau perintah tertentu. |
| CV12 | Join condition | Menjadi referensi praktik penulisan kondisi JOIN menggunakan `ON`. |

**Catatan:** aturan SQLFluff mempunyai definisi dan konfigurasi spesifik. Kelompok mengambilnya sebagai referensi, bukan mengklaim bahwa aturan internal proyek identik sepenuhnya dengan aturan SQLFluff.

## 4. Alasan Pemilihan Acuan

Ketiga referensi dipilih karena saling melengkapi:

1. **PostgreSQL Documentation** membantu kelompok memahami struktur sintaks SQL yang akan didukung.
2. **SQL Style Guide** membantu kelompok menentukan praktik penulisan yang konsisten dan mudah dibaca.
3. **SQLFluff** memberikan contoh aturan pemeriksaan SQL yang dapat dipelajari ketika merancang rules proyek.

Ketentuan dari referensi tersebut dipilih dan disesuaikan dengan ruang lingkup DSL. Dengan demikian, perlu dibedakan antara:

- **Sintaks SQL:** struktur bahasa yang menjadi acuan.
- **Praktik penulisan:** rekomendasi untuk konsistensi dan keterbacaan.
- **Kebijakan kelompok:** batasan tambahan yang sengaja diterapkan oleh DSL.

## 5. Pemetaan Acuan ke Rancangan DSL

| Referensi | Bagian/praktik yang dipelajari | Penerapan pada rancangan |
|---|---|---|
| PostgreSQL `SELECT` | Struktur `SELECT`, daftar ekspresi, dan `FROM` | Grammar untuk statement SELECT, daftar kolom, dan sumber tabel |
| PostgreSQL `SELECT` | Klausa `WHERE` dan kondisi pencarian | Grammar kondisi WHERE |
| PostgreSQL table expressions | Struktur JOIN dan kondisi penggabungan | Grammar JOIN dengan ON |
| SQL Style Guide | Kapitalisasi keyword | Praktik konsistensi penulisan keyword |
| SQL Style Guide | Whitespace dan indentation | Rekomendasi format query; dapat menjadi pemeriksaan tambahan jika diimplementasikan |
| SQLFluff CV03 | Trailing comma pada daftar SELECT | Rules SEL04 |
| SQLFluff CV09 | Blocked words | Referensi untuk kebijakan pembatasan statement |
| SQLFluff CV12 | Praktik kondisi JOIN menggunakan ON | Referensi untuk keputusan kelompok membatasi JOIN menggunakan ON |

Pemetaan ini menunjukkan bagaimana referensi digunakan dalam perancangan. Penerapan aktual setiap aturan tetap harus dibuktikan melalui grammar, kode, dan test case.

## 6. Keputusan dan Ruang Lingkup DSL

### 6.1 Jenis query yang didukung

Versi awal DSL difokuskan pada **satu statement `SELECT` dalam satu input**.

Statement `INSERT`, `UPDATE`, `DELETE`, dan perintah DDL seperti `DROP` serta `TRUNCATE` tidak termasuk fitur yang didukung.

### 6.2 Aturan SELECT

- Query harus diawali statement `SELECT`.
- Daftar kolom harus ditulis secara eksplisit.
- Penggunaan `SELECT *` tidak diperbolehkan sebagai kebijakan kelompok.
- Klausa `FROM` diwajibkan oleh DSL.

**Catatan:** SQL secara umum mempunyai bentuk `SELECT` tertentu yang dapat digunakan tanpa `FROM`. Kewajiban `FROM` pada proyek ini adalah pembatasan DSL, bukan klaim bahwa semua SQL wajib memiliki `FROM`.

### 6.3 Aturan WHERE

- Klausa `WHERE` bersifat opsional.
- Jika `WHERE` digunakan, kondisinya harus lengkap.
- Kondisi perbandingan harus memiliki operand kiri, operator, dan operand kanan.
- Operator logika `AND` atau `OR` harus menghubungkan kondisi yang lengkap.

### 6.4 Aturan JOIN

- Versi awal mendukung JOIN yang menggunakan klausa `ON`.
- Kondisi `ON` harus lengkap.
- Penggunaan `USING` dan `NATURAL JOIN` tidak termasuk ruang lingkup versi awal.
- Jenis JOIN yang didukung perlu ditetapkan pada implementasi, misalnya `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, dan `FULL OUTER JOIN`.

**Catatan:** kewajiban menggunakan `ON` merupakan keputusan desain kelompok. SQL juga menyediakan bentuk JOIN lain, sehingga pembatasan ini tidak boleh disebut sebagai kewajiban universal SQL.

### 6.5 Fitur yang belum didukung

Untuk menjaga ruang lingkup tetap terukur, fitur berikut belum menjadi target versi awal:

- Subquery.
- `GROUP BY` dan `HAVING`.
- `ORDER BY`.
- Common Table Expression (`WITH`).
- Set operation seperti `UNION`.
- Fungsi agregat dan ekspresi SQL yang kompleks.
- Banyak statement dalam satu input.
- Validasi keberadaan tabel dan kolom terhadap database nyata.

Fitur tersebut dapat dipertimbangkan sebagai pengembangan lanjutan setelah fitur inti berjalan.

## 7. Rules Specification

Rules Specification merupakan daftar ketentuan yang digunakan untuk memeriksa query. ID aturan digunakan agar aturan mudah dirujuk dalam kode, test case, dokumentasi, dan pesan error.

### 7.1 Rules SELECT

| ID | Nama aturan | Ketentuan | Contoh valid | Contoh tidak valid | Pesan error |
|---|---|---|---|---|---|
| SEL01 | SELECT wajib ada | Input harus berupa statement SELECT yang didukung. | `SELECT nama FROM mahasiswa;` | `DELETE FROM mahasiswa;` | `Statement tidak didukung. Gunakan SELECT.` |
| SEL02 | Kolom eksplisit | `SELECT *` tidak diperbolehkan. | `SELECT nama FROM mahasiswa;` | `SELECT * FROM mahasiswa;` | `SEL02: SELECT * tidak diperbolehkan. Tuliskan kolom secara eksplisit.` |
| SEL03 | FROM wajib ada | Query SELECT harus mempunyai klausa FROM. | `SELECT nama FROM mahasiswa;` | `SELECT nama;` | `SEL03: Klausa FROM wajib digunakan.` |
| SEL04 | Tidak ada trailing comma | Daftar kolom SELECT tidak boleh diakhiri koma. | `SELECT nama, nim FROM mahasiswa;` | `SELECT nama, nim, FROM mahasiswa;` | `SEL04: Daftar kolom SELECT tidak boleh diakhiri koma.` |

### 7.2 Rules WHERE

| ID | Nama aturan | Ketentuan | Contoh valid | Contoh tidak valid | Pesan error |
|---|---|---|---|---|---|
| WHR01 | Kondisi WHERE wajib lengkap | Jika WHERE digunakan, harus diikuti kondisi. | `WHERE umur > 18` | `WHERE` | `WHR01: WHERE harus diikuti kondisi.` |
| WHR02 | Operand dan operator lengkap | Kondisi perbandingan harus memiliki operand kiri, operator, dan operand kanan. | `WHERE umur > 18` | `WHERE umur >` | `WHR02: Kondisi WHERE tidak lengkap.` |
| WHR03 | Operator logika lengkap | AND/OR harus memiliki kondisi di kedua sisi. | `WHERE umur > 18 AND status = 'Aktif'` | `WHERE umur > 18 AND` | `WHR03: Operator logika harus diikuti kondisi.` |

### 7.3 Rules JOIN

| ID | Nama aturan | Ketentuan | Contoh valid | Contoh tidak valid | Pesan error |
|---|---|---|---|---|---|
| JOIN01 | JOIN wajib memiliki ON | JOIN yang didukung harus diikuti tabel tujuan dan ON. | `JOIN jurusan ON mahasiswa.id_jurusan = jurusan.id_jurusan` | `JOIN jurusan` | `JOIN01: JOIN harus memiliki kondisi ON.` |
| JOIN02 | Kondisi ON lengkap | ON harus mempunyai operand kiri, operator, dan operand kanan. | `ON mahasiswa.id_jurusan = jurusan.id_jurusan` | `ON mahasiswa.id_jurusan =` | `JOIN02: Kondisi ON tidak lengkap.` |

### 7.4 Rules pembatasan query

| ID | Nama aturan | Ketentuan | Contoh valid | Contoh tidak valid | Pesan error |
|---|---|---|---|---|---|
| REST01 | DELETE dilarang | Statement DELETE tidak didukung. | `SELECT nama FROM mahasiswa;` | `DELETE FROM mahasiswa;` | `REST01: DELETE tidak didukung. Gunakan SELECT.` |
| REST02 | DROP dilarang | Statement DROP tidak didukung. | `SELECT nama FROM mahasiswa;` | `DROP TABLE mahasiswa;` | `REST02: DROP tidak didukung.` |
| REST03 | TRUNCATE dilarang | Statement TRUNCATE tidak didukung. | `SELECT nama FROM mahasiswa;` | `TRUNCATE TABLE mahasiswa;` | `REST03: TRUNCATE tidak didukung.` |

**Catatan cakupan:** karena versi awal hanya menerima SELECT, `INSERT` dan `UPDATE` juga ditolak sebagai statement yang tidak didukung, meskipun belum mempunyai ID aturan khusus. Kelompok dapat menambahkan ID tersendiri jika ingin menampilkan pesan yang berbeda untuk masing-masing statement.

### 7.5 Tujuan penerapan rules

- SEL01–SEL04 memastikan struktur dasar SELECT mengikuti kebijakan DSL.
- WHR01–WHR03 memastikan kondisi WHERE yang digunakan lengkap.
- JOIN01–JOIN02 memastikan JOIN yang didukung mempunyai kondisi ON yang lengkap.
- REST01–REST03 membatasi statement yang tidak didukung oleh DSL.

## 8. Perbedaan Grammar dan Rules

Grammar dan rules saling berhubungan, tetapi mempunyai fungsi berbeda.

| Aspek | Grammar | Rules Validation |
|---|---|---|
| Fungsi | Mendefinisikan struktur bahasa yang diterima parser | Memeriksa kebijakan yang harus dipenuhi query |
| Bentuk implementasi | File `grammar.lark` | Pemeriksaan dalam Python setelah parsing atau pada tahap pemeriksaan khusus |
| Contoh | SELECT diikuti daftar kolom dan FROM | SELECT * dilarang |
| Hasil jika gagal | Syntax/parsing error | Validation error dengan ID aturan |

Contoh:

```sql
SELECT * FROM mahasiswa;
```

Grammar dapat mengenali struktur tersebut jika grammar mengizinkan token `*`. Setelah parsing berhasil, Rules Validation memeriksa SEL02 dan menolak query karena penggunaan `SELECT *` dilarang.

## 9. Rancangan Grammar DSL

Grammar mendefinisikan bentuk query yang dapat dibaca parser. Rancangan berikut merupakan **draft subset SQL**, bukan grammar SQL lengkap dan belum dianggap final sebelum diuji dengan Lark.

Contoh rancangan `grammar.lark`:

```lark
start: select_stmt

select_stmt: SELECT select_list FROM table_ref join_clause* where_clause? ";"?

select_list: select_item ("," select_item)*
?select_item: column_ref | "*"

table_ref: NAME

join_clause: join_type? "JOIN"i table_ref "ON"i condition

join_type: "INNER"i
         | "LEFT"i "OUTER"i?
         | "RIGHT"i "OUTER"i?
         | "FULL"i "OUTER"i?

where_clause: "WHERE"i condition

?condition: comparison (LOGIC comparison)*
comparison: operand COMP_OP operand

?operand: column_ref
        | STRING
        | NUMBER

column_ref: NAME ("." NAME)?

SELECT: "SELECT"i
FROM: "FROM"i
LOGIC: "AND"i | "OR"i
COMP_OP: "=" | "!=" | "<>" | ">" | "<" | ">=" | "<="

NAME: /[a-zA-Z_][a-zA-Z0-9_]*/
STRING: /'[^']*'/
NUMBER: /[0-9]+/

%import common.WS
%ignore WS
```

### 9.1 Penjelasan bagian grammar

| Aturan | Fungsi |
|---|---|
| `start` | Titik awal parsing |
| `select_stmt` | Menentukan urutan utama query SELECT |
| `select_list` | Memastikan terdapat minimal satu item pada daftar SELECT |
| `select_item` | Mengenali kolom atau tanda `*` agar SELECT * dapat ditolak oleh SEL02 |
| `table_ref` | Mengenali nama tabel |
| `join_clause` | Mengenali JOIN dengan tabel tujuan dan ON |
| `join_type` | Membatasi jenis JOIN yang didukung pada draft |
| `where_clause` | Mengenali klausa WHERE |
| `condition` | Mengenali kondisi perbandingan yang dapat dihubungkan AND/OR |
| `comparison` | Mengenali operand, operator, dan operand |
| `column_ref` | Mengenali nama kolom biasa atau kolom berkualifikasi tabel |
| `NAME`, `STRING`, `NUMBER` | Mengenali identifier, literal string, dan angka |
| `%ignore WS` | Mengabaikan whitespace saat parsing |

### 9.2 Hal yang perlu diuji dan disempurnakan

Draft ini masih mempunyai batasan:

1. Bentuk kondisi dengan tanda kurung belum didukung.
2. Prioritas AND dan OR perlu ditentukan dan diuji.
3. Alias tabel belum didukung dalam draft ini.
4. Nama identifier yang sama dengan keyword perlu diuji.
5. Literal string baru menangani bentuk sederhana.
6. Komentar SQL belum ditangani secara eksplisit.
7. Grammar belum mendukung subquery, fungsi, ekspresi kompleks, dan banyak fitur SQL lain.
8. Pesan error khusus perlu dihubungkan dengan ID rules.

Grammar perlu diuji langsung menggunakan versi Lark yang dipakai kelompok. Jangan menyatakan semua contoh SQL sudah didukung sebelum pengujian berhasil.

## 10. Rancangan Semantic Analysis

Semantic Analysis dilakukan setelah parsing berhasil untuk memeriksa hubungan atau konsistensi antarbagian query yang tidak cukup diperiksa hanya dari bentuk sintaks.

Pada versi awal, semantic analysis direncanakan berfokus pada referensi tabel dalam query.

| ID | Pemeriksaan | Contoh kondisi |
|---|---|---|
| SEM01 | Konsistensi referensi tabel JOIN | Referensi tabel pada kondisi ON harus sesuai dengan tabel yang terlibat dalam FROM/JOIN |
| SEM02 | Kualifikasi kolom | Jika kolom menggunakan awalan nama tabel, tabel tersebut harus dikenal dalam query |

Contoh:

```sql
SELECT mahasiswa.nama
FROM mahasiswa
JOIN jurusan
ON mahasiswa.id_jurusan = dosen.id_jurusan;
```

Struktur query dapat terbaca oleh parser, tetapi referensi `dosen` tidak diperkenalkan melalui FROM atau JOIN. Pemeriksaan semantic dapat menandai referensi tersebut sebagai tidak konsisten.

**Batasan:** pemeriksaan ini hanya berdasarkan referensi yang tertulis di dalam query. Untuk memastikan tabel dan kolom benar-benar tersedia pada database, program harus memperoleh metadata skema database. Fitur tersebut belum menjadi target versi awal.

## 11. Rancangan Alur Implementasi

Komponen utama program:

| Komponen | Fungsi |
|---|---|
| Python | Mengatur alur program, validasi, dan output |
| Lark | Membuat lexer/parser berdasarkan grammar |
| `grammar.lark` | Menyimpan aturan sintaks subset SQL |
| Lexer | Mengenali token dari input |
| Parser | Menyusun token berdasarkan grammar |
| Syntax Analysis | Memastikan struktur query sesuai grammar |
| Semantic Analysis | Memeriksa konsistensi referensi dalam query |
| Rules Validation | Memeriksa kebijakan berdasarkan ID rules |
| Error Handling | Mengubah kegagalan pemeriksaan menjadi pesan yang jelas |
| Output | Menampilkan status dan detail hasil pemeriksaan |

### 11.1 Alur proses

1. Pengguna memasukkan satu query.
2. Program melakukan pemeriksaan input dasar dan memastikan statement termasuk jenis yang didukung.
3. Lark membaca query berdasarkan `grammar.lark`.
4. Jika parsing gagal, program menampilkan syntax error.
5. Jika parsing berhasil, program memperoleh struktur hasil parsing.
6. Semantic Analysis memeriksa konsistensi referensi tabel sesuai kemampuan versi awal.
7. Rules Validation memeriksa aturan yang belum ditangani grammar, seperti SEL02.
8. Program mengumpulkan hasil pemeriksaan.
9. Program menampilkan `VALID` jika seluruh pemeriksaan berhasil, atau `INVALID` jika ditemukan pelanggaran.

### 11.2 Diagram alur

```text
Input SQL Query
       |
       v
Pemeriksaan statement yang didukung
       |
       v
Lexer dan Parser (Lark)
       |
       +---- Parsing gagal
       |          |
       |          v
       |      Syntax Error
       |
       v
Parse Tree
       |
       v
Semantic Analysis
       |
       v
Rules Validation
       |
       +---- Ada pelanggaran
       |          |
       |          v
       |      INVALID + pesan error
       |
       v
VALID
```

Diagram ini merupakan alur konseptual. Dalam implementasi, program dapat mengumpulkan lebih dari satu pesan error jika struktur dan kondisi pemeriksaannya memungkinkan.

## 12. Rancangan Struktur Implementasi Python

Struktur minimal proyek mengikuti panduan pengumpulan:

```text
sql-query-validation-dsl/
│
├── README.md
├── grammar.lark
├── main.py
│
├── test_cases/
│   └── test_cases.md
│
└── docs/
    └── rancangan-dsl.md
```

Pembagian tanggung jawab file:

- `README.md`: deskripsi, tujuan, anggota, fitur, referensi, dan petunjuk menjalankan program.
- `grammar.lark`: grammar subset SQL yang didukung.
- `main.py`: memuat grammar, menerima input, menjalankan parsing, semantic analysis, rules validation, error handling, dan output.
- `test_cases/test_cases.md`: daftar skenario pengujian serta hasil yang diharapkan dan aktual.
- `docs/rancangan-dsl.md`: dokumentasi rancangan, acuan, ruang lingkup, grammar, rules, dan alur implementasi.

### 12.1 Rancangan fungsi Python

Nama fungsi berikut merupakan usulan struktur kode dan dapat disesuaikan saat implementasi.

| Fungsi | Tanggung jawab |
|---|---|
| `load_parser()` | Membaca grammar dan membuat parser Lark |
| `parse_query(query)` | Melakukan parsing input SQL |
| `check_statement(query)` | Memeriksa jenis statement yang didukung |
| `semantic_analysis(tree)` | Memeriksa konsistensi referensi pada parse tree |
| `validate_rules(query, tree)` | Menjalankan rules validation |
| `format_errors(errors)` | Menyusun pesan kesalahan |
| `main()` | Mengatur alur program dan menampilkan hasil |

Pemeriksaan statement terlarang tidak boleh hanya dilakukan dengan mencari substring mentah. Contohnya, teks `'DROP TABLE'` di dalam literal string pada query SELECT tidak boleh keliru dianggap sebagai statement DROP. Pemeriksaan harus memperhatikan token atau struktur statement.

## 13. Rancangan Error Handling dan Output

Program perlu membedakan jenis kesalahan agar pengguna memahami penyebab query ditolak.

| Jenis kesalahan | Contoh penyebab | Contoh pesan |
|---|---|---|
| Syntax error | Susunan query tidak sesuai grammar | `Syntax Error: Struktur query tidak sesuai grammar.` |
| Rules validation error | Query melanggar SEL02 | `SEL02: SELECT * tidak diperbolehkan.` |
| Semantic error | Referensi tabel tidak konsisten | `SEM01: Tabel pada kondisi JOIN tidak dikenal dalam query.` |
| Unsupported statement | Input bukan statement SELECT yang didukung | `Statement tidak didukung. Gunakan SELECT.` |

Contoh output yang diharapkan:

```text
=================================
SQL QUERY VALIDATION DSL
=================================

Query:
SELECT * FROM mahasiswa;

Result: INVALID

Validation Errors:
[SEL02] SELECT * tidak diperbolehkan.
        Tuliskan kolom secara eksplisit.
```

Contoh query yang lolos:

```text
=================================
SQL QUERY VALIDATION DSL
=================================

Query:
SELECT nama FROM mahasiswa;

Result: VALID

All supported checks passed.
```

## 14. Rancangan Test Cases

Test case digunakan untuk memastikan setiap aturan bekerja sesuai hasil yang diharapkan.

- **Positive test:** query yang seharusnya diterima.
- **Negative test:** query yang seharusnya ditolak.

Tabel berikut adalah skenario awal. Kolom hasil aktual dan status diisi setelah program benar-benar dijalankan.

| ID Test | Rules terkait | Skenario/input | Hasil yang diharapkan |
|---|---|---|---|
| TC01 | SEL01, SEL03 | `SELECT nama FROM mahasiswa;` | Valid |
| TC02 | SEL01 | `DELETE FROM mahasiswa;` | Invalid — statement tidak didukung |
| TC03 | SEL02 | `SELECT * FROM mahasiswa;` | Invalid — SEL02 |
| TC04 | SEL03 | `SELECT nama;` | Invalid — FROM wajib |
| TC05 | SEL04 | `SELECT nama, nim FROM mahasiswa;` | Valid |
| TC06 | SEL04 | `SELECT nama, nim, FROM mahasiswa;` | Invalid — trailing comma |
| TC07 | WHR01 | `SELECT nama FROM mahasiswa WHERE umur > 18;` | Valid |
| TC08 | WHR01 | `SELECT nama FROM mahasiswa WHERE;` | Invalid — WHERE kosong |
| TC09 | WHR02 | `SELECT nama FROM mahasiswa WHERE umur >;` | Invalid — kondisi tidak lengkap |
| TC10 | WHR03 | `SELECT nama FROM mahasiswa WHERE umur > 18 AND status = 'Aktif';` | Valid |
| TC11 | WHR03 | `SELECT nama FROM mahasiswa WHERE umur > 18 AND;` | Invalid — kondisi setelah AND tidak ada |
| TC12 | JOIN01 | `SELECT mahasiswa.nama FROM mahasiswa JOIN jurusan ON mahasiswa.id_jurusan = jurusan.id_jurusan;` | Valid |
| TC13 | JOIN01 | `SELECT mahasiswa.nama FROM mahasiswa JOIN jurusan;` | Invalid — ON tidak ada |
| TC14 | JOIN02 | `SELECT mahasiswa.nama FROM mahasiswa JOIN jurusan ON mahasiswa.id_jurusan =;` | Invalid — kondisi ON tidak lengkap |
| TC15 | REST01 | `DELETE FROM mahasiswa;` | Invalid — REST01 |
| TC16 | REST02 | `DROP TABLE mahasiswa;` | Invalid — REST02 |
| TC17 | REST03 | `TRUNCATE TABLE mahasiswa;` | Invalid — REST03 |
| TC18 | SEM01 | JOIN dengan referensi tabel yang tidak diperkenalkan | Invalid — semantic error, jika SEM01 sudah diimplementasikan |

**Catatan pengujian:** beberapa input tidak valid dapat ditolak oleh parser sebelum rules validation dijalankan. Karena itu, hasil aktual harus mencatat tahap yang benar-benar menolak input, bukan hanya status INVALID.

### 14.1 Pencatatan hasil pengujian

Setelah program dijalankan, tambahkan kolom berikut:

| ID Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| TC01 | Valid | Diisi setelah pengujian | PASS/FAIL |
| TC02 | Invalid | Diisi setelah pengujian | PASS/FAIL |
| TC03 | Invalid — SEL02 | Diisi setelah pengujian | PASS/FAIL |

Status PASS diberikan jika hasil aktual sesuai hasil yang diharapkan. Jika berbeda, statusnya FAIL dan program perlu diperiksa kembali.

## 15. Rencana Tahapan Pengembangan

| Tahap | Pekerjaan | Hasil yang diharapkan |
|---|---|---|
| 1. Perancangan dasar | Menetapkan acuan, ruang lingkup, dan rules | Dokumen rancangan |
| 2. Perancangan grammar | Menyusun dan menguji grammar Lark | `grammar.lark` |
| 3. Implementasi parser | Menghubungkan Python dengan Lark | Parser dapat membaca subset SQL |
| 4. Semantic Analysis | Memeriksa konsistensi referensi query | Pemeriksaan semantic awal |
| 5. Rules Validation | Mengimplementasikan ID rules | Validator dapat menolak pelanggaran |
| 6. Pengujian | Menjalankan positive dan negative test | Hasil pengujian |
| 7. Dokumentasi | Melengkapi README dan dokumen proyek | Dokumentasi proyek lengkap |

## 16. Hal yang Masih Perlu Diputuskan Kelompok

Beberapa keputusan berikut perlu disepakati sebelum implementasi final:

1. Versi PostgreSQL yang akan dijadikan acuan dokumentasi.
2. Apakah aturan kapitalisasi keyword hanya menjadi rekomendasi style atau benar-benar divalidasi.
3. Jenis JOIN yang didukung pada versi pertama.
4. Apakah alias tabel didukung.
5. Apakah kondisi WHERE mendukung tanda kurung dan kombinasi AND/OR yang kompleks.
6. Apakah `INSERT` dan `UPDATE` akan mempunyai ID rules khusus atau cukup ditolak sebagai statement yang tidak didukung.
7. Apakah semantic analysis hanya memeriksa referensi tabel dalam query atau juga akan membaca metadata database.
8. Apakah validator menerima satu query saja atau juga menangani komentar dan beberapa statement.

Keputusan yang belum disepakati tidak boleh ditulis seolah-olah sudah menjadi fitur yang selesai.

## 17. Kesimpulan

SQL Query Validation DSL dirancang sebagai bahasa khusus dengan ruang lingkup terbatas untuk memeriksa struktur dan kebijakan penulisan query SQL. PostgreSQL Documentation digunakan sebagai acuan sintaks, SQL Style Guide sebagai referensi praktik penulisan, dan SQLFluff sebagai referensi contoh aturan pemeriksaan.

Grammar digunakan untuk mendefinisikan struktur subset SQL yang didukung, sedangkan rules validation digunakan untuk memeriksa kebijakan kelompok. Semantic Analysis direncanakan untuk memeriksa konsistensi referensi tabel dan bagian query setelah parsing berhasil.

Implementasi akan menggunakan Python dan Lark, disertai test case valid dan tidak valid. Pengembangan dilakukan bertahap agar setiap keputusan desain dapat dijelaskan, diterapkan, dan diuji.

---

**Status:** Dokumen ini merupakan rancangan proyek. Fitur, grammar, dan hasil pengujian baru boleh dinyatakan selesai setelah benar-benar diimplementasikan dan diuji.
