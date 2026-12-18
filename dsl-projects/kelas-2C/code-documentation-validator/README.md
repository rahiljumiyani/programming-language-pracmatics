# Code Documentation Validator DSL

## 1. Identitas Proyek
- Nama DSL: Code Documentation Validator DSL
- Nama Kelompok: Fatih & Fadhil
- Anggota Kelompok:
    - Muhammad Al Fatih (251524075)
    - Muhammad Fadhil Arifin (251524076)
- Kelas: 2C
- Topik DSL: Memvalidasi kelengkapan dokumentasi class, method, parameter, dan return value.

## 2. Latar Belakang dan Tujuan
Banyak kode Python pada awalnya tidak dilengkapi docstring yang lengkap dan terstruktur, sehingga sulit dipahami, dipelihara, dan diverifikasi apakah dokumentasi sudah memenuhi standar yang berlaku.

Tujuan pengembangan DSL ini adalah membuat Domain-Specific Language (DSL) kecil yang dapat menulis aturan validasi dokumentasi untuk kode Python, kemudian mengevaluasi apakah class, method, parameter, dan return value sudah memiliki docstring serta bagian `Args:` / `Returns:` / `Yields:` serta format baris ringkasan sesuai standar.

## 3. Praktik atau Standar Acuan
- Nama standar/praktik: Google Python Style Guide, bagian 3.8 (*Comments and Docstrings*), dengan PEP 257 (*Docstring Conventions*) sebagai pendukung.
- Sumber referensi:
  - Google Python Style Guide — 3.8 Comments and Docstrings: https://google.github.io/styleguide/pyguide (diakses 17 Desember 2026)
  - PEP 257 — Docstring Conventions: https://peps.python.org/pep-0257/ (diakses 17 Desember 2026)
- Ketentuan yang digunakan:
  - **K1 (3.8.1, 3.8.3, 3.8.4):** `class` dan `function`/`method` publik (serta fungsi berukuran tidak sepele atau berlogika tidak jelas) wajib memiliki docstring (string literal pertama pada body).
  - **K2 (3.8.3):** Setiap parameter fungsi/method dijelaskan di bagian `Args:`; parameter `self`/`cls` tidak ditulis di dalam `Args:` mengikuti contoh pada standar (`SampleClass.__init__`).
  - **K3 (3.8.3):** Nilai kembalian dijelaskan di bagian `Returns:`; bagian ini tidak wajib apabila fungsi hanya mengembalikan `None`.
  - **K4 (3.8.3):** Fungsi generator (yang menggunakan `yield`) wajib menggunakan bagian `Yields:` sebagai pengganti `Returns:`.
  - **K5 (3.8.1):** Baris ringkasan (*summary line*) pada docstring harus berupa satu baris fisik maksimal 80 karakter, diakhiri tanda baca `.`, `?`, atau `!`, serta diikuti satu baris kosong apabila docstring berlanjut ke penjelasan berikutnya.
- Alasan pemilihan acuan:
  1. Google Python Style Guide bagian 3.8 merupakan standar dokumentasi Python yang resmi, terbuka, terdokumentasi jelas, dan digunakan secara luas di industri.
  2. Ketentuan K1–K5 memiliki struktur sintaksis yang konsisten (keberadaan docstring, label `Args:`, `Returns:`, `Yields:`, serta tanda baca akhir, panjang maksimal baris ringkasan, dan baris kosong setelah ringkasan), sehingga dapat diterjemahkan secara langsung menjadi aturan DSL dan diperiksa secara otomatis.
  3. PEP 257 melengkapi acuan utama sebagai standar resmi konvensi dasar penulisan docstring di Python.

## 4. Rancangan DSL
- **Karakteristik DSL:** Deklaratif dan *case-sensitive*. Pengguna cukup menuliskan target yang diperiksa (`CLASSES` atau `FUNCTIONS`) dan daftar aturan `REQUIRE ...` di dalam blok `CHECK ... END` tanpa perlu mengubah kode program pemeriksa.
- **Target Pengguna:** Mahasiswa, pengembang Python, atau pengajar yang ingin memvalidasi kepatuhan dokumentasi kode Python terhadap aturan Google Style Guide secara cepat.
- **Ruang Lingkup:**
  - Target `CLASSES` memeriksa definisi class pada file Python.
  - Target `FUNCTIONS` mencakup seluruh definisi `def` pada file Python (method di dalam class, function di luar class, generator, dan property), mengikuti definisi pada Google Python Style Guide bagian 3.8.3.
  - Ruang lingkup dibatasi pada K1–K5. Setiap aturan di dalam file `.dsl` bersifat pilihan pengguna (*opt-in*), meskipun standar 3.8.3 memperbolehkan penghilangan `Args:`/`Returns:` untuk fungsi sederhana dengan docstring satu baris. Penyelarasan indentasi teks lanjutan terhadap tanda kutip pembuka (3.8.1), dokumentasi tingkat package/module, bagian `Raises:`/`Attributes:`, pengecualian `@override`, serta gaya bahasa kalimat docstring tidak dicakup pada versi ini.
- **Contoh Aturan DSL ([rules/google-docstring.dsl](rules/google-docstring.dsl)):**
```text
CHECK CLASSES
    REQUIRE DOCSTRING
    REQUIRE SUMMARY PUNCTUATION
    REQUIRE SUMMARY MAX LENGTH 80
    REQUIRE BLANK LINE AFTER SUMMARY
END

CHECK FUNCTIONS
    REQUIRE DOCSTRING
    REQUIRE ARGS DOCUMENTED
    REQUIRE RETURNS WHEN RETURNING VALUE
    REQUIRE YIELDS WHEN GENERATOR
    REQUIRE SUMMARY PUNCTUATION
    REQUIRE SUMMARY MAX LENGTH 80
    REQUIRE BLANK LINE AFTER SUMMARY
END
```
- Tabel penelusuran standar dan catatan keputusan desain tersedia di [docs/rancangan-dsl.md](docs/rancangan-dsl.md).

## 5. Grammar DSL
```lark
start: check_block+

check_block: "CHECK" TARGET requirement+ "END"

TARGET: "CLASSES" | "FUNCTIONS"

requirement: docstring_rule
           | args_rule
           | returns_rule
           | yields_rule
           | summary_punct_rule
           | summary_length_rule
           | summary_blank_rule

docstring_rule:      "REQUIRE" "DOCSTRING"
args_rule:           "REQUIRE" "ARGS" "DOCUMENTED"
returns_rule:        "REQUIRE" "RETURNS" "WHEN" "RETURNING" "VALUE"
yields_rule:         "REQUIRE" "YIELDS" "WHEN" "GENERATOR"
summary_punct_rule:  "REQUIRE" "SUMMARY" "PUNCTUATION"
summary_length_rule: "REQUIRE" "SUMMARY" "MAX" "LENGTH" NUMBER
summary_blank_rule:  "REQUIRE" "BLANK" "LINE" "AFTER" "SUMMARY"

NUMBER: /[0-9]+/

%import common.WS
%ignore WS
```

## 6. Rules dan Semantic Analysis
- **Aturan Validasi (Rules):**
  - `REQUIRE DOCSTRING` *(K1)*: Memastikan target (`class` atau `function`/`method`) memiliki docstring sebagai string literal pertama pada body.
  - `REQUIRE ARGS DOCUMENTED` *(K2)*: Memastikan setiap parameter fungsi/method (kecuali `self`/`cls`) tercantum pada bagian `Args:`.
  - `REQUIRE RETURNS WHEN RETURNING VALUE` *(K3)*: Memastikan fungsi yang mengembalikan nilai non-`None` memiliki bagian `Returns:`.
  - `REQUIRE YIELDS WHEN GENERATOR` *(K4)*: Memastikan fungsi generator (`yield`) memiliki bagian `Yields:`.
  - `REQUIRE SUMMARY PUNCTUATION` *(K5a)*: Memastikan baris ringkasan docstring diakhiri `.`, `?`, atau `!`.
  - `REQUIRE SUMMARY MAX LENGTH <N>` *(K5b)*: Memastikan panjang baris ringkasan docstring tidak melebihi `<N>` karakter (default `80`).
  - `REQUIRE BLANK LINE AFTER SUMMARY` *(K5c)*: Memastikan ada satu baris kosong setelah baris ringkasan apabila docstring berlanjut ke penjelasan berikutnya.
- **Rencana Semantic Analysis:**
  Pemeriksaan makna berikut dirancang untuk diterapkan setelah proses *parsing*:
  1. Menolak aturan khusus fungsi (`REQUIRE ARGS DOCUMENTED`, `REQUIRE RETURNS WHEN RETURNING VALUE`, `REQUIRE YIELDS WHEN GENERATOR`) apabila ditulis di dalam blok `CHECK CLASSES`.
  2. Menolak duplikasi blok `CHECK <TARGET>` untuk target yang sama dalam satu file `.dsl`.
  3. Memastikan nilai batas `NUMBER` pada `REQUIRE SUMMARY MAX LENGTH <N>` lebih besar dari `0`.
  4. Menolak atau memberi peringatan atas duplikasi aturan yang sama di dalam satu blok `CHECK`.

## 7. Implementasi
*(Akan dilengkapi pada tahap implementasi menggunakan Python dan Lark.)*

## 8. Pengujian
*(Akan dilengkapi pada tahap pengujian dengan test cases valid dan tidak valid beserta hasilnya.)*

## 9. Kesimpulan
*(Akan dilengkapi setelah implementasi dan pengujian selesai.)*

## 10. Referensi
1. Google Python Style Guide — 3.8 Comments and Docstrings: https://google.github.io/styleguide/pyguide (diakses 17 Desember 2026)
2. PEP 257 — Docstring Conventions: https://peps.python.org/pep-0257/ (diakses 17 Desember 2026)
3. Dokumentasi Lark Parser: https://lark-parser.readthedocs.io/
