# Rancangan DSL: Code Smell Detection DSL

## 1. Identitas Proyek

| Item | Isi |
|---|---|
| Nama DSL | Code Smell Detection DSL|
| Anggota Kelompok | Iyantona Ariesta Putra_251524106, Lexy Almika_251524109 |
| Kelas | 2D |
| Topik DSL | Mengidentifikasi indikasi code smell seperti Long Method, Large Class, dan Duplicate Code |

---

## 2. Latar Belakang dan Tujuan

### 2.1 Latar Belakang
Code smell adalah gejala pada kode sumber yang mengindikasikan adanya masalah desain yang lebih dalam. Kode yang mengandung smell biasanya masih berjalan benar, tetapi lebih sulit dibaca, diubah, dan diuji. Tiga smell yang paling sering dijumpai adalah:

- **Long Method**: method terlalu panjang sehingga menangani terlalu banyak hal.
- **Large Class**: class memegang terlalu banyak tanggung jawab (terlalu banyak method atau field).
- **Duplicate Code**: potongan kode yang sama muncul di lebih dari satu tempat.

Pemeriksaan smell secara manual memakan waktu dan bergantung pada penilaian subjektif reviewer. Selain itu, standar acuan umumnya mendefinisikan smell secara kualitatif, sehingga tiap tim bisa menerapkan ambang batas yang berbeda tanpa dokumentasi yang jelas.

### 2.2 Tujuan
1. Menyediakan DSL yang menggambarkan struktur kode (class, field, method, statement) secara ringkas.
2. Menyediakan blok konfigurasi di dalam DSL sehingga ambang batas deteksi dinyatakan secara eksplisit dan dapat diubah.
3. Menerapkan rules deteksi (Long Method, Large Class, Duplicate Code) berdasarkan standar acuan melalui semantic analysis.
4. Menghasilkan laporan smell yang memuat jenis smell, lokasi, nilai terukur, dan ambang batas.

---

## 3. Praktik atau Standar Acuan

### 3.1 Acuan yang Digunakan

| Peran | Acuan | Digunakan untuk |
|---|---|---|
| **Utama** | Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.). Addison-Wesley. Bab 3 "Bad Smells in Code". (Edisi kedua: Fowler & Beck, 1999.) | Definisi dan karakteristik Long Function/Method, Large Class, dan Duplicated Code |

### 3.2 Ruang Lingkup Acuan
Fowler mendefinisikan *bad smells* sebagai indikasi bahwa kode perlu di-refactor. Daftar smell dalam acuan cukup banyak, tetapi DSL ini hanya mencakup tiga smell yang termasuk dalam topik tugas, yaitu Long Method, Large Class, dan Duplicate Code.

### 3.3 Prinsip dan Ketentuan yang Dijadikan Dasar

| Smell | Ketentuan menurut acuan | Sumber |
|---|---|---|
| Long Method | Method yang panjang lebih sulit dipahami. Semakin panjang sebuah method, semakin sulit dimengerti. Method sebaiknya kecil dan melakukan satu hal. | Fowler (Long Function); Martin (Functions should be small) |
| Large Class | Class yang mencoba melakukan terlalu banyak hal memiliki terlalu banyak field atau method, dan menandakan tanggung jawab yang tercampur. | Fowler (Large Class) |
| Duplicate Code | Struktur kode yang sama muncul di lebih dari satu tempat. Menyatukannya membuat program lebih baik. | Fowler (Duplicated Code); Martin (DRY) |

### 3.4 Alasan Pemilihan Acuan
1. Fowler adalah rujukan yang paling banyak dipakai untuk istilah *code smell*, sehingga definisinya dapat dipertanggungjawabkan dan sesuai dengan nama tiga smell pada topik tugas.
2. Fowler mendefinisikan smell secara kualitatif dan **tidak menetapkan angka baku**. Karena itu DSL ini menyediakan blok `config` agar ambang batas dinyatakan eksplisit, dengan nilai bawaan yang merujuk pada sumber pendukung (Martin, Marinescu, PMD/SonarQube).
3. Pendekatan deteksi berbasis metrik (Marinescu) sesuai dengan cara kerja semantic analysis, yaitu menghitung metrik dari parse tree lalu membandingkannya dengan ambang batas.

---

## 4. Rancangan DSL

### 4.1 Karakteristik
- **Jenis**: *external DSL* dengan grammar sendiri, diproses memakai Python dan Lark.
- **Bentuk input**: deskripsi struktur kode yang disederhanakan (class, field, method, statement), bukan bahasa pemrograman penuh.
- **Output**: laporan code smell dan daftar error validasi.

### 4.2 Pengguna
Mahasiswa, developer, atau reviewer yang ingin memeriksa indikasi code smell pada rancangan struktur kode secara cepat dan konsisten.

### 4.3 Ruang Lingkup

| Termasuk | Tidak termasuk |
|---|---|
| Deteksi Long Method, Large Class, Duplicate Code | Smell lain (Feature Envy, Shotgun Surgery, dll.) |
| Konfigurasi ambang batas di dalam DSL | Parsing bahasa pemrograman nyata (Java, Python, dst.) |
| Struktur sederhana: class, field, method, statement | Analisis tipe, scope variabel, dan alur kontrol yang kompleks |
| Laporan smell dan validasi struktur | Refactoring otomatis |

### 4.4 Alur Pemrosesan

```
Input DSL ──► Lexer/Parser (Lark) ──► Parse Tree ──► Semantic Analysis ──► Laporan
                    │                                      │
           Syntax error dilaporkan             1. Validasi struktur dan config
                                               2. Hitung metrik
                                               3. Terapkan rules deteksi smell
```

### 4.5 Contoh Input DSL

```
config {
  max_method_statements = 10;
  max_class_members = 8;
  min_duplicate_statements = 3;
}

class OrderService {
  field repo : OrderRepository;

  method processOrder(order, user) {
    validate(order);
    total = calculateTotal(order);
    if (total) {
      applyDiscount(order);
    }
    save(order);
    notify(user);
    log(order);
    return total;
  }
}
```

### 4.6 Contoh Output yang Diharapkan

```
[SMELL] Long Method   : OrderService.processOrder
        terukur: 8 statement | ambang batas: 10 -> OK
[SMELL] Large Class   : OrderService
        terukur: 2 anggota   | ambang batas: 8  -> OK
Ringkasan: 0 smell terdeteksi
```
_(Contoh ini akan disesuaikan dengan hasil implementasi sebenarnya.)_

---

## 5. Grammar DSL

```lark
start: config? class_decl+

config: "config" "{" setting+ "}"
setting: NAME "=" NUMBER ";"

class_decl: "class" NAME "{" member* "}"
?member: field_decl | method_decl
field_decl: "field" NAME ":" NAME ";"

method_decl: "method" NAME "(" [param_list] ")" "{" statement* "}"
param_list: NAME ("," NAME)*

?statement: assign_stmt | call_stmt | if_stmt | loop_stmt | return_stmt
assign_stmt: NAME "=" expr ";"
call_stmt: NAME "(" [arg_list] ")" ";"
if_stmt: "if" "(" expr ")" "{" statement* "}"
loop_stmt: "while" "(" expr ")" "{" statement* "}"
return_stmt: "return" expr? ";"

arg_list: expr ("," expr)*
?expr: NAME | NUMBER | STRING | NAME "(" [arg_list] ")"

NAME: /[a-zA-Z_][a-zA-Z0-9_]*/
STRING: /"[^"]*"/
%import common.NUMBER
%import common.WS
%ignore WS
%ignore /\/\/[^\n]*/
```

### 5.1 Ringkasan Struktur

| Elemen | Fungsi |
|---|---|
| `config` / `setting` | Menyatakan ambang batas deteksi |
| `class_decl` | Mendeklarasikan class beserta anggotanya |
| `field_decl` | Mendeklarasikan atribut class |
| `method_decl` / `param_list` | Mendeklarasikan method, parameter, dan isinya |
| `statement` | Satuan yang dihitung sebagai "baris" kode |

---

## 6. Rules dan Semantic Analysis

### 6.1 Rules Validasi Struktur

| ID | Rule | Tingkat |
|---|---|---|
| V-01 | Nama class tidak boleh duplikat dalam satu file | Error |
| V-02 | Nama method tidak boleh duplikat dalam satu class | Error |
| V-03 | Nama field tidak boleh duplikat dalam satu class | Error |
| V-04 | Nama parameter tidak boleh duplikat dalam satu method | Error |
| V-05 | Key pada `config` harus termasuk key yang dikenal (lihat 6.2) | Error |
| V-06 | Nilai ambang batas pada `config` harus bilangan bulat positif | Error |
| V-07 | Key `config` tidak boleh didefinisikan lebih dari sekali | Error |

### 6.2 Konfigurasi Ambang Batas

| Key config | Fungsi | Nilai bawaan (usulan) |
|---|---|---|
| `max_method_statements` | Batas jumlah statement per method |  |
| `max_class_members` | Batas jumlah anggota (field + method) per class |  |
| `min_duplicate_statements` | Jumlah minimal statement berurutan yang dianggap duplikat |  |


### 6.3 Rules Deteksi Code Smell

| ID | Smell | Metrik | Kondisi terdeteksi | Dasar acuan |
|---|---|---|---|---|
| S-01 | Long Method | Jumlah statement dalam method (termasuk statement di dalam `if` dan `while`) | `jumlah_statement > max_method_statements` | Fowler (Long Function); Martin (Functions) |
| S-02 | Large Class | Jumlah anggota = field + method | `jumlah_anggota > max_class_members` | Fowler (Large Class) |
| S-03 | Duplicate Code | Urutan statement yang sudah dinormalisasi | Urutan ≥ `min_duplicate_statements` statement berurutan yang identik muncul lebih dari satu kali (antar method atau antar class) | Fowler (Duplicated Code); Martin (DRY) |

### 6.4 Tahapan Semantic Analysis
1. **Validasi struktur dan config** (V-01 s.d. V-07).
2. **Pengukuran metrik**: hitung jumlah statement tiap method dan jumlah anggota tiap class.
3. **Normalisasi statement** untuk deteksi duplikat: ubah tiap statement menjadi bentuk kanonik (misalnya dengan menyeragamkan spasi) agar bisa dibandingkan.
4. **Deteksi duplikat**: cari urutan statement identik dengan *sliding window* berukuran `min_duplicate_statements`, lalu kelompokkan berdasarkan kesamaan.
5. **Pelaporan**: keluarkan daftar smell berisi jenis, lokasi, nilai terukur, ambang batas, dan rule ID.

### 6.5 Keterlacakan: Acuan → Grammar → Rules

| Ketentuan acuan | Elemen grammar yang mendukung | Rule |
|---|---|---|
| Method yang panjang sulit dipahami (Fowler, Martin) | `method_decl`, `statement` | S-01 |
| Class dengan terlalu banyak tanggung jawab (Fowler) | `class_decl`, `field_decl`, `method_decl` | S-02 |
| Kode yang sama tidak boleh berulang (Fowler, DRY) | `statement` dan semua variannya | S-03 |
| Ambang batas bersifat kontekstual, tidak baku (Fowler) | `config`, `setting` | V-05, V-06, V-07 |
| Struktur kode harus konsisten agar bisa diukur | `class_decl`, `method_decl`, `param_list` | V-01 s.d. V-04 |

---

## 7. Implementasi

_(Akan dilengkapi pada tahap berikutnya.)_

Rencana implementasi:
- `grammar.lark`: definisi grammar.
- `main.py`: memuat grammar, mem-parse input, menjalankan semantic analysis memakai `lark.Visitor` atau `lark.Transformer`, lalu mencetak laporan.
- Pustaka: Python 3 dan Lark (`pip install lark`).

---

## 8. Pengujian

_(Akan dilengkapi pada tahap berikutnya. Detail ada di `test_cases/test_cases.md`.)_

Rencana kategori test case:

| Kategori | Contoh |
|---|---|
| Valid, tanpa smell | Class kecil dengan method pendek |
| Valid, Long Method | Method melebihi `max_method_statements` |
| Valid, Large Class | Class melebihi `max_class_members` |
| Valid, Duplicate Code | Dua method dengan urutan statement identik |
| Tidak valid (sintaks) | Tanda `;` atau `}` hilang |
| Tidak valid (semantik) | Nama class duplikat; key config tidak dikenal; nilai config negatif atau nol |

---

## 9. Kesimpulan

_(Akan dilengkapi setelah implementasi dan pengujian selesai.)_

---

## 10. Referensi

1. Fowler, M. (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.). Addison-Wesley.
2. Fowler, M., & Beck, K. (1999). *Refactoring: Improving the Design of Existing Code*. Addison-Wesley. (Bab "Bad Smells in Code")
3. Lark Parsing Toolkit Documentation: https://lark-parser.readthedocs.io