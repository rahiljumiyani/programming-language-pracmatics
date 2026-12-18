# Dokumentasi Pengujian DSL Method Complexity Analyzer

## 1. Tujuan Pengujian

Pengujian dilakukan untuk memastikan bahwa DSL Method Complexity Analyzer mampu memproses deklarasi method, menghitung kompleksitas method, serta mendeteksi pelanggaran aturan dan kesalahan sintaks. Pengujian terdiri dari sebelas test case yang mencakup kondisi valid, batas maksimum, pelanggaran jumlah dan duplikasi parameter, pelanggaran jumlah statement, kesalahan sintaks, percabangan valid, pelanggaran *Cyclomatic Complexity*, pelanggaran kedalaman *nesting*, pelanggaran kombinasi seluruh aturan, serta input *multi-method*.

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

### TC-07: Percabangan Valid (if-else if-else & switch-case)

**Tujuan:** Memastikan method dengan kombinasi percabangan `if`/`else if`/`else` dan `switch`/`case` dinyatakan VALID selama Cyclomatic Complexity <= 10 dan nesting <= 2.

**Input DSL:**

```text
method evaluasiTransaksi(tipe, total) {
    var diskon = 0;
    if (total >= 1000) {
          diskon = 15;
      } else if (total >= 500) {
          diskon = 10;
      } else {
          diskon = 5;
      }
      switch (tipe) {
          case 1:
              diskon = diskon + 5;
              break;
          case 2:
              diskon = diskon + 10;
              break;
          default:
              diskon = diskon;
              break;
      }
      return diskon;
}
```

**Hasil yang Diharapkan:** VALID (Param=2, Statement=11, Branch=4, CC=5, Nesting=2)

**Output Aktual:**
============================================================
Method               : evaluasiTransaksi(tipe, total)
Jumlah Parameter     : 2 (maks 3)
Jumlah Statement     : 11 (maks 20)
Jumlah Percabangan   : 4
Cyclomatic Complexity: 5 (maks 10)
Max Nesting Depth    : 2 (maks 2)
Status Validasi      : VALID
============================================================

**Status:** PASS

---

### TC-08: Cyclomatic Complexity Melebihi Batas (Invalid)

**Tujuan:** Memastikan validator mendeteksi pelanggaran saat jumlah percabangan = 10 sehingga Cyclomatic Complexity = 11 (> 10).

**Input DSL:**

```text
method kategoriKode(kode) {
    var hasil = 0;
    if (kode == 1) { hasil = 10; }
    if (kode == 2) { hasil = 20; }
    if (kode == 3) { hasil = 30; }
    if (kode == 4) { hasil = 40; }
    if (kode == 5) { hasil = 50; }
    if (kode == 6) { hasil = 60; }
    if (kode == 7) { hasil = 70; }
    if (kode == 8) { hasil = 80; }
    if (kode == 9) { hasil = 90; }
    if (kode == 10) { hasil = 100; }
    return hasil;
}
```

**Hasil yang Diharapkan:** INVALID (Param=1, Statement=22, Branch=10, CC=11, Nesting=1)

**Output Aktual:**
============================================================
Method               : kategoriKode(kode)
Jumlah Parameter     : 1 (maks 3)
Jumlah Statement     : 22 (maks 20)
Jumlah Percabangan   : 10
Cyclomatic Complexity: 11 (maks 10)
Max Nesting Depth    : 1 (maks 2)
Status Validasi      : INVALID
Pelanggaran:
  1. [STATEMENT] Jumlah statement (22) melebihi batas maksimal (20). Saran: Pecah method menjadi beberapa helper method kecil (Extract Method).
  2. [COMPLEXITY] Cyclomatic Complexity (11) melebihi batas maksimal (10). Saran: Sederhanakan percabangan atau gunakan polymorphism/lookup.
============================================================

**Status:** PASS

---

### TC-09: Deep Nesting (Invalid)

**Tujuan:** Memastikan validator mendeteksi pelanggaran kedalaman nesting saat terdapat if bersarang 3 level(>2).

**Input DSL:**

```text
method cekAkses(aktif, admin, superUser) {
    var izin = 0;
    if (aktif == true) {
        if (admin == true) {
            if (superUser == true) {
                izin = 1;
            }
        }
    }
    return izin;
}
```

**Hasil yang Diharapkan:** INVALID (Param=3, Statement=6, Branch=3, CC=4, Nesting=3)

**Output Aktual:**
============================================================
Method               : cekAkses(aktif, admin, superUser)
Jumlah Parameter     : 3 (maks 3)
Jumlah Statement     : 6 (maks 20)
Jumlah Percabangan   : 3
Cyclomatic Complexity: 4 (maks 10)
Max Nesting Depth    : 3 (maks 2)
Status Validasi      : INVALID
Pelanggaran:
  1. [NESTING] Kedalaman nesting (3) melebihi batas maksimal (2). Saran: Gunakan guard clause (early return) untuk mengurangi nesting.
============================================================

**Status:** PASS

---

### TC-10: Pelanggaran Kombinasi (Invalid Semua Aturan)

**Tujuan:** Memastikan validator melaporkan seluruh pelanggaran saat sebuah method melanggar batas parameter, duplikasi parameter, statement, Cyclomatic Complexity, dan nesting sekaligus.

**Input DSL:**

```text
method prosesKompleks(a, b, c, d, a) {
    var r = 0;
    var z = 0;
    if (a > 0) {
        if (b > 0) {
            if (c > 0) {
                r = 1;
            }
        }
    }
    if (d == 1) { r = 2; }
    if (d == 2) { r = 3; }
    if (d == 3) { r = 4; }
    if (d == 4) { r = 5; }
    if (d == 5) { r = 6; }
    if (d == 6) { r = 7; }
    if (d == 7) { r = 8; }
    return r;
}
```

**Hasil yang Diharapkan:** INVALID (Param=5, Duplikat=a, Statement=21, Branch=10, CC=11, Nesting=3)

**Output Aktual:**
============================================================
Method               : prosesKompleks(a, b, c, d, a)
Jumlah Parameter     : 5 (maks 3)
Jumlah Statement     : 21 (maks 20)
Jumlah Percabangan   : 10
Cyclomatic Complexity: 11 (maks 10)
Max Nesting Depth    : 3 (maks 2)
Status Validasi      : INVALID
Pelanggaran:
  1. [PARAM] Jumlah parameter (5) melebihi batas maksimal (3). Saran: Gabungkan parameter terkait ke dalam objek/parameter object (Clean Code).
  2. [SEMANTIC] Terdapat nama parameter duplikat: a. Saran: Gunakan nama parameter yang unik.
  3. [STATEMENT] Jumlah statement (21) melebihi batas maksimal (20). Saran: Pecah method menjadi beberapa helper method kecil (Extract Method).
  4. [COMPLEXITY] Cyclomatic Complexity (11) melebihi batas maksimal (10). Saran: Sederhanakan percabangan atau gunakan polymorphism/lookup.
  5. [NESTING] Kedalaman nesting (3) melebihi batas maksimal (2). Saran: Gunakan guard clause (early return) untuk mengurangi nesting.
============================================================

**Status:** PASS

---

### TC-11: Campuran Multi-Method (1 Valid, 1 Invalid)

**Tujuan:** Memastikan input dengan beberapa method sekaligus divalidasi satu per satu sesuai metrik masing-masing.

**Input DSL:**

```text
method tambah(a, b) {
    var hasil = a + b;
    return hasil;
}

method cekBerlebih(a, b, c, d) {
    var x = a + b;
    return x;
}
```

**Hasil yang Diharapkan:** tambah = VALID, cekBerlebih = INVALID (Param=4 > 3)

**Output Aktual:**
============================================================
Method               : tambah(a, b)
Jumlah Parameter     : 2 (maks 3)
Jumlah Statement     : 2 (maks 20)
Jumlah Percabangan   : 0
Cyclomatic Complexity: 1 (maks 10)
Max Nesting Depth    : 0 (maks 2)
Status Validasi      : VALID
============================================================
============================================================
Method               : cekBerlebih(a, b, c, d)
Jumlah Parameter     : 4 (maks 3)
Jumlah Statement     : 2 (maks 20)
Jumlah Percabangan   : 0
Cyclomatic Complexity: 1 (maks 10)
Max Nesting Depth    : 0 (maks 2)
Status Validasi      : INVALID
Pelanggaran:
  1. [PARAM] Jumlah parameter (4) melebihi batas maksimal (3). Saran: Gabungkan parameter terkait ke dalam objek/parameter object (Clean Code).
============================================================

**Status:** PASS

---
## 3. Kesimpulan Pengujian

Berdasarkan sebelas test case yang telah dijalankan, seluruh pengujian berhasil memperoleh hasil sesuai dengan skenario yang diharapkan. Sistem mampu memproses method yang valid, mengenali kondisi batas maksimum parameter dan statement, mendeteksi parameter duplikat, mengidentifikasi jumlah statement yang berlebihan, serta menampilkan kesalahan sintaks beserta lokasi kesalahannya. Selain itu, validator juga berhasil menghitung jumlah percabangan, *Cyclomatic Complexity*, dan kedalaman *nesting*, mendeteksi pelanggaran batas kompleksitas maupun *nesting* bersarang, melaporkan pelanggaran kombinasi seluruh aturan sekaligus, serta memproses beberapa method dalam satu input dengan status validasi masing-masing. Dengan demikian, seluruh rangkaian pengujian memperoleh hasil **11 dari 11 test case PASS**.

Dengan demikian, seluruh pengujian C10 memperoleh hasil **6 dari 6 test case PASS**.