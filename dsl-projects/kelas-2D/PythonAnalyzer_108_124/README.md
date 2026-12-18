
# TEMPLATE PROYEK DOMAIN-SPECIFIC LANGUAGE (DSL)

## 1. Identitas Proyek
- Nama DSL: PyDepSpec (Python Dependency Specification Language)
- Nama Kelompok: 11
- Anggota Kelompok: Kayla Mutiara Budiman, Zahra Azkiya Rahmani
- Kelas: 2D
- Topik DSL: Bahasa khusus untuk mengatur konfigurasi analisis dependensi antarfile dalam repository Python.

## 2. Latar Belakang dan Tujuan
Jelaskan permasalahan yang ingin diselesaikan dan tujuan pengembangan DSL.
Dalam pengembangan perangkat lunak menggunakan Python, sebuah proyek dapat terdiri dari banyak file dan modul yang saling terhubung melalui pernyataan import dan from ... import .... Kondisi ini dapat ditemukan pada berbagai jenis proyek Python, mulai dari aplikasi sederhana, aplikasi web, library, hingga proyek data science dan machine learning.

Seiring bertambahnya ukuran proyek, developer dapat mengalami kesulitan dalam mengetahui hubungan dependensi antarfile, memahami struktur modul, serta memperkirakan dampak perubahan terhadap file lainnya. Pemeriksaan hubungan dependensi secara manual juga membutuhkan waktu, terutama pada repository dengan struktur direktori yang kompleks.

Untuk mengatasi permasalahan tersebut, dikembangkan Python Dependency Analyzer, yaitu tool yang digunakan untuk mendeteksi dan memvisualisasikan hubungan dependensi antarfile Python menggunakan Tree-sitter.

Dalam pengoperasiannya, tool membutuhkan pengaturan mengenai direktori proyek yang dianalisis, pola file yang disertakan, file yang dikecualikan, serta lokasi penyimpanan hasil analisis. Pengaturan tersebut dapat menjadi kurang praktis apabila harus dilakukan secara langsung melalui kode program atau argumen CLI.

Oleh karena itu, dikembangkan PyDepSpec (Python Dependency Specification Language) sebagai Domain-Specific Language (DSL) yang digunakan untuk mendefinisikan konfigurasi analisis dependensi Python melalui sintaks yang lebih sederhana dan terstruktur.

Tujuan pengembangan PyDepSpec adalah:
1. Menyediakan bahasa khusus untuk mengatur proses analisis dependensi antarfile Python.
2. Mempermudah pengguna dalam menentukan direktori proyek dan pola file yang akan dianalisis.
3. Memungkinkan pengguna mengecualikan direktori atau file tertentu dari proses analisis.
4. Mengatur lokasi dan format keluaran hasil analisis.
5. Menerapkan parsing dan semantic analysis menggunakan Python dan Lark.
6. Mengintegrasikan konfigurasi DSL dengan Python Dependency Analyzer yang menggunakan Tree-sitter dan Graphviz.

## 3. Praktik atau Standar Acuan
- Nama standar/praktik: Python Import System.
- Sumber referensi: https://docs.python.org/3/reference/import.html
- Ketentuan yang digunakan:
    1) Python menggunakan pernyataan import untuk mengakses modul lain.
    2) Modul dapat diorganisasikan ke dalam package dan subpackage.
    3) Import dapat menggunakan nama modul absolut maupun relative import.
    4) Resolusi modul perlu mempertimbangkan struktur package dan lokasi file.
- Alasan pemilihan acuan:
    Python Import System dipilih karena PyDepSpec digunakan untuk mengatur analisis dependensi pada berbagai jenis repository Python. Dokumentasi tersebut menjadi acuan dalam memahami struktur modul, package, serta mekanisme import yang perlu didukung oleh Python Dependency Analyzer.

## 4. Rancangan DSL

## 4. Pengantar

Proyek ini mengembangkan **Python Dependency Analyzer** dengan bahasa konfigurasi khusus bernama **PyDepSpec (Python Dependency Specification Language)**. PyDepSpec dirancang untuk membantu pengguna menentukan konfigurasi analisis dependensi antarfile Python tanpa harus mengubah kode program analyzer secara langsung.

Secara umum, pengguna terlebih dahulu menuliskan konfigurasi proyek dalam file PyDepSpec. Konfigurasi tersebut kemudian diproses oleh program untuk menentukan direktori yang akan dianalisis, pola file yang disertakan atau dikecualikan, serta lokasi penyimpanan hasil analisis.

Setelah konfigurasi dinyatakan valid, Python Dependency Analyzer akan membaca source code Python, mendeteksi pernyataan import, dan mengidentifikasi hubungan dependensi antarfile. Hasil analisis selanjutnya direncanakan dapat disimpan dalam format JSON dan ditampilkan melalui visualisasi graf.

Untuk mendukung proses tersebut, proyek ini memanfaatkan beberapa teknologi, yaitu Python, Lark, Tree-sitter, Graphviz, dan JSON. Setiap teknologi memiliki peran yang berbeda dan saling terhubung dalam proses analisis dependensi.

### 4.1 Karakteristik DSL

PyDepSpec memiliki karakteristik sebagai berikut:

1. **Deklaratif:** Pengguna menyatakan konfigurasi yang dibutuhkan, bukan langkah-langkah algoritma analisis.
2. **Berbasis teks:** Konfigurasi ditulis dalam file dengan sintaks yang mudah dibaca.
3. **Terstruktur:** Konfigurasi memiliki blok `project` dan `output`, serta atribut untuk mengatur direktori dan pola file.
4. **Memiliki aturan validasi:** Konfigurasi diperiksa melalui parsing dan semantic analysis sebelum digunakan oleh analyzer.
5. **Berorientasi pada repository Python:** Pengaturan DSL difokuskan pada kebutuhan analisis dependensi antarfile Python.

### 4.2 Pengguna DSL

PyDepSpec ditujukan untuk developer, mahasiswa, atau pengguna yang ingin menganalisis hubungan dependensi antarfile dalam repository Python. Pengguna cukup membuat file konfigurasi sesuai grammar PyDepSpec untuk menentukan cakupan analisis dan lokasi hasil keluaran.

### 4.3 Ruang Lingkup DSL

Pada versi awal, PyDepSpec mendukung konfigurasi berikut:

| Elemen | Fungsi | Ketentuan |
|---|---|---|
| `project` | Menentukan nama proyek yang dianalisis. | Wajib |
| `root` | Menentukan direktori utama repository Python. | Wajib |
| `include` | Menentukan pola file yang akan dianalisis. | Wajib |
| `exclude` | Menentukan pola file atau direktori yang tidak dianalisis. | Opsional |
| `output.json` | Menentukan lokasi penyimpanan hasil analisis JSON. | Wajib |
| `output.graph` | Menentukan lokasi penyimpanan visualisasi graf HTML. | Wajib |

PyDepSpec ditujukan untuk repository Python secara umum, bukan hanya framework tertentu. Repository Django, Flask, library Python, maupun proyek data science dapat digunakan sebagai contoh penerapan selama memiliki source code Python.

### 4.4 Contoh Sintaks PyDepSpec

```text
project "my_python_app" {
    root = "./my_python_app"

    include = [
        "**/*.py"
    ]

    exclude = [
        "**/__pycache__/**",
        "**/venv/**",
        "**/.venv/**",
        "**/build/**"
    ]

    output {
        json = "./reports/dependencies.json"
        graph = "./reports/dependencies.html"
    }
}
```

Keterangan:
- `project` digunakan untuk memberikan nama proyek.
- `root` menentukan direktori repository yang dianalisis.
- `include` menentukan pola file Python yang disertakan.
- `exclude` menentukan pola file atau direktori yang dilewati.
- `output` menentukan lokasi file hasil analisis.
- `json` digunakan untuk menyimpan data dependensi.
- `graph` digunakan untuk menyimpan visualisasi graf dependensi.

### 4.5 Alur Kerja DSL

1. Pengguna membuat file konfigurasi PyDepSpec.
2. Lark melakukan parsing berdasarkan grammar yang telah didefinisikan.
3. Hasil parsing diubah menjadi struktur data konfigurasi.
4. Semantic analysis memeriksa kelengkapan dan validitas nilai konfigurasi.
5. Jika konfigurasi valid, data diteruskan ke Python Dependency Analyzer.
6. Tree-sitter digunakan untuk membaca struktur sintaksis source code Python dan mendeteksi pernyataan import.
7. Analyzer membangun hubungan dependensi antarfile.
8. Hasil analisis disimpan dalam format JSON dan visualisasi HTML.

Dalam proyek ini, Lark digunakan khusus untuk mem-parsing bahasa konfigurasi PyDepSpec, sedangkan Tree-sitter digunakan untuk mem-parsing source code Python yang dianalisis.

## 5. Grammar DSL

Grammar PyDepSpec didefinisikan menggunakan Lark dengan pendekatan Context-Free Grammar (CFG). Grammar ini menentukan struktur sintaksis yang harus diikuti oleh pengguna ketika menulis konfigurasi PyDepSpec.

Grammar awal dirancang agar konfigurasi memiliki satu deklarasi proyek, direktori root, daftar pola include, daftar pola exclude opsional, dan blok output.

### 5.1 Struktur Grammar

```lark
start: project_decl

project_decl: "project" STRING "{" root_decl include_decl exclude_decl? output_decl "}"

root_decl: "root" "=" STRING
include_decl: "include" "=" string_list
exclude_decl: "exclude" "=" string_list

output_decl: "output" "{" json_decl graph_decl "}"
json_decl: "json" "=" STRING
graph_decl: "graph" "=" STRING

string_list: "[" [STRING ("," STRING)* [","]] "]"

STRING: ESCAPED_STRING

%import common.ESCAPED_STRING
%import common.WS
%ignore WS
%ignore /#[^\n]*/
```

### 5.2 Penjelasan Grammar

1. `start` merupakan aturan awal parsing yang memanggil deklarasi proyek.
2. `project_decl` mendefinisikan struktur utama proyek, termasuk nama proyek dan atribut konfigurasi.
3. `root_decl` menentukan direktori utama repository.
4. `include_decl` menentukan daftar pola file yang akan dianalisis.
5. `exclude_decl` menentukan daftar pola file atau direktori yang dikecualikan dan bersifat opsional.
6. `output_decl` mendefinisikan blok lokasi keluaran.
7. `json_decl` menentukan lokasi penyimpanan hasil analisis JSON.
8. `graph_decl` menentukan lokasi penyimpanan visualisasi graf HTML.
9. `string_list` digunakan untuk menampung daftar nilai string.
10. `STRING` menggunakan terminal `ESCAPED_STRING` dari Lark untuk membaca teks yang diapit tanda petik ganda.

Grammar ini juga mengabaikan whitespace dan komentar satu baris yang diawali dengan tanda `#`.

### 5.3 Batasan Grammar Awal

Pada rancangan awal, urutan deklarasi dalam blok `project` bersifat tetap, yaitu `root`, `include`, `exclude` opsional, kemudian `output`. Grammar memeriksa struktur sintaksis, sedangkan pemeriksaan seperti direktori yang benar-benar tersedia, ekstensi file keluaran, dan duplikasi pola dilakukan melalui semantic analysis.

## 6. Rules dan Semantic Analysis

Semantic analysis merupakan tahap pemeriksaan konfigurasi setelah proses parsing berhasil dilakukan. Tahap ini bertujuan memastikan bahwa konfigurasi PyDepSpec tidak hanya benar secara sintaksis, tetapi juga memenuhi aturan dan ketentuan yang telah ditentukan.

### 6.1 Rules atau Aturan Validasi

| Kode | Aturan | Keterangan |
|---|---|---|
| S01 | Nama proyek tidak boleh kosong. | Nama proyek harus memiliki nilai. |
| S02 | Atribut `root` wajib tersedia. | Konfigurasi harus menentukan direktori utama. |
| S03 | Direktori `root` harus tersedia. | Path harus menunjuk direktori yang ada ketika konfigurasi dijalankan. |
| S04 | Atribut `include` wajib tersedia. | Pengguna harus menentukan pola file yang dianalisis. |
| S05 | Daftar `include` tidak boleh kosong. | Minimal terdapat satu pola file. |
| S06 | Setiap pola include tidak boleh kosong. | Nilai pola harus berupa string yang memiliki isi. |
| S07 | Pola exclude tidak boleh kosong. | Berlaku jika atribut `exclude` ditulis. |
| S08 | Pola yang sama tidak boleh didaftarkan berulang dalam daftar yang sama. | Mencegah duplikasi pola. |
| S09 | File keluaran JSON harus menggunakan ekstensi `.json`. | Menjaga kesesuaian format keluaran. |
| S10 | File visualisasi harus menggunakan ekstensi `.html`. | Menjaga kesesuaian format keluaran graf. |
| S11 | Path keluaran JSON dan HTML tidak boleh sama. | Mencegah konflik file keluaran. |
| S12 | Atribut konfigurasi tidak boleh dideklarasikan berulang. | Setiap atribut hanya boleh memiliki satu deklarasi. |

### 6.2 Proses Semantic Analysis

Proses semantic analysis dilakukan melalui beberapa tahap:

1. **Pengambilan hasil parsing:** Mengambil nama proyek dan nilai atribut dari parse tree yang dihasilkan Lark.
2. **Pemeriksaan kelengkapan:** Memastikan seluruh atribut wajib telah dideklarasikan.
3. **Pemeriksaan nilai:** Memastikan nama proyek, direktori, dan pola file tidak kosong.
4. **Pemeriksaan duplikasi:** Memeriksa apakah terdapat pola atau deklarasi atribut yang sama secara berulang.
5. **Pemeriksaan ekstensi:** Memastikan file keluaran JSON memiliki ekstensi `.json` dan file visualisasi memiliki ekstensi `.html`.
6. **Pemeriksaan konsistensi path:** Memastikan lokasi keluaran JSON dan HTML tidak sama.
7. **Pemeriksaan direktori:** Memastikan direktori root tersedia ketika program dijalankan.

Jika ditemukan kesalahan, program akan menampilkan pesan kesalahan yang menjelaskan bagian konfigurasi yang tidak memenuhi aturan. Jika seluruh pemeriksaan berhasil, konfigurasi dapat diteruskan ke Python Dependency Analyzer.

Pemeriksaan semantic yang melibatkan sistem berkas dilakukan pada saat program dijalankan karena kondisi direktori dapat berubah.

## 7. Implementasi

PyDepSpec dan Python Dependency Analyzer diimplementasikan menggunakan bahasa pemrograman Python dengan memanfaatkan beberapa teknologi pendukung. Teknologi tersebut digunakan untuk memproses konfigurasi DSL, membaca source code Python, menganalisis hubungan dependensi, serta menghasilkan keluaran analisis.

Implementasi dibagi menjadi beberapa komponen:

1. **Grammar Definition:** File `grammar.lark` berisi aturan sintaksis bahasa PyDepSpec.
2. **Lexical dan Syntax Parsing:** Lark membaca file konfigurasi dan memeriksa apakah struktur konfigurasi sesuai dengan grammar.
3. **Parse Tree Processing:** Hasil parsing diproses menjadi struktur data Python agar nilai konfigurasi dapat digunakan oleh program.
4. **Semantic Analysis:** Program memeriksa aturan validasi, seperti kelengkapan atribut, nilai kosong, duplikasi, ekstensi file, dan konsistensi path.
5. **Analyzer Integration:** Konfigurasi yang valid diteruskan ke Python Dependency Analyzer.

Python Dependency Analyzer menggunakan Tree-sitter dengan grammar Python untuk membaca source code dan menemukan pernyataan `import` serta `from ... import ...`. Hasil deteksi tersebut digunakan untuk membangun hubungan dependensi antarfile.

Selanjutnya, data dependensi dapat disimpan dalam format JSON dan divisualisasikan sebagai graf menggunakan Graphviz.

### Pembagian Peran Teknologi

| Teknologi | Peran |
|---|---|
| Python | Implementasi keseluruhan program |
| Lark | Parsing konfigurasi PyDepSpec |
| Tree-sitter | Parsing source code Python |
| Graphviz | Visualisasi hubungan dependensi |
| JSON | Penyimpanan hasil analisis |

1. Python

    Python merupakan bahasa pemrograman utama yang digunakan untuk membangun keseluruhan sistem. Python digunakan untuk menghubungkan setiap komponen, mulai dari membaca file konfigurasi, menjalankan parsing dan semantic analysis, memindai file Python, melakukan resolusi modul, hingga menghasilkan keluaran analisis.

2. Lark

    Lark merupakan library Python yang digunakan untuk membuat parser berdasarkan aturan grammar. Dalam proyek ini, Lark berfungsi membaca file konfigurasi PyDepSpec dan memeriksa apakah susunan sintaksnya sesuai dengan aturan yang telah ditentukan.

    Mekanismenya dimulai dengan membaca aturan pada file grammar.lark. Selanjutnya, Lark memproses konfigurasi PyDepSpec berdasarkan aturan tersebut dan menghasilkan parse tree. Parse tree kemudian diolah menjadi struktur data Python agar nilai konfigurasi dapat digunakan oleh komponen berikutnya.

3. Tree-sitter

    Tree-sitter merupakan parser yang digunakan untuk membaca struktur sintaksis source code Python. Teknologi ini digunakan untuk menemukan pernyataan import dan from ... import ... pada setiap file Python yang dianalisis.

    Mekanismenya adalah setiap source code Python diproses menggunakan parser Tree-sitter dengan grammar Python. Hasil parsing berupa syntax tree yang kemudian diperiksa untuk menemukan node import. Informasi import tersebut digunakan sebagai dasar untuk mengidentifikasi hubungan dependensi antarfile.

4. Graphviz

    Graphviz merupakan teknologi yang digunakan untuk memvisualisasikan hubungan antarfile dalam bentuk graf. Dalam proyek ini, Graphviz direncanakan digunakan untuk menggambarkan file sebagai node dan hubungan dependensi sebagai edge.

    Data hubungan dependensi yang telah dibangun oleh analyzer akan diterjemahkan menjadi representasi graf. Representasi tersebut kemudian diproses oleh Graphviz untuk menghasilkan visualisasi yang mempermudah pengguna memahami hubungan antarfile dalam proyek Python.

5. JSON (JavaScript Object Notation)

    JSON merupakan format pertukaran data berbasis teks yang digunakan sebagai salah satu format keluaran analisis. Dalam proyek ini, JSON direncanakan digunakan untuk menyimpan informasi dependency graph secara terstruktur.

    Data hasil analisis akan disusun dalam bentuk pasangan key dan value, dengan nama file sebagai key dan daftar file yang menjadi dependensinya sebagai value. Format ini memungkinkan hasil analisis dibaca kembali atau digunakan oleh aplikasi lain.

Implementasi akan dikembangkan secara bertahap, dimulai dari parser dan semantic analysis sebelum diintegrasikan dengan analyzer.

## 8. Pengujian

Pengujian dilakukan untuk memastikan bahwa grammar dan aturan semantic analysis PyDepSpec dapat mengenali konfigurasi yang benar serta menolak konfigurasi yang tidak memenuhi ketentuan.

### 8.1 Pengujian Sintaks Valid

| Kode | Skenario | Hasil yang Diharapkan |
|---|---|---|
| V01 | Konfigurasi lengkap dengan seluruh atribut. | Parsing berhasil. |
| V02 | Konfigurasi tanpa atribut `exclude`. | Parsing berhasil. |
| V03 | Daftar include memiliki lebih dari satu pola. | Parsing berhasil. |
| V04 | Daftar memiliki trailing comma. | Parsing berhasil. |
| V05 | Konfigurasi memiliki komentar. | Parsing berhasil. |

### 8.2 Pengujian Sintaks Tidak Valid

| Kode | Skenario | Hasil yang Diharapkan |
|---|---|---|
| I01 | Nama proyek tidak menggunakan tanda petik. | Parsing gagal. |
| I02 | Tidak terdapat blok `output`. | Parsing gagal. |
| I03 | Tidak terdapat atribut `root`. | Parsing gagal. |
| I04 | Format daftar include tidak menggunakan tanda kurung siku. | Parsing gagal. |
| I05 | Terdapat tanda petik yang tidak ditutup. | Parsing gagal. |

### 8.3 Pengujian Semantic Analysis

| Kode | Skenario | Hasil yang Diharapkan |
|---|---|---|
| S01 | Nama proyek berupa string kosong. | Ditolak oleh semantic analysis. |
| S02 | Direktori root tidak ditemukan. | Ditolak oleh semantic analysis. |
| S03 | Daftar include kosong. | Ditolak oleh semantic analysis. |
| S04 | Pola include berupa string kosong. | Ditolak oleh semantic analysis. |
| S05 | Ekstensi keluaran JSON bukan `.json`. | Ditolak oleh semantic analysis. |
| S06 | Ekstensi keluaran graph bukan `.html`. | Ditolak oleh semantic analysis. |
| S07 | Path JSON dan HTML sama. | Ditolak oleh semantic analysis. |
| S08 | Pola include terduplikasi. | Ditolak oleh semantic analysis. |

### 8.4 Evaluasi Hasil Pengujian

Setiap test case akan dijalankan menggunakan implementasi Python dan Lark. Hasil pengujian akan dicatat berdasarkan keluaran aktual program, baik berupa parsing berhasil, parsing gagal, maupun kesalahan semantic.

**Catatan:** Tabel di atas merupakan skenario dan hasil yang diharapkan. Status keberhasilan pengujian akan diisi setelah implementasi dijalankan.

## 9. Kesimpulan

PyDepSpec dirancang sebagai Domain-Specific Language deklaratif untuk mengatur konfigurasi analisis dependensi antarfile Python dalam sebuah repository. DSL ini menyediakan sintaks khusus untuk menentukan direktori proyek, pola file yang disertakan dan dikecualikan, serta lokasi penyimpanan hasil analisis.

Penggunaan Lark memungkinkan konfigurasi PyDepSpec diproses berdasarkan grammar yang telah didefinisikan. Selanjutnya, semantic analysis digunakan untuk memastikan konfigurasi memenuhi aturan validasi sebelum diteruskan ke Python Dependency Analyzer.

Python Dependency Analyzer menggunakan Tree-sitter untuk membaca struktur sintaksis source code Python dan mendeteksi hubungan dependensi berdasarkan pernyataan import. Hasil analisis direncanakan dapat disajikan dalam bentuk JSON dan visualisasi graf HTML.

Pada tahap awal, PyDepSpec berfokus pada konfigurasi dasar analisis repository Python. Pengembangan selanjutnya diperlukan untuk menyempurnakan parser, semantic analysis, resolusi modul, visualisasi, dan pengujian pada berbagai struktur repository Python.

## 10. Referensi

1. Python Software Foundation. *The import system*. Python Documentation. https://docs.python.org/3/reference/import.html
2. Lark Parser. *Lark Documentation*. https://lark-parser.readthedocs.io/
3. Tree-sitter. *Tree-sitter Documentation*. https://tree-sitter.github.io/tree-sitter/
4. Graphviz. *Graphviz Documentation*. https://graphviz.org/documentation/


## Panduan Proyek DSL

1. [Buka Template Proyek DSL](templates/README.md)
2. [Buka Dokumentasi Perkuliahan](docs/README.md)
3. [Buka Folder Pengumpulan Proyek](dsl-projects/)

