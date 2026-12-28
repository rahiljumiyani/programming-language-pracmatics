# Java Naming Validator

DSL untuk memvalidasi penamaan class, method, variable, dan constant pada kode Java sesuai konvensi penamaan Java.

## 1. Identitas Proyek

- Nama DSL: Java Naming Validator
- Nama Kelompok: 3
- Anggota Kelompok:
  - Muhamad Akmal Rizqillah - NIM 251524113
  - Muhammad Iqbal - NIM 251524114
- Kelas: 2D - D4 Teknik Informatika, Politeknik Negeri Bandung
- Topik DSL: Java Naming Convention DSL - memvalidasi penamaan class, method, variable, dan constant sesuai konvensi Java.

## 2. Latar Belakang dan Tujuan

### Latar belakang

Compiler Java hanya memeriksa apakah sebuah nama adalah identifier yang sah. Nama seperti `class order_manager`, `void Hitung_Total()`, atau `static final int maxsize` tetap lolos kompilasi, padahal ketiganya melanggar konvensi penamaan Java. Pelanggaran semacam ini membuat kode lebih sulit dibaca, karena pembaca tidak bisa lagi menebak jenis sebuah nama dari bentuknya. Contohnya, nama berawalan huruf kapital biasanya dibaca sebagai tipe, dan nama huruf besar semua dibaca sebagai konstanta.

Saat ini pemeriksaan konvensi biasanya dilakukan manual saat code review, atau dengan aturan yang ditulis langsung (hardcoded) di dalam program pemeriksa. Jika aturan berubah, misalnya sebuah tim memakai standar yang sedikit berbeda, kode pemeriksanya harus ikut diubah.

### Tujuan

1. Menyediakan DSL untuk menuliskan aturan penamaan Java secara deklaratif dan mudah dibaca, terpisah dari kode pemeriksa.
2. Menurunkan setiap aturan DSL langsung dari standar acuan yang jelas (lihat bagian 3), sehingga setiap hasil pemeriksaan dapat ditelusuri ke ketentuan sumbernya.
3. Menghasilkan laporan PASS / FAIL untuk setiap nama yang diperiksa, lengkap dengan ID aturan, lokasi baris, dan alasannya.

## 3. Praktik atau Standar Acuan

- Nama standar/praktik:
  1. **Oracle - Code Conventions for the Java Programming Language, bab 9 "Naming Conventions"** (acuan utama)
  2. **Google Java Style Guide, bab 5 "Naming"** (acuan pelengkap)
  3. **The Java Language Specification (JLS) §3.8 dan §8.8** (aturan bahasa yang menjadi batas bawah)
- Sumber referensi:
  1. https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html
  2. https://google.github.io/styleguide/javaguide.html#s5-naming
  3. https://docs.oracle.com/javase/specs/jls/se21/html/index.html
- Ketentuan yang digunakan: konvensi penamaan untuk package, class, interface, enum, method, field, constant, parameter, dan variabel lokal. Daftar lengkap ketentuan dan pemetaannya ke aturan DSL (R01-R15) ada di [docs/rancangan-dsl.md](docs/rancangan-dsl.md).
- Alasan pemilihan acuan:
  - **Oracle Code Conventions** adalah konvensi resmi dari pemilik bahasa Java dan menjadi dasar praktik penamaan Java secara umum. Kelemahannya, dokumen ini sudah diarsipkan (revisi terakhir 1999) dan beberapa ketentuannya kurang rinci.
  - **Google Java Style Guide** masih dipelihara dan lebih presisi. Contohnya, panduan ini mendefinisikan dengan jelas kapan sebuah field dianggap konstanta (`static final` yang isinya tidak dapat diubah), dan mengatur nama parameter, variabel lokal, serta type variable secara terpisah. Karena itu dokumen ini dipakai untuk melengkapi bagian yang tidak dirinci oleh Oracle.
  - **JLS** dipakai untuk ketentuan yang bukan sekadar gaya tetapi aturan bahasa, misalnya nama constructor wajib sama dengan nama class.

## 4. Rancangan DSL

DSL ini bersifat deklaratif: satu blok `rule` mewakili satu aturan R01-R15, dan pola yang dipakai berulang diberi nama lewat `pattern`. Pengguna DSL ini adalah mahasiswa, asisten/dosen praktikum, dan developer Java, dengan ruang lingkup aturan R01-R15 saja; DSL tidak memeriksa format kode, logika program, atau error kompilasi.

```
pattern UpperCamelCase = /^[A-Z][a-zA-Z0-9]*$/

rule R02 for class {
    match UpperCamelCase
    severity error
    message "Class harus UpperCamelCase"
}
```

Penjelasan lengkap sintaks, daftar kondisi yang tersedia (`match`, `forbid`, `min_length`, `allow`, `same_as class`), dan contoh R01-R15 ada di [docs/rancangan-dsl.md](docs/rancangan-dsl.md) bagian 5 serta `contoh.dsl`.

## 5. Grammar DSL

Grammar DSL ditulis dalam format Lark dan disimpan di `grammar.lark`. Seluruh produksinya:

```
start: pattern_def* rule_def+
pattern_def: "pattern" NAME "=" REGEX
rule_def: "rule" RULE_ID "for" targets "{" condition+ severity message "}"
targets: target ("," target)*
!target: "package" | "class" | "interface" | "enum" | "method" | "constant"
       | "enum_constant" | "field" | "parameter" | "local_variable"
       | "type_variable" | "constructor" | "identifier"
condition: "match" pattern      -> match_cond
         | "forbid" pattern     -> forbid_cond
         | "min_length" INT     -> min_length_cond
         | "allow" name_list    -> allow_cond
         | "same_as" "class"    -> same_as_class
?pattern: REGEX | NAME
name_list: STRING ("," STRING)*
severity: "severity" LEVEL
message: "message" STRING
```

Penjelasan tiap produksi:

- `start`: sebuah file DSL terdiri dari nol atau lebih definisi pola (`pattern_def*`) lalu satu atau lebih aturan (`rule_def+`). Penanda `+` membuat file tanpa satu pun rule ditolak, sedangkan `*` pada pattern berarti pola boleh tidak didefinisikan kalau semua kondisi memakai regex langsung.
- `pattern_def`: mendefinisikan pola bernama, contohnya `pattern UpperCamelCase = /^[A-Z][a-zA-Z0-9]*$/`. Nama pola memakai `NAME` dan isinya regex literal. Pola dipakai agar regex yang berulang tidak ditulis ulang di setiap rule.
- `rule_def`: satu aturan penuh, contoh `rule R02 for class { match UpperCamelCase severity error message "..." }`. Setelah kata kunci `rule`, id memakai `RULE_ID` (format R diikuti dua digit, R01-R15), lalu satu atau lebih target, lalu isi blok yang wajib memuat minimal satu `condition+`, satu `severity`, dan satu `message`, dalam urutan itu.
- `targets` dan `target`: target adalah keyword elemen Java yang boleh diperiksa, yaitu package, class, interface, enum, method, constant, enum_constant, field, parameter, local_variable, type_variable, constructor, dan identifier. Beberapa target dipisahkan koma, misalnya `for field, parameter, local_variable` pada R14. Tanda `!` pada produksi `target` menyimpan keyword target yang terpilih ke dalam pohon parse agar bisa dibaca tahap semantic analysis.
- `condition`: ada lima bentuk kondisi. `match` dan `forbid` menerima pola lalu memeriksa apakah nama cocok atau justru tidak boleh cocok dengan pola tersebut. `min_length` diikuti `INT` untuk panjang minimum nama. `allow` diikuti `name_list` untuk mengecualikan nama tertentu. `same_as class` khusus untuk constructor, memeriksa nama constructor sama dengan nama class. Karena `condition+`, satu rule boleh memakai lebih dari satu kondisi, seperti R14 yang memakai `min_length` dan `allow`.
- `?pattern`: kondisi `match` dan `forbid` boleh diisi regex literal langsung atau `NAME` yang menunjuk ke `pattern_def`. Tanda `?` membuat produksi ini tidak membentuk node baru di pohon parse, jadi nilainya langsung terlihat di kondisi.
- `name_list`: daftar string dipisahkan koma untuk kondisi `allow`, contoh `allow "i", "j"`.
- `severity`: kata kunci `severity` diikuti `LEVEL` yang nilainya hanya `error` atau `warning`.
- `message`: kata kunci `message` diikuti `STRING`, yaitu teks dalam tanda kutip ganda.
- Terminal: `RULE_ID` (`/R[0-9]{2}/`), `NAME` (identifier huruf, angka, garis bawah), `REGEX` (regex dalam garis miring yang boleh berisi escape dan tidak boleh memuat newline), `STRING` (tanpa newline), `LEVEL` (`error` atau `warning`), serta `COMMENT` (`#` sampai akhir baris). `INT` diimpor dari `common` untuk `min_length`, sedangkan `WS` dan `COMMENT` diabaikan lewat `%ignore` sehingga spasi dan komentar bebas posisinya.

## 6. Rules dan Semantic Analysis

Daftar aturan R01-R15 dan sumbernya: [docs/rancangan-dsl.md](docs/rancangan-dsl.md).

Semantic analysis berjalan dalam dua tahap, keduanya ada di `semantic.py`.

### 6.1 Pemeriksaan file DSL

Grammar hanya memeriksa bentuk tulisan. Fungsi `periksa_dsl` memeriksa maknanya dan menolak file DSL jika:

1. pattern yang dipakai belum didefinisikan, atau didefinisikan lebih dari sekali;
2. ID rule di luar R01-R15, atau dipakai lebih dari sekali;
3. regex tidak sah, misalnya `/^[A$/`;
4. `same_as class` dipakai untuk target selain constructor;
5. rule hanya berisi `allow`, sehingga tidak ada yang diperiksa.

Semua kesalahan dilaporkan sekaligus beserta nomor barisnya, dan pemeriksaan kode Java tidak dilanjutkan.

### 6.2 Penilaian nama Java

Setiap nama dari kode Java dinilai oleh fungsi `nilai_nama`:

1. Ambil rule yang targetnya sesuai dengan jenis nama. Target `identifier` berlaku untuk semua jenis.
2. Jika nama ada di daftar `allow`, rule itu dilewati.
3. Semua kondisi lain harus terpenuhi. Jika ada satu yang gagal, nama tersebut melanggar rule.

Status akhir sebuah nama adalah `FAIL` jika melanggar rule dengan severity `error`, `WARN` jika hanya melanggar rule `warning`, `PASS` jika tidak ada pelanggaran, dan `SKIP` jika tidak ada rule yang berlaku untuknya.

Jenis nama ditentukan dari posisinya di kode, bukan dari bentuk tulisannya. Contohnya, field dianggap konstanta hanya jika memiliki modifier `static` dan `final`, atau berada di dalam interface (JLS §9.3). Karena itu `final int COUNT` di dalam method tetap dinilai sebagai variabel lokal.

## 7. Implementasi

_(Diisi pada tahap implementasi: Python + Lark.)_

## 8. Pengujian

Test case ada di `test_cases/test_cases.md`. Bagian A berisi uji sintaks grammar, sedangkan bagian B untuk uji semantic penamaan diisi pada tahap implementasi.

Cara menjalankan pengecekan grammar:

```
pip install lark
python cek_grammar.py contoh.dsl
```

Skrip `cek_grammar.py` memuat `grammar.lark` dengan parser LALR lalu mencetak pohon parse dari `contoh.dsl` ke terminal. Kalau input sesuai grammar, pohon parse ditampilkan dan program selesai tanpa error; kalau melanggar grammar, Lark melempar `UnexpectedToken` atau `UnexpectedCharacters` seperti hasil kasus I1-I3 di `test_cases.md`.

## 9. Kesimpulan

_(Diisi di akhir.)_

## 10. Referensi

1. Oracle. *Code Conventions for the Java Programming Language: 9. Naming Conventions*. https://www.oracle.com/java/technologies/javase/codeconventions-namingconventions.html
2. Google. *Google Java Style Guide: 5. Naming*. https://google.github.io/styleguide/javaguide.html#s5-naming
3. Gosling, J., dkk. *The Java Language Specification, Java SE 21 Edition*, §3.8 Identifiers dan §8.8 Constructor Declarations. https://docs.oracle.com/javase/specs/jls/se21/html/index.html
4. Lark - a parsing toolkit for Python. https://github.com/lark-parser/lark
5. Tree-sitter grammar untuk Java. https://github.com/tree-sitter/tree-sitter-java
