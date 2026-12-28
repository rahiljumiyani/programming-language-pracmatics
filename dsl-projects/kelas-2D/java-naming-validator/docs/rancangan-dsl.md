# Rancangan DSL - Java Naming Validator

Dokumen ini menjelaskan standar acuan yang dipakai dan bagaimana setiap ketentuannya diterjemahkan menjadi aturan (rules) DSL. Setiap aturan diberi ID tetap (R01-R15). ID yang sama dipakai di grammar, test case, dan laporan hasil pemeriksaan.

## 1. Standar acuan

| Kode | Acuan | Bagian yang dipakai | Peran |
|---|---|---|---|
| ORA | Oracle, *Code Conventions for the Java Programming Language* | Bab 9 Naming Conventions | Acuan utama |
| GJS | Google Java Style Guide | Bab 5 Naming (§5.1, §5.2.1-§5.2.8, §5.3) | Pelengkap: definisi lebih presisi |
| JLS | The Java Language Specification, Java SE 21 | §3.8 Identifiers, §8.8 Constructor Declarations | Aturan bahasa (bukan sekadar gaya) |

### 1.1 Ringkasan ketentuan yang diambil
**Oracle Code Conventions bab 9**
- Package: huruf kecil semua (ASCII).
- Class: kata benda; setiap kata diawali huruf kapital (UpperCamelCase); memakai kata utuh, singkatan hanya jika lebih umum dari bentuk panjangnya (URL, HTML).
- Interface: kapitalisasi sama seperti class.
- Method: kata kerja; huruf pertama kecil, kata berikutnya diawali kapital (lowerCamelCase).
- Variable: huruf pertama kecil (lowerCamelCase); tidak diawali `_` atau `$`; nama satu huruf hanya untuk variabel sementara (`i, j, k, m, n` untuk integer, `c, d, e` untuk karakter).
- Constant: huruf besar semua, kata dipisah garis bawah (`MIN_WIDTH`).

**Google Java Style Guide bab 5**
- §5.1: identifier hanya memakai huruf dan angka ASCII (garis bawah hanya pada kasus tertentu); tidak memakai prefix/suffix khusus seperti `mName`, `s_name`, `name_`.
- §5.2.1: nama package huruf kecil dan angka saja, tanpa garis bawah.
- §5.2.2: nama class UpperCamelCase.
- §5.2.3: nama method lowerCamelCase.
- §5.2.4: nama konstanta UPPER_SNAKE_CASE, **hanya** untuk field `static final` yang isinya tidak dapat diubah (deeply immutable).
- §5.2.5: field non-konstanta lowerCamelCase.
- §5.2.6: parameter lowerCamelCase; nama satu huruf dihindari pada method public.
- §5.2.7: variabel lokal lowerCamelCase; variabel lokal `final` tidak ditulis seperti konstanta.
- §5.2.8: type variable berupa satu huruf kapital (boleh diikuti satu angka, misalnya `T2`) atau nama gaya class diakhiri `T`.
- §5.3: prosedur mengubah frasa menjadi camel case, termasuk penanganan akronim.

**JLS**
- §3.8: identifier yang sah (batas bawah; kode yang melanggarnya tidak bisa dikompilasi).
- §8.8: nama constructor wajib sama dengan nama class yang memuatnya.

### 1.2 Alasan pemilihan dan penanganan perbedaan

- Oracle dipilih sebagai acuan utama karena merupakan konvensi resmi dari pemilik bahasa. Karena dokumennya sudah diarsipkan (1999) dan kurang rinci, bagian yang tidak diatur Oracle dilengkapi oleh Google Java Style Guide.
- **Definisi konstanta** mengikuti Google §5.2.4: hanya field `static final`. Oracle hanya menyebut "class constants" tanpa definisi operasional. Variabel lokal `final` tetap lowerCamelCase (Google §5.2.7).
- **Akronim**: Oracle membolehkan singkatan umum (URL, HTML), sedangkan Google §5.3 menyarankan `XmlHttpRequest`, bukan `XMLHTTPRequest`. Karena akronim tidak bisa dibedakan secara andal dari pola huruf saja, aturan akronim **tidak** diwajibkan. Hal ini dicatat sebagai keterbatasan.
- **Kata benda / kata kerja** (class = kata benda, method = kata kerja) tidak divalidasi karena memerlukan analisis bahasa alami, di luar ruang lingkup DSL ini.

## 2. Pola penamaan

| Nama pola | Regex | Contoh benar | Contoh salah |
|---|---|---|---|
| `UpperCamelCase` | `^[A-Z][a-zA-Z0-9]*$` | `OrderManager` | `orderManager`, `Order_Manager` |
| `lowerCamelCase` | `^[a-z][a-zA-Z0-9]*$` | `calculateTotal` | `CalculateTotal`, `calculate_total` |
| `UPPER_SNAKE_CASE` | `^[A-Z][A-Z0-9]*(_[A-Z0-9]+)*$` | `MAX_SIZE` | `maxSize`, `Max_Size`, `MAX__SIZE` |
| `lowercase` (per segmen package) | `^[a-z][a-z0-9]*$` | `com.polban.order` | `com.Polban.order`, `com.polban.order_app` |
| `TypeVariable` | `^([A-Z][0-9]?|[A-Z][a-zA-Z0-9]*T)$` | `T`, `T2`, `RequestT` | `t`, `Type` |

## 3. Tabel pemetaan acuan -> rules DSL

Tingkat: **ERROR** = melanggar ketentuan yang tegas di acuan; **WARNING** = acuan hanya menyarankan atau memberi pengecualian.

| ID | Elemen Java | Ketentuan (ringkas) | Pola / pemeriksaan | Tingkat | Sumber | Contoh benar | Contoh salah |
|---|---|---|---|---|---|---|---|
| R01 | Package | Huruf kecil dan angka, tanpa garis bawah | `lowercase` per segmen | ERROR | ORA bab 9; GJS §5.2.1 | `com.polban.order` | `com.Polban.Order` |
| R02 | Class | UpperCamelCase | `UpperCamelCase` | ERROR | ORA bab 9; GJS §5.2.2 | `OrderManager` | `order_manager` |
| R03 | Interface | Sama seperti class | `UpperCamelCase` | ERROR | ORA bab 9; GJS §5.2.2 | `Payable` | `payable` |
| R04 | Enum (tipe) | Sama seperti class | `UpperCamelCase` | ERROR | GJS §5.2.2 | `OrderStatus` | `orderStatus` |
| R05 | Method | lowerCamelCase | `lowerCamelCase` | ERROR | ORA bab 9; GJS §5.2.3 | `calculateTotal()` | `Calculate_Total()` |
| R06 | Constant (`static final` field) | UPPER_SNAKE_CASE | `UPPER_SNAKE_CASE`; jenis ditentukan dari modifier `static` **dan** `final` | ERROR | ORA bab 9; GJS §5.2.4 | `MAX_SIZE` | `maxSize` |
| R07 | Enum constant | UPPER_SNAKE_CASE | `UPPER_SNAKE_CASE` | ERROR | GJS §5.2.4 | `IN_PROGRESS` | `inProgress` |
| R08 | Field non-konstanta | lowerCamelCase | `lowerCamelCase` | ERROR | ORA bab 9; GJS §5.2.5 | `totalPrice` | `TotalPrice` |
| R09 | Parameter | lowerCamelCase | `lowerCamelCase` | ERROR | GJS §5.2.6 | `unitPrice` | `Unit_Price` |
| R10 | Variabel lokal (termasuk `final` lokal) | lowerCamelCase, `final` lokal bukan konstanta | `lowerCamelCase` | ERROR | ORA bab 9; GJS §5.2.7 | `final int count` | `final int COUNT` |
| R11 | Type variable (generic) | Satu huruf kapital (+angka) atau nama class + `T` | `TypeVariable` | ERROR | GJS §5.2.8 | `<T>`, `<RequestT>` | `<t>`, `<Type>` |
| R12 | Semua identifier | Tidak diawali/diakhiri `_` atau `$`; tanpa prefix gaya `m`/`s_` | cek karakter awal/akhir dan prefix `s_`/`m` + huruf kapital | ERROR | ORA bab 9; GJS §5.1 | `name` | `_name`, `$name`, `mName`, `name_` |
| R13 | Semua identifier | Hanya huruf dan angka ASCII | `^[A-Za-z0-9_]+$` | ERROR | GJS §5.1 | `harga` | `hargaé` |
| R14 | Field, parameter, variabel lokal | Nama satu huruf hanya untuk variabel sementara (`i,j,k,m,n,c,d,e`), terutama dihindari pada parameter method public | panjang nama = 1 dan bukan variabel loop / temporer | WARNING | ORA bab 9; GJS §5.2.6 | `for (int i ...)` | `public void setX(int x)` |
| R15 | Constructor | Nama wajib sama dengan nama class | bandingkan nama constructor dengan nama class induk | ERROR | JLS §8.8 | `class Order { Order() {} }` | (tidak sama dengan nama class) |

## 4. Ruang lingkup

**Termasuk:** R01-R15 di atas, yaitu bentuk huruf (casing), karakter yang dipakai, penentuan konstanta dari modifier, dan kesesuaian nama constructor.

**Tidak termasuk (keterbatasan):**
- Penanganan akronim gaya Google §5.3 (lihat 1.2).
- Pemeriksaan makna kata (class kata benda, method kata kerja).
- Pemeriksaan "deeply immutable" pada konstanta. Semua field `static final` diperlakukan sebagai konstanta.
- Karakter mata uang selain `$` (misalnya `harga€`). Karakter ini sah menurut JLS, tetapi tidak dikenali parser Tree-sitter, sehingga dilaporkan sebagai error sintaks dan bukan pelanggaran R13.
- `serialVersionUID`. Nama ini ditentukan oleh Java, tetapi tetap dinilai melanggar R06 karena berupa field `static final`. Bisa dikecualikan dengan menambah `allow "serialVersionUID"` pada R06.
- Nama test JUnit yang memakai garis bawah (GJS §5.2.3) dan unnamed variable `_` (GJS §5.2.9).

## 5. Rancangan sintaks DSL

DSL ini bersifat deklaratif: satu blok `rule` mewakili satu aturan R01-R15, dan pola yang dipakai berulang diberi nama lewat `pattern`.

**Pengguna:** mahasiswa, asisten/dosen praktikum, dan developer Java.

**Ruang lingkup:** aturan R01-R15. DSL ini tidak memeriksa format kode, logika program, atau error kompilasi.

**Sintaks:**

```
pattern UpperCamelCase = /^[A-Z][a-zA-Z0-9]*$/

rule R02 for class {
    match UpperCamelCase
    severity error
    message "Class harus UpperCamelCase"
}
```

Kondisi yang tersedia: `match` (harus cocok), `forbid` (tidak boleh cocok), `min_length` (panjang minimum), `allow` (nama pengecualian), dan `same_as class` (khusus constructor). Setiap aturan minimal punya satu kondisi, diikuti `severity` dan `message`. Contoh lengkap R01-R15 ada di `contoh.dsl`.

