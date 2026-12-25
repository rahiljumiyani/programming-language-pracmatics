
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

Domain-Specific Language (DSL) dapat menjawab masalah ini. Dengan DSL, aturan dan entitas yang diperiksa dinyatakan secara eksplisit dalam sintaks yang ringkas dan mudah dibaca, lalu diproses oleh parser dan semantic analyzer untuk memvalidasi penamaan class, function, method, variable, dan constant, disertai pesan kesalahan yang jelas.

### 2.2 Rumusan Masalah

1. Bagaimana merepresentasikan ketentuan penamaan Python dalam sebuah DSL?
2. Bagaimana memvalidasi penamaan class, function, method, variable, dan constant berdasarkan ketentuan yang dirujuk dari PEP 8 maupun aturan kustom proyek?
3. Bagaimana memberikan pesan kesalahan yang jelas ketika terjadi pelanggaran penamaan?

### 2.3 Tujuan

1. Merancang DSL untuk memvalidasi penamaan class, function, method, variable, dan constant sesuai konvensi Python.
2. Menyusun grammar DSL menggunakan Lark, beserta rules dan semantic analysis untuk memeriksa kesesuaian nama dengan konvensi.
3. Mengimplementasikan DSL menggunakan Python dan Lark, serta mengujinya dengan test cases valid dan tidak valid.

## 3. Praktik atau Standar Acuan
- **Nama standar/praktik:** PEP 8 – Style Guide for Python Code (bagian *Naming Conventions*)
- **Sumber referensi:** Guido van Rossum, Barry Warsaw, & Alyssa Coghlan, *PEP 8 – Style Guide for Python Code*, https://peps.python.org/pep-0008/#naming-conventions
- **Ketentuan yang digunakan:**
  - **Class:** menggunakan gaya `CapWords` / `PascalCase` (contoh: `UserAccount`).
  - **Function:** menggunakan gaya `snake_case`, yaitu huruf kecil yang dipisahkan dengan *underscore* (contoh: `calculate_total`).
  - **Method:** menggunakan gaya `snake_case`, yaitu huruf kecil yang dipisahkan dengan *underscore* (contoh: `get_balance`).
  - **Variable:** menggunakan gaya `snake_case` (contoh: `total_items`).
  - **Constant:** menggunakan gaya `UPPER_SNAKE_CASE`, yaitu huruf kapital yang dipisahkan dengan *underscore* (contoh: `MAX_RETRY`).
- **Alasan pemilihan acuan:** PEP 8 merupakan panduan gaya resmi yang paling luas digunakan dalam ekosistem Python. Ketentuan penamaannya terdokumentasi dengan jelas untuk setiap jenis entitas kode (`class`, `function`, `method`, `variable`, dan `constant`) serta menjadi rujukan utama berbagai linter Python seperti Pylint dan `pep8-naming`, sehingga relevan untuk menyelesaikan permasalahan konsistensi dan keterbacaan kode.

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
  - Menerima masukan berupa file kode sumber Python (`.py`) secara keseluruhan, lalu mengekstrak nama entitas `class`, `function`, `method`, `variable`, dan `constant` beserta nomor barisnya menggunakan modul `ast` Python.
  - Melakukan *semantic analysis* untuk memvalidasi kesesuaian nama entitas (`CapWords`, `snake_case`, `UPPER_SNAKE_CASE`, atau aturan kustom) terhadap aturan DSL yang didefinisikan.
  - Melaporkan pesan kesalahan yang jelas dan informatif (nama entitas, jenis entitas, nomor baris, dan aturan yang dilanggar) ketika ditemukan pelanggaran penamaan.
- **Batasan (*Out-of-scope*):**
  - Bersifat analisis statis; tidak mengeksekusi kode sumber Python yang diperiksa.
  - Tidak memeriksa aturan PEP 8 di luar konvensi penamaan (seperti indentasi, spasi, panjang baris, maupun urutan `import`).
  - Tidak melakukan perbaikan otomatis (*auto-fix*) terhadap file `.py` yang melanggar aturan.

## 5. Grammar DSL

Grammar untuk **NAPY CONPY** ditulis menggunakan format **Lark** (mode parser `LALR(1)`) dan disimpan pada file [grammar.lark](grammar.lark). Sintaks DSL dirancang secara deklaratif dengan blok kurung kurawal (`{ ... }`) agar ringkas, mudah dibaca, dan tidak bergantung pada indentasi.

```lark
// Grammar DSL: NAPY CONPY (Python Naming Convention Validator)
// Parser: Lark (LALR(1))

start: preset_stmt rule_stmt*
     | rule_stmt+

preset_stmt: "preset" PRESET_NAME

rule_stmt: "rule" ENTITY "{" constraint+ "}"

?constraint: style_prop
           | min_length_prop
           | max_length_prop
           | prefix_prop
           | suffix_prop
           | allow_leading_underscore_prop
           | allow_dunder_prop
           | exclude_prop
           | forbid_prop
           | message_prop

style_prop: "style" ":" STYLE
min_length_prop: "min_length" ":" INT
max_length_prop: "max_length" ":" INT
prefix_prop: "prefix" ":" ESCAPED_STRING
suffix_prop: "suffix" ":" ESCAPED_STRING
allow_leading_underscore_prop: "allow_leading_underscore" ":" BOOL
allow_dunder_prop: "allow_dunder" ":" BOOL
exclude_prop: "exclude" ":" string_list
forbid_prop: "forbid" ":" string_list
message_prop: "message" ":" ESCAPED_STRING

string_list: "[" [ESCAPED_STRING ("," ESCAPED_STRING)*] "]"

PRESET_NAME: "pep8" | "none"
ENTITY: "class" | "method" | "function" | "variable" | "constant"
STYLE: "CapWords" | "snake_case" | "UPPER_SNAKE_CASE" | "camelCase" | "lowercase"
BOOL: "true" | "false"

COMMENT: /#[^\n]*/

%import common.INT
%import common.ESCAPED_STRING
%import common.WS
%ignore WS
%ignore COMMENT
```

### Contoh Penggunaan Sintaks DSL
```text
# Memuat standar bawaan PEP 8, lalu menyesuaikan aturan proyek
preset pep8

rule class {
    style: CapWords
    min_length: 2
}

rule method {
    style: snake_case
    allow_leading_underscore: true
    allow_dunder: true
}

rule variable {
    style: snake_case
    min_length: 2
    max_length: 30
    exclude: ["i", "j", "k"]
    forbid: ["l", "O", "I"]
    message: "Nama variabel harus menggunakan snake_case sesuai standar proyek."
}

rule constant {
    style: UPPER_SNAKE_CASE
}
```

## 6. Rules dan Semantic Analysis

Proses validasi pada **NAPY CONPY** dibagi menjadi dua tahap utama: **(1) Semantic Analysis terhadap file aturan DSL** dan **(2) Ekstraksi AST Python serta Validasi Penamaan** terhadap file `.py` target.

### 6.1 Aturan Default (`preset pep8`) dan Semantik Override
Pernyataan `preset` hanya boleh muncul di bagian paling atas file DSL (dijaga langsung oleh grammar `start: preset_stmt rule_stmt* | rule_stmt+`):
- **`preset pep8`:** Tabel aturan otomatis diisi dengan ketentuan PEP 8 pada tabel di bawah. Blok `rule` yang ditulis setelahnya bersifat **menimpa per-properti (*merge*)**, bukan menghapus seluruh aturan entitas. Sebagai contoh, jika pengguna menulis `rule class { min_length: 2 }` setelah `preset pep8`, maka `style: CapWords` dan `forbid: ["l", "O", "I"]` tetap diwarisi dari preset.
- **`preset none` (atau tanpa `preset`):** Tidak ada aturan bawaan yang dimuat; hanya entitas yang didefinisikan pada blok `rule` yang akan divalidasi, dan setiap blok `rule` wajib mendefinisikan `style` secara eksplisit.

| Entitas | `style` | `allow_leading_underscore` | `allow_dunder` | `forbid` |
| :--- | :--- | :---: | :---: | :--- |
| `class` | `CapWords` | `true` | `false` | `["l", "O", "I"]` |
| `method` | `snake_case` | `true` | `true` | `["l", "O", "I"]` |
| `function` | `snake_case` | `true` | `true` | `["l", "O", "I"]` |
| `variable` | `snake_case` | `true` | `false` | `["l", "O", "I"]` |
| `constant` | `UPPER_SNAKE_CASE` | `true` | `true` | `["l", "O", "I"]` |

> *Catatan:* `constant` memiliki `allow_dunder: true` agar konstanta khusus level modul Python (seperti `__all__` dan `__version__`) tetap dianggap valid, sedangkan `class` dan `variable` umumnya tidak menggunakan format *dunder*.

**Perbedaan properti `exclude` dan `forbid`:**
- **`exclude`:** daftar nama yang **dikecualikan** dari pemeriksaan (dianggap valid meskipun melanggar `style` atau `min_length`, misalnya `["i", "j", "k"]` untuk variabel perulangan).
- **`forbid`:** daftar nama yang **dilarang keras** digunakan (selalu dilaporkan sebagai pelanggaran, misalnya `["l", "O", "I"]` sesuai bagian *Names to Avoid* di PEP 8).

### 6.2 Pola Gaya Penamaan (`STYLE`)
Setiap nilai `STYLE` dipetakan ke aturan pola format berikut:
- **Gaya standar PEP 8:**
  - **`CapWords`:** diawali huruf kapital dan hanya berisi huruf/angka tanpa *underscore* (`^[A-Z][a-zA-Z0-9]*$`).
  - **`snake_case`:** seluruhnya huruf kecil/angka dengan *underscore* tunggal sebagai pemisah (`^[a-z][a-z0-9]*(_[a-z0-9]+)*$`).
  - **`UPPER_SNAKE_CASE`:** seluruhnya huruf kapital/angka dengan *underscore* tunggal sebagai pemisah (`^[A-Z][A-Z0-9]*(_[A-Z0-9]+)*$`).
- **Gaya kustom (non-PEP 8):** disediakan untuk mendukung panduan gaya khusus proyek yang berbeda dari PEP 8 (sesuai Latar Belakang 2.1):
  - **`camelCase`:** diawali huruf kecil dan tanpa *underscore* (`^[a-z][a-zA-Z0-9]*$`).
  - **`lowercase`:** seluruhnya huruf kecil/angka tanpa *underscore* (`^[a-z][a-z0-9]*$`).

### 6.3 Tahap 1: Semantic Analysis pada Aturan DSL
Setelah Lark membentuk *parse tree* dan `Transformer` mengubahnya menjadi struktur aturan (*Rule Table*), *semantic analyzer* melakukan pemeriksaan konsistensi logis berikut:
1. **Deteksi Duplikasi `rule` dan Properti:**
   - Satu jenis `ENTITY` hanya boleh didefinisikan dalam satu blok `rule` (mencegah penimpaan tak sengaja).
   - Properti yang sama (misalnya dua kali `style:` dalam satu blok `rule`) ditolak sebagai *semantic error*.
2. **Konsistensi Batasan Panjang (`min_length` dan `max_length`):**
   - Karena grammar memakai token `common.INT`, nilai negatif (misalnya `-1`) sudah ditolak pada tahap parsing (*syntax error*), sedangkan nilai `0` lolos parser dan ditolak pada tahap *semantic analysis*.
   - Nilai `min_length` dan `max_length` harus bernilai ≥ 1.
   - Jika keduanya didefinisikan, nilai `min_length` tidak boleh lebih besar daripada `max_length` (`min_length > max_length` → *semantic error*).
3. **Deteksi Kontradiksi `exclude` vs `forbid`:** Jika sebuah nama muncul sekaligus di daftar `exclude` dan `forbid` pada entitas yang sama, *semantic analyzer* melaporkannya sebagai kontradiksi aturan (*semantic error*).
4. **Kelengkapan Properti `style`:** Jika menggunakan `preset none` (atau tanpa `preset`), setiap blok `rule` wajib mendefinisikan properti `style` secara eksplisit; jika tidak ada → *semantic error*. Pada `preset pep8`, `style` boleh tidak ditulis karena diwarisi dari default PEP 8.
5. **Konsistensi `prefix`/`suffix` terhadap `style`:** Memeriksa agar `prefix` atau `suffix` tidak bertentangan secara mutlak dengan `style` yang dipilih (misalnya `suffix: "Service"` pada `style: snake_case`, `prefix` berhuruf kecil pada `UPPER_SNAKE_CASE`, atau `prefix` diawali huruf kecil pada `CapWords` → *semantic error*).
6. **Penanganan Daftar Kosong (`exclude: []` / `forbid: []`):**
   - Pada `preset pep8`, `forbid: []` **diizinkan** karena berfungsi mereset daftar larangan bawaan (`["l", "O", "I"]`), sedangkan `exclude: []` menghasilkan *warning*.
   - Pada `preset none`, `forbid: []` maupun `exclude: []` menghasilkan *warning* karena tidak memiliki efek.
7. **Override Gaya Non-PEP 8:** Mengubah gaya suatu entitas di luar konvensi PEP 8 (misalnya `rule constant { style: camelCase }`) bersifat **valid** sebagai fitur aturan kustom proyek (opsional menampilkan catatan *warning* jika `preset pep8` aktif, bukan *error*).
8. **File Hanya Berisi `preset` Tanpa Blok `rule`:** Secara sintaks, `start: preset_stmt rule_stmt* | rule_stmt+` mengizinkan file tanpa blok `rule` selama ada `preset`. Pada `preset pep8`, ini **valid** dan menggunakan seluruh aturan default PEP 8. Pada `preset none` tanpa `rule`, *semantic analyzer* memberikan *warning* karena tidak ada aturan yang akan divalidasi.

### 6.4 Tahap 2: Klasifikasi Entitas AST Python dan Validasi Penamaan
Jika file aturan DSL lolos tahap 1, file sumber Python (`.py`) diproses menggunakan `ast.parse()` dan ditelusuri melalui `ast.NodeVisitor`:

1. **Klasifikasi Entitas Kode Python:**
   - **`class`:** seluruh definisi `ast.ClassDef`.
   - **`method`:** seluruh definisi `ast.FunctionDef` / `ast.AsyncFunctionDef` yang berada di dalam blok `ClassDef`.
   - **`function`:** seluruh definisi `ast.FunctionDef` / `ast.AsyncFunctionDef` di luar blok `ClassDef`.
   - **`constant`:** *assignment* (`ast.Assign` / `ast.AnnAssign`) pada level modul (*global scope*) atau yang memiliki anotasi tipe `Final` (heuristik statis; pada Python nyata tidak semua variabel global merupakan konstanta, misalnya `app = Flask(__name__)`).
   - **`variable`:** *assignment* di dalam fungsi/method, atribut instance (`self.<nama>`), parameter fungsi/method (selain `self`/`cls`), serta target perulangan `for`.

2. **Urutan Evaluasi Aturan Validasi per Identifier:**
   Untuk setiap entitas yang ditemukan (beserta nomor barisnya):
   1. **Cek `forbid`:** Jika nama termasuk dalam daftar `forbid`, langsung dilaporkan sebagai pelanggaran.
   2. **Cek `exclude`:** Jika nama termasuk dalam daftar `exclude`, pemeriksaan dilewati (dianggap valid).
   3. **Cek `allow_dunder`:** Jika nama berbentuk *dunder* (`__nama__`, seperti `__init__`) dan `allow_dunder: true`, pemeriksaan dilewati.
   4. **Penanganan `allow_leading_underscore`:** Jika nama diawali `_` (termasuk awalan tunggal `_helper` maupun *name mangling* `__private`): apabila `allow_leading_underscore: true`, seluruh awalan `_` (`lstrip("_")`) dilepas sementara sebelum evaluasi `style`, `prefix`/`suffix`, serta `min_length`/`max_length` (khusus nama *throwaway* `_`, pemeriksaan dianggap valid). Apabila `allow_leading_underscore: false`, langsung dilaporkan sebagai pelanggaran.
   5. **Cek `style`:** Nama yang telah dinormalisasi (tanpa awalan `_`) dicocokkan terhadap pola `STYLE` yang berlaku.
   6. **Cek `prefix` dan `suffix`:** Memastikan nama yang telah dinormalisasi diawali `prefix` dan/atau diakhiri `suffix` jika dikonfigurasi.
   7. **Cek `min_length` dan `max_length`:** Memastikan panjang nama yang telah dinormalisasi berada dalam rentang yang diizinkan.
   8. **Pelaporan Hasil:** Setiap pelanggaran dicatat lengkap dengan nomor baris, jenis entitas, nama identifier, aturan yang dilanggar, serta alasan penolakan (menggunakan `message` kustom jika disediakan, atau pesan bawaan yang informatif).

## 7. Implementasi

Implementasi **NAPY CONPY** dibangun menggunakan Python dan library **Lark** (`lark 1.3.1`) dengan mode parser `LALR(1)`, serta modul standar Python `ast`, `re`, `dataclasses`, `pathlib`, dan `argparse`.

### 7.1 Struktur File
| File / Folder | Peran |
| :--- | :--- |
| [grammar.lark](grammar.lark) | Definisi grammar DSL dalam format Lark (`LALR(1)`). |
| [main.py](main.py) | Implementasi utama: parser, `DSLTransformer`, *semantic analyzer* Tahap 1, ekstraktor AST Python, validator Tahap 2, dan antarmuka CLI. |
| [test-cases/](test-cases/) | Contoh file aturan DSL (`.dsl`) dan kode sumber Python (`.py`) valid maupun tidak valid untuk pengujian. |

### 7.2 Alur Kerja (*Pipeline*) di `main.py`
1. **Parsing DSL (`build_parser` & `parse_dsl`):** Membaca `grammar.lark` menggunakan `Lark(..., parser="lalr", start="start")` dan mem-parse file aturan DSL menjadi *parse tree*. Jika sintaks tidak valid, `UnexpectedInput` / `LarkError` ditangkap dan dilaporkan sebagai `[SYNTAX ERROR]`.
2. **Transformasi (`DSLTransformer`):** Mengubah *parse tree* menjadi objek `ParsedDSL` berisi nilai `preset` dan daftar `RawRule` (beserta daftar `RawProperty` dan nomor barisnya). Deklarasi mentah dipertahankan agar duplikasi `rule` maupun properti tidak tertimpa diam-diam.
3. **Semantic Analysis Tahap 1 (`analyze_dsl`):**
   - Mengisi *rule table* awal dengan `PEP8_DEFAULTS` jika `preset pep8` aktif, lalu menggabungkan (*merge*) setiap blok `rule` per-properti.
   - Memeriksa seluruh aturan pada Bagian 6.3: duplikasi `rule`/properti, batasan `min_length`/`max_length`, kontradiksi `exclude` vs `forbid` (dicek setelah *merge* dengan preset), kelengkapan `style` pada `preset none`, kompatibilitas `prefix`/`suffix` terhadap `style`, daftar kosong `[]`, catatan *warning* override non-PEP 8, serta file yang hanya berisi `preset`.
4. **Ekstraksi AST Python (`EntityExtractor`):** Mem-parse file `.py` dengan `ast.parse()` dan menelusuri node menggunakan `ast.NodeVisitor` berbasis *scope stack* (`"module"`, `"class"`, `"function"`) untuk mengekstrak `class`, `method`, `function`, `constant`, dan `variable` (termasuk anotasi `Final`, atribut `self.<nama>`, parameter kecuali `self`/`cls`, serta target perulangan `for`).
5. **Validasi Penamaan Tahap 2 (`validate_python_source`):** Mengevaluasi setiap entitas sesuai urutan Bagian 6.4 (`forbid` → `exclude` → `allow_dunder` → `allow_leading_underscore` dengan `lstrip("_")` → `style` → `prefix`/`suffix` → `min_length`/`max_length`).
6. **Pelaporan Hasil (`main`):** Menampilkan *warning*, *semantic error*, atau daftar pelanggaran lengkap dengan nomor baris, jenis entitas, nama identifier, aturan yang dilanggar, serta pesan kesalahan (menggunakan `message` kustom jika tersedia).

### 7.3 Cara Menjalankan
```bash
python main.py <file_aturan.dsl> <file_target.py>
```
Contoh menggunakan file di folder `test-cases/`:
```bash
python main.py test-cases/rules_pep8.dsl test-cases/sample_valid.py
python main.py test-cases/rules_pep8.dsl test-cases/sample_invalid.py
python main.py test-cases/rules_invalid_semantic.dsl test-cases/sample_valid.py
```

Kode keluar (*exit code*):
- `0`: valid (tidak ada *syntax error*, *semantic error*, maupun pelanggaran penamaan).
- `1`: ditemukan *syntax error*, *semantic error*, atau pelanggaran penamaan.
- `2`: file aturan atau file target tidak ditemukan.

### 7.4 Cuplikan Implementasi Utama
Inisialisasi parser Lark dan transformasi aturan:
```python
def build_parser(grammar_path: Path = GRAMMAR_PATH) -> Lark:
    grammar_text = grammar_path.read_text(encoding="utf-8")
    return Lark(grammar_text, parser="lalr", start="start")


def parse_dsl(dsl_text: str, grammar_path: Path = GRAMMAR_PATH) -> ParsedDSL:
    parser = build_parser(grammar_path)
    tree = parser.parse(dsl_text)
    return DSLTransformer().transform(tree)
```

## 8. Pengujian

Pengujian dilakukan menggunakan file aturan DSL dan contoh kode Python yang disimpan pada folder [test-cases/](test-cases/) untuk memverifikasi alur *parsing*, *semantic analysis* Tahap 1, serta validasi penamaan AST Tahap 2.

| No. | Skenario Pengujian | File Aturan DSL | File Target | Hasil yang Diharapkan | Status |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | Kode Python valid sesuai PEP 8 & aturan kustom | `rules_pep8.dsl` | `sample_valid.py` | `[OK]` tidak ada pelanggaran | Lulus |
| 2 | Kode Python melanggar aturan penamaan | `rules_pep8.dsl` | `sample_invalid.py` | `[GAGAL]` 8 pelanggaran terdeteksi (`constant`, `class`, `method`, `function`, `variable`) | Lulus |
| 3 | Aturan DSL mengandung kesalahan semantik | `rules_invalid_semantic.dsl` | `sample_valid.py` | 4 `[SEMANTIC ERROR]` terdeteksi (`min_length > max_length`, kontradiksi `exclude` vs `forbid`, `suffix` tidak sesuai `style`, dan duplikasi `rule`) | Lulus |

### 8.1 Pengujian 1: Kode Python Valid (`sample_valid.py`)
```bash
python main.py test-cases/rules_pep8.dsl test-cases/sample_valid.py
```
![Hasil pengujian valid](test-cases/test_valid_output.png)

### 8.2 Pengujian 2: Kode Python Tidak Valid (`sample_invalid.py`)
```bash
python main.py test-cases/rules_pep8.dsl test-cases/sample_invalid.py
```
![Hasil pengujian tidak valid](test-cases/test_invalid_output.png)

### 8.3 Pengujian 3: Kesalahan Semantik pada File DSL (`rules_invalid_semantic.dsl`)
```bash
python main.py test-cases/rules_invalid_semantic.dsl test-cases/sample_valid.py
```
![Hasil pengujian semantic error](test-cases/test_semantic_error_output.png)

## 9. Kesimpulan

### 9.1 Hasil Pengembangan
Berdasarkan perancangan, implementasi, dan pengujian yang telah dilakukan, **NAPY CONPY** berhasil mencapai seluruh tujuan pengembangan:
1. **Representasi Aturan Penamaan secara Deklaratif:** Ketentuan penamaan Python (berbasis PEP 8 maupun aturan kustom proyek) berhasil direpresentasikan dalam sintaks DSL yang ringkas dan mudah dibaca menggunakan `preset` (`pep8`/`none`), blok `rule`, serta properti eksplisit (`style`, `min_length`, `max_length`, `prefix`, `suffix`, `allow_leading_underscore`, `allow_dunder`, `exclude`, `forbid`, dan `message`) sebagai alternatif yang lebih komunikatif dibandingkan *regular expression*.
2. **Parsing dan Semantic Analysis Dua Tahap:** Grammar DSL di [grammar.lark](grammar.lark) berhasil di-parse menggunakan Lark (`LALR(1)`) dan dilanjutkan dengan *semantic analysis* Tahap 1 di [main.py](main.py) untuk mendeteksi kesalahan logis konfigurasi (seperti duplikasi `rule`/properti, `min_length > max_length`, kontradiksi `exclude` vs `forbid`, dan ketidaksesuaian `prefix`/`suffix` terhadap `style`).
3. **Validasi Kode Python Utuh dan Pelaporan Jelas:** Modul `ast` Python berhasil mengekstrak entitas `class`, `function`, `method`, `variable`, dan `constant` beserta nomor barisnya, lalu memvalidasinya pada Tahap 2 dengan pesan kesalahan yang jelas (baik pesan bawaan maupun `message` kustom). Ketiga skenario pengujian (kode valid, kode tidak valid dengan 8 pelanggaran, serta aturan DSL dengan 4 *semantic error*) seluruhnya berhasil lulus sesuai ekspektasi.

### 9.2 Keterbatasan
Beberapa keterbatasan pada DSL yang dikembangkan saat ini antara lain:
1. **Validasi Berbasis Pola, Bukan Makna Linguistik:** DSL hanya memeriksa format penulisan nama (huruf kapital, *underscore*, panjang, *prefix*/*suffix*), bukan analisis semantik/bahasa alami. Akibatnya, gabungan kata huruf kecil tanpa pemisah (misalnya `userinput` alih-alih `user_input`) tetap dianggap valid secara format `snake_case`.
2. **Heuristik Statis pada Klasifikasi `constant`:** Seluruh *assignment* di level modul (*global scope*) diklasifikasikan sebagai `constant`, padahal pada kode Python nyata tidak semua variabel global berupa konstanta (misalnya `app = Flask(__name__)`), sehingga kasus khusus tersebut perlu dikecualikan secara manual melalui properti `exclude`.
3. **Cakupan Entitas dan Fitur:** Validasi saat ini hanya dijalankan terhadap satu file `.py` per eksekusi (belum mendukung pemindaian folder secara rekursif), belum memeriksa nama file/modul Python maupun variabel di dalam *comprehension*/*walrus operator*, tidak memeriksa aturan PEP 8 di luar penamaan (indentasi, spasi, panjang baris, urutan `import`), serta belum menyediakan fitur perbaikan otomatis (*auto-fix*).
4. **Normalisasi *Leading Underscore*:** Ketika `allow_leading_underscore: true`, implementasi melepas seluruh awalan `_` (`lstrip("_")`), sehingga penamaan dengan lebih dari dua *underscore* di awal (seperti `___nama`) tidak dibedakan dari konvensi *non-public* (`_`) atau *name mangling* (`__`).

## 10. Referensi
- PEP 8 – Style Guide for Python Code: https://peps.python.org/pep-0008/
- Pylint, `invalid-name` (C0103): https://pylint.readthedocs.io/en/latest/user_guide/messages/convention/invalid-name.html
- `pep8-naming` (PyCQA): https://github.com/pycqa/pep8-naming
- Pylint issue #7305: https://github.com/pylint-dev/pylint/issues/7305


## Panduan Proyek DSL

1. [Buka Template Proyek DSL](../../../templates/README.md)
2. [Buka Dokumentasi Perkuliahan](../../../docs/README.md)
3. [Buka Folder Pengumpulan Proyek](../../)

