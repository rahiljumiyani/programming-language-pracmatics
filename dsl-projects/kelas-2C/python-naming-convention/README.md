
# TEMPLATE PROYEK DOMAIN-SPECIFIC LANGUAGE (DSL)

## 1. Identitas Proyek
- Nama DSL: NAPY CONPY
- Nama Kelompok: Nama Topik
- Anggota Kelompok: Farrel Syauqi A. (251524069), M. Zaky Al Askary (251524079)
- Kelas: 2C
- Topik DSL: Python Naming Convention

## 2. Latar Belakang dan Tujuan

### 2.1 Latar Belakang

Konsistensi penamaan merupakan bagian penting dari keterbacaan kode. Pada bahasa Python, konvensi penamaan dirumuskan dalam PEP 8. Class memakai `CapWords`, function, method, dan variable memakai huruf kecil dengan underscore (`snake_case`), sedangkan constant memakai huruf kapital dengan underscore (`UPPER_SNAKE_CASE`). Pada praktiknya, aturan ini sering dilanggar, terutama pada proyek yang dikerjakan banyak orang atau oleh pemula yang belum terbiasa dengan konvensinya. Pelanggaran tersebut membuat kode sulit dibaca, sulit dirawat, dan tidak seragam antaranggota tim.

Pemeriksaan penamaan secara manual memakan waktu dan rawan terlewat. Di sisi lain, PEP 8 sendiri menyatakan bahwa panduan gaya khusus proyek diutamakan apabila bertentangan dengan PEP 8, dan konsistensi di dalam satu proyek lebih penting daripada konsistensi dengan PEP 8. Artinya, aturan penamaan yang diperiksa dapat berbeda antarproyek, sehingga diperlukan cara yang fleksibel untuk menyatakan dan memeriksa aturan tersebut.

Alat yang sudah ada menangani masalah ini dengan cara berbeda. Pylint menerapkan penamaan PEP 8 secara default dan memungkinkan penyesuaian melalui opsi gaya dan regex untuk tiap jenis nama, sedangkan `pep8-naming` (plugin flake8) memakai kode galat tetap dengan kustomisasi yang terbatas. Pada Pylint, aturan kustom dinyatakan sebagai regular expression yang sulit dibaca dan tidak menjelaskan alasan sebuah nama ditolak.

Domain-Specific Language (DSL) dapat menjawab masalah ini. Dengan DSL, aturan dan entitas yang diperiksa dinyatakan secara eksplisit dalam sintaks yang ringkas dan mudah dibaca, lalu diproses oleh parser dan semantic analyzer untuk memvalidasi penamaan class, method, variable, dan constant, disertai pesan kesalahan yang jelas.

### 2.2 Rumusan Masalah

1. Bagaimana merepresentasikan ketentuan penamaan Python dalam sebuah DSL?
2. Bagaimana memvalidasi penamaan class, method, variable, dan constant berdasarkan ketentuan yang dirujuk dari PEP 8?
3. Bagaimana memberikan pesan kesalahan yang jelas ketika terjadi pelanggaran penamaan?

### 2.3 Tujuan

1. Merancang DSL untuk memvalidasi penamaan class, method, variable, dan constant sesuai konvensi Python.
2. Menyusun grammar DSL menggunakan Lark, beserta rules dan semantic analysis untuk memeriksa kesesuaian nama dengan konvensi.
3. Mengimplementasikan DSL menggunakan Python dan Lark, serta mengujinya dengan test cases valid dan tidak valid.

## 3. Praktik atau Standar Acuan
- **Nama standar/praktik:** PEP 8 – Style Guide for Python Code (bagian *Naming Conventions*)
- **Sumber referensi:** Guido van Rossum, Barry Warsaw, & Alyssa Coghlan, *PEP 8 – Style Guide for Python Code*, https://peps.python.org/pep-0008/#naming-conventions
- **Ketentuan yang digunakan:**
  - **Class:** menggunakan gaya `CapWords` / `PascalCase` (contoh: `UserAccount`).
  - **Method (dan Function):** menggunakan gaya `snake_case`, yaitu huruf kecil yang dipisahkan dengan *underscore* (contoh: `get_balance`).
  - **Variable:** menggunakan gaya `snake_case` (contoh: `total_items`).
  - **Constant:** menggunakan gaya `UPPER_SNAKE_CASE`, yaitu huruf kapital yang dipisahkan dengan *underscore* (contoh: `MAX_RETRY`).
- **Alasan pemilihan acuan:** PEP 8 merupakan panduan gaya resmi yang paling luas digunakan dalam ekosistem Python. Ketentuan penamaannya terdokumentasi dengan jelas untuk setiap jenis entitas kode (`class`, `method`, `variable`, dan `constant`) serta menjadi rujukan utama berbagai linter Python seperti Pylint dan `pep8-naming`, sehingga relevan untuk menyelesaikan permasalahan konsistensi dan keterbacaan kode.

## 4. Rancangan DSL

### 4.1 Karakteristik DSL
- **External DSL:** memiliki sintaks dan grammar tersendiri yang didefinisikan serta diproses menggunakan parser Lark.
- **Deklaratif:** pengguna cukup menyatakan aturan penamaan dan/atau entitas yang ingin diperiksa secara eksplisit, tanpa perlu menulis logika validasi prosedural maupun *regular expression* secara manual.
- **Ringkas dan mudah dibaca (*human-readable*):** sintaks dirancang sederhana dan jelas sehingga mudah dipahami oleh pengguna, berbeda dengan pola regex pada linter umum.
- **Berfokus pada validasi:** memproses masukan DSL untuk memeriksa kesesuaian penamaan dan menghasilkan umpan balik berupa pesan kesalahan yang jelas ketika terjadi pelanggaran.

### 4.2 Pengguna (*Target Users*)
- **Pengembang Python (terutama pemula):** untuk membantu membiasakan diri dengan konvensi penamaan PEP 8.
- **Tim pengembang perangkat lunak:** untuk menyepakati dan menjaga konsistensi aturan penamaan antaranggota tim dalam satu proyek.
- ***Code reviewer* atau pengajar:** untuk memvalidasi kepatuhan penamaan entitas kode secara cepat dan terstruktur.

### 4.3 Ruang Lingkup (*Scope*)
- **Cakupan (*In-scope*):**
  - Mendefinisikan aturan konvensi penamaan melalui file DSL yang di-parse menggunakan Lark.
  - Menerima masukan berupa file kode sumber Python (`.py`) secara keseluruhan, lalu mengekstrak nama entitas `class`, `method`, `variable`, dan `constant` beserta nomor barisnya menggunakan modul `ast` Python.
  - Melakukan *semantic analysis* untuk memvalidasi kesesuaian nama entitas (`CapWords`, `snake_case`, `UPPER_SNAKE_CASE`, atau aturan kustom) terhadap aturan DSL yang didefinisikan.
  - Melaporkan pesan kesalahan yang jelas dan informatif (nama entitas, jenis entitas, nomor baris, dan aturan yang dilanggar) ketika ditemukan pelanggaran penamaan.
- **Batasan (*Out-of-scope*):**
  - Bersifat analisis statis; tidak mengeksekusi kode sumber Python yang diperiksa.
  - Tidak memeriksa aturan PEP 8 di luar konvensi penamaan (seperti indentasi, spasi, panjang baris, maupun urutan `import`).
  - Tidak melakukan perbaikan otomatis (*auto-fix*) terhadap file `.py` yang melanggar aturan.

## 5. Grammar DSL
Tuliskan grammar DSL menggunakan format Lark.

## 6. Rules dan Semantic Analysis
Jelaskan aturan validasi dan proses semantic analysis yang diterapkan.

## 7. Implementasi
Jelaskan implementasi DSL menggunakan Python dan Lark.

## 8. Pengujian
Sertakan test cases yang valid dan tidak valid beserta hasil pengujiannya.

## 9. Kesimpulan
Jelaskan hasil dan keterbatasan DSL yang dikembangkan.

## 10. Referensi
- PEP 8 – Style Guide for Python Code: https://peps.python.org/pep-0008/
- Pylint, `invalid-name` (C0103): https://pylint.readthedocs.io/en/latest/user_guide/messages/convention/invalid-name.html
- `pep8-naming` (PyCQA): https://github.com/pycqa/pep8-naming
- Pylint issue #7305: https://github.com/pylint-dev/pylint/issues/7305


## Panduan Proyek DSL

1. [Buka Template Proyek DSL](templates/README.md)
2. [Buka Dokumentasi Perkuliahan](docs/README.md)
3. [Buka Folder Pengumpulan Proyek](dsl-projects/)

