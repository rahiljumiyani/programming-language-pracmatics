# Rancangan DSL — Code Documentation Validator

Dokumen ini menjelaskan rancangan teknis **Code Documentation Validator DSL**, mulai dari standar acuan, sintaks dan grammar, rancangan *semantic analysis*, hingga keputusan desain dan keterbatasannya.

---

## 1. Gambaran Umum

- **Tujuan:** Menyediakan DSL deklaratif untuk mendefinisikan aturan validasi kelengkapan dan format docstring pada kode sumber Python.
- **Bahasa yang diperiksa:** Python.
- **Standar acuan:**
  - **Google Python Style Guide, bagian 3.8 (*Comments and Docstrings*)** — standar utama.
  - **PEP 257 (*Docstring Conventions*)** — standar pendukung.

---

## 2. Penelusuran Standar Acuan (K1–K5)

| ID | Ketentuan di standar | Sumber | Aturan DSL | Pemeriksaan yang dilakukan |
|---|---|---|---|---|
| K1 | `class` dan `function`/`method` publik (atau fungsi non-trivial/berlogika tidak jelas) memiliki docstring sebagai string literal pertama pada body. | Google Python Style Guide 3.8.1, 3.8.3, 3.8.4 | `REQUIRE DOCSTRING` | Elemen target harus memiliki docstring (string literal pertama pada body). |
| K2 | Tiap parameter fungsi (tanpa `self`/`cls`, mengikuti contoh standar `SampleClass.__init__`) dijelaskan di bagian `Args:`. | Google Python Style Guide 3.8.3 (*Args:*) | `REQUIRE ARGS DOCUMENTED` | Setiap parameter di kode (kecuali `self`/`cls`) harus muncul pada bagian `Args:`. |
| K3 | Nilai kembalian dijelaskan di bagian `Returns:`; tidak wajib jika fungsi hanya mengembalikan `None`. | Google Python Style Guide 3.8.3 (*Returns:*) | `REQUIRE RETURNS WHEN RETURNING VALUE` | Jika fungsi mengembalikan nilai non-`None`, docstring harus memiliki bagian `Returns:`. |
| K4 | Generator memakai `Yields:` sebagai pengganti `Returns:`. | Google Python Style Guide 3.8.3 (*Yields:*) | `REQUIRE YIELDS WHEN GENERATOR` | Jika fungsi adalah generator (`yield`), docstring harus memiliki bagian `Yields:`. |
| K5a | Baris ringkasan (*summary line*) diakhiri tanda baca `.`, `?`, atau `!`. | Google Python Style Guide 3.8.1 | `REQUIRE SUMMARY PUNCTUATION` | Karakter terakhir baris pertama docstring harus berupa `.`, `?`, atau `!`. |
| K5b | Baris ringkasan berupa satu baris fisik maksimal 80 karakter. | Google Python Style Guide 3.8.1 | `REQUIRE SUMMARY MAX LENGTH 80` | Panjang karakter baris pertama docstring `<=` angka batas (default `80`). |
| K5c | Jika docstring berlanjut, baris ringkasan diikuti satu baris kosong. | Google Python Style Guide 3.8.1 | `REQUIRE BLANK LINE AFTER SUMMARY` | Baris kedua docstring harus kosong apabila docstring terdiri dari lebih dari satu baris. |

### Catatan Cakupan Standar
- Bagian 3.8.3 memperbolehkan penghilangan `Args:`/`Returns:` untuk fungsi sederhana yang cukup dijelaskan dengan docstring satu baris. Pada DSL ini, aturan bersifat pilihan pengguna (*opt-in*): suatu aturan hanya diperiksa apabila klausa `REQUIRE`-nya dituliskan di file `.dsl`.
- Ketentuan pada 3.8.1 mengenai penyelarasan indentasi teks lanjutan dengan tanda kutip pembuka berada di luar ruang lingkup versi ini dan dicatat sebagai keterbatasan.

---

## 3. Rancangan Sintaks dan Grammar

### Karakteristik
- **Deklaratif dan *case-sensitive*:** pengguna menuliskan target dan aturan yang diinginkan tanpa mengubah kode program validator.
- Setiap blok aturan diawali dengan `CHECK <TARGET>` dan diakhiri dengan `END`.
- Di dalam satu blok terdapat satu atau lebih klausa `REQUIRE ...`.

### Ruang Lingkup Target
- `CLASSES` — seluruh definisi `class`.
- `FUNCTIONS` — seluruh definisi `def` (mencakup *method* di dalam class, *function* di luar class, generator, dan *property*), mengikuti definisi *function* pada Google Python Style Guide bagian 3.8.3.

### Contoh Aturan DSL (`rules/google-docstring.dsl`)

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

### Definisi Grammar Lark (`grammar.lark`)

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

---

## 4. Analisis Semantik (Semantic Analysis)

Grammar Lark hanya memeriksa bentuk sintaks. Pemeriksaan makna berikut dirancang untuk diterapkan setelah proses *parsing*:

1. **Kesesuaian aturan terhadap target:** aturan khusus fungsi (`REQUIRE ARGS DOCUMENTED`, `REQUIRE RETURNS WHEN RETURNING VALUE`, dan `REQUIRE YIELDS WHEN GENERATOR`) ditolak apabila ditulis di dalam blok `CHECK CLASSES`, karena `class` tidak memiliki daftar parameter fungsi, `return`, maupun `yield`.
2. **Keunikan blok target:** blok `CHECK <TARGET>` untuk target yang sama (`CLASSES` atau `FUNCTIONS`) tidak boleh muncul lebih dari satu kali dalam satu file `.dsl`.
3. **Validitas nilai parameter panjang:** nilai `NUMBER` pada `REQUIRE SUMMARY MAX LENGTH <N>` harus lebih besar dari `0`.
4. **Duplikasi aturan dalam satu blok:** aturan yang sama tidak boleh diduplikasi di dalam satu blok `CHECK` (ditolak atau diberi peringatan agar tidak menghasilkan pelanggaran ganda).

---

## 5. Keputusan Desain dan Keterbatasan

### Keputusan Desain Teknis
- **Target `CLASSES` dan `FUNCTIONS`:** tidak menggunakan target `METHODS` terpisah, melainkan mengikuti Google Python Style Guide 3.8.3 yang mendefinisikan *function* mencakup *method*, *function*, *generator*, dan *property*.
- **K5 sebagai paket 3 aturan baris ringkasan:** merujuk Google Python Style Guide 3.8.1, pemeriksaan ringkasan dibagi menjadi tanda baca akhir (`PUNCTUATION`), panjang maksimal yang dapat dikonfigurasi (`MAX LENGTH <N>`), dan baris kosong setelah ringkasan (`BLANK LINE AFTER SUMMARY`).
- **Aturan bersifat *opt-in*:** validator hanya menegakkan aturan yang dituliskan di dalam file `.dsl`, sehingga pengguna dapat menyesuaikan tingkat keketatan pemeriksaan.

### Keterbatasan Versi Ini
- Penyelarasan indentasi teks lanjutan terhadap tanda kutip pembuka docstring (3.8.1) belum diperiksa.
- Dokumentasi tingkat *package*/*module* (3.8.2), bagian `Raises:`/`Attributes:` (3.8.3–3.8.4), pengecualian `@override` (3.8.3.1), serta kualitas bahasa/tata bahasa kalimat docstring (3.8.6) tidak dicakup pada versi ini.

---

## 6. Referensi

| No | Sumber | Link | Tanggal akses |
|---|---|---|---|
| 1 | Google Python Style Guide, bagian 3.8 | https://google.github.io/styleguide/pyguide | 17 Desember 2026 |
| 2 | PEP 257, Docstring Conventions | https://peps.python.org/pep-0257/ | 17 Desember 2026 |
| 3 | Dokumentasi Lark Parser | https://lark-parser.readthedocs.io/ | — |
