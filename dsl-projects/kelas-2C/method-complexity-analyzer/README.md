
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
- Nama standar/praktik:
- Sumber referensi:
- Ketentuan yang digunakan:
- Alasan pemilihan acuan:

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

5.3 Contoh Sintaks DSL

Berikut contoh deklarasi method menggunakan struktur method, parameter, dan statement dasar:

method hitungTotal(harga, qty) {
    var total = harga * qty;
    simpan(total);
    return total;
}

Contoh tersebut menunjukkan deklarasi method hitungTotal dengan dua parameter, deklarasi variabel total, pemanggilan fungsi simpan, dan statement return. 

## 6. Rules dan Semantic Analysis
Jelaskan aturan validasi dan proses semantic analysis yang diterapkan.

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

Berdasarkan hasil pengujian, seluruh test case TC-01 sampai TC-06 menghasilkan keluaran sesuai dengan yang diharapkan.

**8.1 Ringkasan Hasil Pengujian**

Berdasarkan enam pengujian yang telah dilakukan, diperoleh hasil sebagai berikut:

1. TC-01 dan TC-02: Program berhasil memvalidasi method yang memenuhi batas parameter dan statement.
2. TC-03: Program berhasil mendeteksi jumlah parameter yang melebihi batas maksimal.
3. TC-04: Program berhasil mendeteksi adanya nama parameter yang duplikat.
4. TC-05: Program berhasil mendeteksi jumlah statement yang melebihi batas maksimal.
5. TC-06: Parser berhasil mendeteksi kesalahan sintaks dan menampilkan informasi lokasi kesalahan.

Seluruh test case menghasilkan keluaran sesuai dengan hasil yang diharapkan. Dengan demikian, pengujian menunjukkan bahwa fitur parsing dan validasi parameter serta statement telah berjalan sesuai dengan rancangan.

## 9. Kesimpulan
Jelaskan hasil dan keterbatasan DSL yang dikembangkan.

## 10. Referensi
Cantumkan seluruh sumber yang digunakan.


## Panduan Proyek DSL

1. [Buka Template Proyek DSL](templates/README.md)
2. [Buka Dokumentasi Perkuliahan](docs/README.md)
3. [Buka Folder Pengumpulan Proyek](dsl-projects/)

