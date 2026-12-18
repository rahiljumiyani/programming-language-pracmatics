
# TEMPLATE PROYEK DOMAIN-SPECIFIC LANGUAGE (DSL)

## 1. Identitas Proyek
- Nama DSL: Method Complexity Analyzer
- Nama Kelompok: 3
- Anggota Kelompok:
    1. Nurul Salmahat (251524083)
    2. Sahla Fadhilah Rahim (251524085)
- Kelas: 2C
- Topik DSL: Method Complexity Analyzer DSL

## 2. Latar Belakang dan Tujuan
Dalam pengembangan perangkat lunak, method yang memiliki terlalu banyak parameter, statement, atau percabangan dapat menjadi sulit dipahami, diuji, dan dipelihara. Kompleksitas yang berlebihan juga dapat menyulitkan proses pengembangan serta meningkatkan risiko kesalahan dalam program.

Oleh karena itu, dikembangkan Method Complexity Analyzer, yaitu Domain-Specific Language (DSL) yang digunakan untuk menganalisis dan memvalidasi kompleksitas suatu method secara otomatis. DSL ini dirancang agar pengguna dapat menuliskan struktur method menggunakan sintaks sederhana, kemudian sistem memprosesnya untuk menghitung metrik kompleksitas dan memeriksa kesesuaiannya dengan aturan yang telah ditentukan.

Tujuan pengembangan DSL ini adalah:

1. Memeriksa jumlah parameter dan mendeteksi parameter duplikat.
2. Menghitung jumlah statement dalam method.
3. Menganalisis percabangan, cyclomatic complexity, dan kedalaman nesting.
4. Memberikan status validasi serta informasi pelanggaran dan saran perbaikan.

## 3. Praktik atau Standar Acuan
- **Nama standar/praktik:** *Clean Code* (Robert C. Martin, 2008 - Bab 3: *Functions*) serta *McCabe Cyclomatic Complexity* (Thomas J. McCabe, 1976) & *NIST Spesial    Publication 500-235* (Watson & McCabe, 1996).
- **Sumber referensi**:
    - Martin, R. C. (2008). *Clean Code: A Handbook of Agile Software Craftsmanship*. Prentice Hall (Chapter 3: *Functions*).
    - McCabe, T. J. (1976). A Complexity Measure. *IEEE Transactions on Software Engineering*, SE-2(4), 308–320.
    - Watson, A. H., & McCabe, T. J. (1996). *Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric* (NIST Special Publication 500-235). National Institute of Standards and Technology.
- **Ketentuan yang digunakan**:
    - Jumlah parameter maksimal **3** (*monadic*/*dyadic*/*triadic*, menghindari *polyadic* yang menyulitkan keterbacaan dan pengujian).
    - Nama parameter harus unik (tidak duplikat) untuk menghindari ambiguitas *identifier*.
    - Jumlah *executable statement* maksimal **20** per method agar fungsi tetap ringkas dan berfokus pada satu tanggung jawab.
    - *Cyclomatic Complexity* maksimal **10** (setara maksimal **9** titik percabangan) dengan rumus $V(G) = 1 + P$.
    - Kedalaman *nesting* percabangan maksimal **2** level.
- **Alasan pemilihan acuan**: Keduanya merupakan rujukan baku rekayasa perangkat lunak dengan ambang batas kuantitatif yang jelas, mudah dihitung dari struktur **parse tree**, dan relevan untuk menilai keterbacaan, pengujian, serta pemeliharaan method.

## 4. Rancangan DSL
Method Complexity Analyzer merupakan Domain-Specific Language (DSL) yang dikembangkan untuk menganalisis dan memvalidasi kompleksitas suatu method berdasarkan aturan yang telah ditentukan.

**Karakteristik DSL**:
- Menggunakan sintaks deklarasi method untuk mendefinisikan method.
- Mendukung deklarasi parameter dan statement dasar.
- Mendukung struktur percabangan seperti if-else dan switch-case.
- Menghasilkan informasi metrik kompleksitas serta status validasi method.

**Ruang Lingkup Pengembangan**:
Dalam proyek ini, kami mengembangkan DSL dengan ruang lingkup sebagai berikut:
1. Mendefinisikan struktur method beserta parameternya.
2. Memeriksa jumlah dan duplikasi parameter.
3. Menghitung jumlah statement dalam method.
4. Menganalisis struktur percabangan dan cyclomatic complexity.
5. Mengukur kedalaman nesting.
6. Memvalidasi method berdasarkan batas kompleksitas yang telah ditentukan.

## 5. Grammar DSL
Grammar DSL Method Complexity Analyzer dikembangkan menggunakan format Lark untuk mendefinisikan struktur dan aturan penulisan program. Grammar ini digunakan oleh parser untuk memeriksa kesesuaian sintaks input sebelum dilanjutkan ke tahap semantic analysis.

**5.1 Struktur Method**
Setiap program DSL dapat terdiri dari satu atau lebih deklarasi method. Method didefinisikan menggunakan keyword method, diikuti nama method, daftar parameter (opsional), dan blok statement yang diapit tanda kurung kurawal {}.

Bentuk umum deklarasi method:

method nama_method(parameter1, parameter2) {
    // statement
}

Pada grammar, struktur tersebut direpresentasikan melalui aturan:

start: method_decl+

method_decl: "method" NAME "(" param_list? ")" block

param_list: param ("," param)*
param: NAME

block: "{" statement* "}"

Aturan start memungkinkan satu input memiliki lebih dari satu method. Sementara itu, param_list mendukung penulisan satu atau lebih parameter yang dipisahkan dengan tanda koma.

**5.2 Statement Dasar**

Kami mendefinisikan beberapa jenis statement dasar yang dapat digunakan di dalam blok method, yaitu:

1. Deklarasi variabel (var_decl): digunakan untuk membuat variabel, dengan atau tanpa nilai awal.
2. Assignment (assign_stmt): digunakan untuk memberikan atau memperbarui nilai variabel.
3. Return (return_stmt): digunakan untuk mengembalikan nilai dari method, dengan nilai pengembalian yang bersifat opsional.
4. Function call (call_stmt): digunakan untuk memanggil fungsi dengan argumen yang bersifat opsional.

Aturan grammar untuk statement dasar:

?statement: var_decl
          | assign_stmt
          | return_stmt
          | call_stmt

var_decl: "var" NAME ("=" expr)? ";"
assign_stmt: NAME "=" expr ";"
return_stmt: "return" expr? ";"
call_stmt: NAME "(" arg_list? ")" ";"

arg_list: expr ("," expr)*

Setiap statement dasar diakhiri dengan tanda titik koma (;). Ekspresi dapat berupa nilai literal, referensi variabel, pemanggilan fungsi, maupun operasi aritmetika.

**5.3 Contoh Sintaks DSL**

Berikut contoh deklarasi method menggunakan struktur method, parameter, dan statement dasar:

method hitungTotal(harga, qty) {
    var total = harga * qty;
    simpan(total);
    return total;
}

Contoh tersebut menunjukkan deklarasi method hitungTotal dengan dua parameter, deklarasi variabel total, pemanggilan fungsi simpan, dan statement return. 

**5.4 Percabangan dan Ekspresi Kondisi**

Selain statement dasar, grammar DSL mendukung percabangan `if`/`else if`/`else` serta `switch`/`case`/`default`, lengkap dengan ekspresi kondisi logika dan perbandingan:

```lark
?statement: var_decl
          | assign_stmt
          | return_stmt
          | call_stmt
          | if_stmt
          | switch_stmt

if_stmt: "if" "(" condition ")" block else_part?
?else_part: "else" if_stmt -> else_if_branch
          | "else" block   -> else_branch

switch_stmt: "switch" "(" expr ")" "{" case_clause* default_clause? "}"
case_clause: "case" literal ":" statement* break_stmt?
default_clause: "default" ":" statement* break_stmt?
break_stmt: "break" ";"

?condition: or_expr
?or_expr: and_expr (OR_OP and_expr)*
?and_expr: not_expr (AND_OP not_expr)*
?not_expr: "!" not_expr -> not_op
         | comparison
?comparison: expr (COMP_OP expr)?

## 6. Rules dan Semantic Analysis
Tahap *semantic analysis* menelusuri *parse tree* hasil parser Lark untuk mengekstrak metrik kuantitatif tiap method lalu mencocokkannya dengan lima aturan validasi berikut:

| No | Rule | Metrik yang Dianalisis | Batas Valid | Standar Acuan |
|---|---|---|---|---|
| 1 | `MAX_PARAMS` | Jumlah parameter method | $\le 3$ | Clean Code (Martin, 2008 — Bab 3: *Function Arguments*) |
| 2 | `UNIQUE_PARAMS` | Keunikan nama parameter | Tanpa duplikat | Prinsip semantik dasar bahasa pemrograman |
| 3 | `MAX_STATEMENTS` | Jumlah *executable statement* | $\le 20$ | Clean Code (Martin, 2008 — Bab 3: *Small!*) |
| 4 | `MAX_CYCLOMATIC` | *Cyclomatic Complexity* ($V(G) = 1 + P$) | $\le 10$ (maks 9 percabangan) | McCabe (1976) & NIST SP 500-235 (1996) |
| 5 | `MAX_NESTING` | Kedalaman *nesting* percabangan maksimum | $\le 2$ | Clean Code (Martin, 2008 — Bab 3: *Blocks and Indenting*) |

**Rumus Cyclomatic Complexity:**
$$V(G) = 1 + P$$
dengan $P$ adalah jumlah titik percabangan (`if_stmt` termasuk `else if`, serta `case_clause`) di dalam method; cabang `else` dan `default` tidak menambah nilai $P$.

**Logika Perhitungan Kedalaman Nesting:**
Fungsi `compute_max_nesting()` menelusuri *parse tree* secara rekursif:
- Memasuki `if_stmt` atau `switch_stmt` menambah kedalaman sebesar `+1` untuk blok di dalamnya.
- Cabang `else_if_branch` diperlakukan sejajar dengan `if` sebelumnya (tidak menambah kedalaman *nesting*), sedangkan `else_branch` menambah kedalaman `+1` sesuai bloknya.

## 7. Implementasi
Implementasi Method Complexity Analyzer dikembangkan menggunakan bahasa pemrograman Python dengan bantuan library Lark sebagai parser generator. Program terdiri dari file grammar.lark sebagai definisi aturan sintaks DSL dan main.py sebagai program utama untuk melakukan parsing, semantic analysis, serta validasi method.

**7.1 Instalasi**

Sebelum menjalankan program, diperlukan Python 3 dan library Lark. Instalasi library dilakukan melalui terminal menggunakan perintah:

pip install lark

**7.2 Cara Menjalankan Program**

Program dijalankan melalui terminal dengan perintah:

python main.py test_cases/TC-01.dsl

Perintah tersebut digunakan untuk menjalankan analisis terhadap file DSL yang dipilih. Jika program dijalankan tanpa memberikan file input, sistem akan menggunakan contoh method bawaan yang terdapat di dalam main.py.

**7.3 Proses Parsing**

Proses parsing dilakukan melalui fungsi load_parser() yang membaca file grammar.lark, kemudian membentuk parser menggunakan algoritma LALR dari library Lark.

Selanjutnya, fungsi run_validator() menerima kode DSL sebagai input dan memprosesnya menggunakan parser. Jika sintaks sesuai dengan aturan grammar, parser menghasilkan parse tree yang berisi struktur method dan statement. Jika ditemukan kesalahan sintaks, program menampilkan pesan SYNTAX ERROR beserta informasi baris dan kolom terjadinya kesalahan.

**7.4 Analisis Parameter dan Statement**

Setelah proses parsing berhasil, program menjalankan fungsi analyze_params_and_statements() untuk memperoleh informasi setiap method.

Analisis yang dilakukan meliputi:

1. **Jumlah Parameter**: Mengambil seluruh parameter yang dideklarasikan pada method dan menghitung jumlahnya.
2. **Duplikasi Parameter**: Memeriksa nama parameter menggunakan struktur data set untuk mendeteksi nama yang muncul lebih dari satu kali.
3. **Jumlah Statement**: Menghitung node pada parse tree yang termasuk dalam kategori executable statement, seperti deklarasi variabel, assignment, return, pemanggilan fungsi, dan percabangan.

Hasil analisis tersebut kemudian diteruskan ke fungsi validasi untuk menentukan apakah method memenuhi batas aturan yang telah ditetapkan.

**7.5 Validasi dan Output**

Fungsi validate_method() memeriksa hasil analisis berdasarkan batas maksimal parameter, jumlah statement, cyclomatic complexity, dan kedalaman nesting.

Jika tidak ditemukan pelanggaran, program menghasilkan status VALID. Sebaliknya, jika terdapat aturan yang dilanggar, program menghasilkan status INVALID disertai keterangan pelanggaran dan saran perbaikan.

Hasil analisis ditampilkan melalui fungsi print_report() dalam bentuk laporan yang memuat nama method, jumlah parameter, jumlah statement, metrik kompleksitas, status validasi, dan pesan pelanggaran jika ditemukan.

**7.6 Analisis Percabangan, Nesting, dan Mesin Validator**

Selain metrik parameter dan statement, `main.py` menjalankan analisis struktur kontrol dan validasi aturan melalui fungsi berikut:

1. **Analisis Percabangan & Cyclomatic Complexity (`analyze_branches_and_nesting()`)**: Menghitung `if_stmt` dan `case_clause` sebagai jumlah percabangan (`branch_count`), lalu menghitung *Cyclomatic Complexity* menggunakan rumus $1 + \text{branch\_count}$.
2. **Analisis Kedalaman Nesting (`compute_max_nesting()`)**: Menelusuri blok `if_stmt`, `else_if_branch`, `else_branch`, dan `switch_stmt` secara rekursif untuk memperoleh kedalaman *nesting* maksimum.
3. **Mesin Validator & Pelaporan (`validate_method()` dan `print_report()`)**: Membandingkan seluruh metrik terhadap konstanta batas standar (`MAX_PARAMS`, `MAX_STATEMENTS`, `MAX_CYCLOMATIC_COMPLEXITY`, `MAX_NESTING_DEPTH`) serta duplikasi parameter, lalu mencetak status `VALID` atau `INVALID` beserta saran *refactoring* jika ada pelanggaran.

## 8. Pengujian

Pengujian dilakukan menggunakan enam test case untuk memastikan DSL dapat memvalidasi struktur method, parameter, dan statement, serta mendeteksi kesalahan sintaks.

| Test Case | Skenario Pengujian | Hasil yang Diharapkan | Hasil Pengujian |
|---|---|---|---|
| TC-01 | Method sederhana dengan 2 parameter dan 3 statement | VALID | VALID |
| TC-02 | Method dengan 3 parameter dan 20 statement | VALID | VALID |
| TC-03 | Method dengan 5 parameter | INVALID | INVALID |
| TC-04 | Method dengan nama parameter duplikat | INVALID | INVALID |
| TC-05 | Method dengan 21 statement | INVALID | INVALID |
| TC-06 | Method dengan kesalahan sintaks karena tidak memiliki titik koma (`;`) | SYNTAX ERROR | SYNTAX ERROR |
| TC-07 | Method dengan percabangan `if-else if-else` dan `switch-case` yang masih memenuhi batas kompleksitas dan *nesting* | VALID | VALID |
| TC-08 | Method dengan 10 percabangan ($V(G) = 11 > 10$) | INVALID | INVALID |
| TC-09 | Method dengan *nesting* `if` bersarang 3 level ($> 2$) | INVALID | INVALID |
| TC-10 | Method yang melanggar kelima aturan sekaligus (parameter, duplikat, statement, CC, dan *nesting*) | INVALID | INVALID |
| TC-11 | Input berisi dua method sekaligus (1 method VALID dan 1 method INVALID) | VALID & INVALID | VALID & INVALID |

Berdasarkan hasil pengujian, seluruh test case TC-01 sampai TC-11 menghasilkan keluaran sesuai dengan yang diharapkan.

**8.1 Ringkasan Hasil Pengujian**

Berdasarkan enam pengujian yang telah dilakukan, diperoleh hasil sebagai berikut:

1. TC-01 dan TC-02: Program berhasil memvalidasi method yang memenuhi batas parameter dan statement.
2. TC-03: Program berhasil mendeteksi jumlah parameter yang melebihi batas maksimal.
3. TC-04: Program berhasil mendeteksi adanya nama parameter yang duplikat.
4. TC-05: Program berhasil mendeteksi jumlah statement yang melebihi batas maksimal.
5. TC-06: Parser berhasil mendeteksi kesalahan sintaks dan menampilkan informasi lokasi kesalahan.
6. TC-07: Method dengan kombinasi `if-else if-else` dan `switch-case` (`CC = 5`, `nesting = 2`) berhasil divalidasi sebagai `VALID`.
7. TC_08: Method dengan 10 percabangan (`CC = 11`) berhasil terdeteksi melanggar batas *Cyclomatic Complexity* (`INVALID`).
8. TC_09: Method dengan *nesting* 3 level (`max_nesting_depth = 3`) berhasil terdeteksi melanggar batas kedalaman *nesting* (`INVALID`).
10. TC_10: Method dengan pelanggaran kombinasi berhasil memunculkan seluruh pesan pelanggaran dan saran *refactoring* yang relevan.
11. TC_11: Input *multi-method* berhasil diproses satu per satu dengan status `VALID` untuk method pertama dan `INVALID` untuk method kedua.

Seluruh test case menghasilkan keluaran sesuai dengan hasil yang diharapkan. Dengan demikian, pengujian menunjukkan bahwa fitur parsing dan validasi parameter serta statement telah berjalan sesuai dengan rancangan.

## 9. Kesimpulan
Method Complexity Analyzer DSL berhasil dirancang dan diimplementasikan menggunakan Python dan Lark (`LALR`) untuk memeriksa sintaks deklarasi method, menghitung metrik parameter, *statement*, percabangan, *Cyclomatic Complexity*, dan kedalaman *nesting*, serta memvalidasinya terhadap standar *Clean Code* dan *McCabe*/*NIST*. Seluruh 11 *test case* (TC-01 s.d. TC-11) berjalan sesuai rancangan.

**Keterbatasan DSL:**
- Operator logika seperti `&&` dan `||` pada ekspresi kondisi belum dihitung sebagai titik keputusan tambahan pada *Cyclomatic Complexity*.
- Belum mendukung struktur perulangan seperti `for` dan `while` di dalam grammar.
- Belum melakukan pengecekan tipe data statis (seperti tipe angka vs boolean) atau penggunaan variabel yang belum dideklarasikan sebelum dipakai.

## 10. Referensi
1. Martin, R. C. (2008). *Clean Code: A Handbook of Agile Software Craftsmanship*. Prentice Hall.
2. McCabe, T. J. (1976). A Complexity Measure. *IEEE Transactions on Software Engineering*, SE-2(4), 308–320.
3. Watson, A. H., & McCabe, T. J. (1996). *Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric* (NIST Special Publication 500-235). National Institute of Standards and Technology.
4. Lark Parser Documentation. *Lark — A parsing toolkit for Python*. https://lark-parser.readthedocs.io/


## Panduan Proyek DSL

1. [Buka Template Proyek DSL](templates/README.md)
2. [Buka Dokumentasi Perkuliahan](docs/README.md)
3. [Buka Folder Pengumpulan Proyek](dsl-projects/)

