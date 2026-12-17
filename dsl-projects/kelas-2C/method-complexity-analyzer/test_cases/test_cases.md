# Dokumentasi Pengujian DSL Method Complexity Analyzer

## 1. Tujuan Pengujian

Pengujian dilakukan untuk memastikan bahwa DSL Method Complexity Analyzer mampu memproses deklarasi method, menghitung kompleksitas method, serta mendeteksi pelanggaran aturan dan kesalahan sintaks. Pengujian terdiri dari enam test case yang mencakup kondisi valid, batas maksimum, pelanggaran parameter, pelanggaran statement, dan kesalahan sintaks.

---

## 2. Daftar Test Case

### TC-01 — Valid Method Sederhana

**Tujuan:** Memastikan parser dapat membaca method sederhana dengan dua parameter dan tiga statement.

**Input DSL:**

```text
method hitungTotal(harga, qty) {
    var total = harga * qty;
    simpan(total);
    return total;
}
```

**Hasil yang Diharapkan:** Method berhasil diproses dengan 2 parameter, 3 statement, dan status VALID.

**Output Aktual:**

```text
Parsing berhasil! Daftar method ditemukan:
============================================================
Method               : hitungTotal(harga, qty)
Jumlah Parameter     : 2 (maks 3)
Jumlah Statement     : 3 (maks 20)
Jumlah Percabangan   : 0
Cyclomatic Complexity: 1 (maks 10)
Max Nesting Depth    : 0 (maks 2)
Status Validasi      : VALID
============================================================
```

**Status:** PASS

---

### TC-02 — Valid Boundary

**Tujuan:** Memastikan method tetap dinyatakan valid ketika menggunakan tepat 3 parameter dan 20 statement.

**Input DSL:**

```text
method prosesData(a, b, c) {
    var x1 = a;
    var x2 = b;
    var x3 = c;
    x1 = a + b;
    x2 = b + c;
    x3 = a + c;
    x1 = x1 + 1;
    x2 = x2 + 1;
    x3 = x3 + 1;
    x1 = x1 * 2;
    x2 = x2 * 2;
    x3 = x3 * 2;
    x1 = x1 - 1;
    x2 = x2 - 1;
    x3 = x3 - 1;
    x1 = x1 / 2;
    x2 = x2 / 2;
    x3 = x3 / 2;
    x1 = x1 + 5;
    return x1;
}
```

**Hasil yang Diharapkan:** Method dinyatakan VALID karena jumlah parameter dan statement tepat pada batas maksimum.

**Output Aktual:**

```text
Parsing berhasil! Daftar method ditemukan:
============================================================
Method               : prosesData(a, b, c)
Jumlah Parameter     : 3 (maks 3)
Jumlah Statement     : 20 (maks 20)
Jumlah Percabangan   : 0
Cyclomatic Complexity: 1 (maks 10)
Max Nesting Depth    : 0 (maks 2)
Status Validasi      : VALID
============================================================
```

**Status:** PASS

---

### TC-03 — Invalid Parameter

**Tujuan:** Memastikan sistem mendeteksi jumlah parameter yang melebihi batas maksimum.

**Input DSL:**

```text
method hitung(a, b, c, d, e) {
    return a;
}
```

**Hasil yang Diharapkan:** Method dinyatakan INVALID karena memiliki 5 parameter, melebihi batas maksimum 3.

**Output Aktual:**

```text
Parsing berhasil! Daftar method ditemukan:
============================================================
Method               : hitung(a, b, c, d, e)
Jumlah Parameter     : 5 (maks 3)
Jumlah Statement     : 1 (maks 20)
Jumlah Percabangan   : 0
Cyclomatic Complexity: 1 (maks 10)
Max Nesting Depth    : 0 (maks 2)
Status Validasi      : INVALID
Pelanggaran:
  1. [PARAM] Jumlah parameter (5) melebihi batas maksimal (3). Saran: Gabungkan parameter terkait ke dalam objek/parameter object (Clean Code).
```

**Status:** PASS

---

### TC-04 — Invalid Duplicate Parameter

**Tujuan:** Memastikan sistem dapat mendeteksi nama parameter yang digunakan lebih dari satu kali.

**Input DSL:**

```text
method hitung(a, b, a) {
    return a;
}
```

**Hasil yang Diharapkan:** Method dinyatakan INVALID karena terdapat parameter duplikat, yaitu `a`.

**Output Aktual:**

```text
Parsing berhasil! Daftar method ditemukan:
============================================================
Method               : hitung(a, b, a)
Jumlah Parameter     : 3 (maks 3)
Jumlah Statement     : 1 (maks 20)
Jumlah Percabangan   : 0
Cyclomatic Complexity: 1 (maks 10)
Max Nesting Depth    : 0 (maks 2)
Status Validasi      : INVALID
Pelanggaran:
  1. [SEMANTIC] Terdapat nama parameter duplikat: a. Saran: Gunakan nama parameter yang unik.
```

**Status:** PASS

---

### TC-05 — Invalid Statement

**Tujuan:** Memastikan sistem mendeteksi jumlah statement yang melebihi batas maksimum 20.

**Input DSL:**

```text
method prosesData(a) {
    var x = a;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    x = x + 1;
    return x;
}
```

**Hasil yang Diharapkan:** Method dinyatakan INVALID karena memiliki 21 statement, melebihi batas maksimum 20.

**Output Aktual:**

```text
Parsing berhasil! Daftar method ditemukan:
============================================================
Method               : prosesData(a)
Jumlah Parameter     : 1 (maks 3)
Jumlah Statement     : 21 (maks 20)
Jumlah Percabangan   : 0
Cyclomatic Complexity: 1 (maks 10)
Max Nesting Depth    : 0 (maks 2)
Status Validasi      : INVALID
Pelanggaran:
  1. [STATEMENT] Jumlah statement (21) melebihi batas maksimal (20). Saran: Pecah method menjadi beberapa helper method kecil (Extract Method).
```

**Status:** PASS

---

### TC-06 — Invalid Syntax Error

**Tujuan:** Memastikan parser dapat mendeteksi kesalahan sintaks ketika tanda titik koma tidak dituliskan pada akhir statement.

**Input DSL:**

```text
method hitung(a) {
    var hasil = a
    return hasil;
}
```

**Hasil yang Diharapkan:** Parser menampilkan pesan SYNTAX ERROR karena statement `var hasil = a` tidak diakhiri tanda titik koma (`;`).

**Output Aktual:**

```text
[SYNTAX ERROR] Baris 3, Kolom 5:
    return hasil;
    ^
```

**Status:** PASS

---

## 3. Kesimpulan Pengujian

Berdasarkan enam test case yang telah dijalankan, seluruh pengujian berhasil memperoleh hasil sesuai dengan skenario yang diharapkan. Sistem mampu memproses method yang valid, mengenali kondisi batas maksimum parameter dan statement, mendeteksi parameter duplikat, mengidentifikasi jumlah statement yang berlebihan, serta menampilkan kesalahan sintaks beserta lokasi kesalahannya.

Dengan demikian, seluruh pengujian C10 memperoleh hasil **6 dari 6 test case PASS**.