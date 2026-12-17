# Test Cases PyDepSpec

Dokumen ini berisi skenario pengujian untuk memastikan setiap komponen PyDepSpec berjalan sesuai fungsinya, mulai dari pembacaan konfigurasi hingga menghasilkan dependency graph dalam format JSON dan HTML.

## 1. Grammar dan Parser

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| PAR-01 | Konfigurasi valid | File `.pds` menggunakan sintaks PyDepSpec yang sesuai. | Konfigurasi berhasil diparsing. |
| PAR-02 | Konfigurasi tanpa blok `project` | Blok `project` tidak dituliskan. | Parser menampilkan kesalahan sintaks. |
| PAR-03 | Kesalahan penulisan atribut | Nama atribut ditulis dengan sintaks yang tidak dikenali. | Parser menampilkan informasi kesalahan. |
| PAR-04 | Tanda kurung atau kurawal tidak lengkap | Salah satu penutup struktur konfigurasi dihilangkan. | Parser mendeteksi kesalahan sintaks. |
| PAR-05 | Nilai konfigurasi dengan tipe tidak sesuai sintaks | Nilai atribut ditulis menggunakan bentuk yang tidak diperbolehkan grammar. | Parser menolak konfigurasi tersebut. |

## 2. Semantic Analysis

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| SEM-01 | Validasi konfigurasi lengkap | Seluruh atribut wajib memiliki nilai yang sesuai. | Konfigurasi lolos validasi semantik. |
| SEM-02 | Atribut wajib tidak tersedia | Salah satu atribut wajib tidak dicantumkan. | Sistem menampilkan pesan kesalahan yang sesuai. |
| SEM-03 | Direktori `root` tidak ditemukan | Path `root` mengarah ke direktori yang tidak tersedia. | Sistem menolak konfigurasi dan memberikan informasi kesalahan. |
| SEM-04 | Validasi path output | Path output JSON atau graph tidak memenuhi aturan yang ditetapkan. | Sistem menampilkan kesalahan validasi path output. |

## 3. File Scanner

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| SCN-01 | Memindai file Python pada root | Direktori root memiliki file `.py` secara langsung. | File Python berhasil ditemukan. |
| SCN-02 | Memindai subdirektori | File Python berada di dalam beberapa tingkat subdirektori. | File Python di dalam subdirektori berhasil ditemukan. |
| SCN-03 | Menerapkan pola `include` | Konfigurasi hanya menyertakan pola file tertentu. | Hanya file yang sesuai pola yang diproses. |
| SCN-04 | Menerapkan pola `exclude` | Terdapat file atau direktori yang sesuai pola pengecualian. | File atau direktori yang dikecualikan tidak ikut diproses. |

## 4. Tree-sitter dan Ekstraksi Import

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| TS-01 | Ekstraksi `import` | Source code berisi `import utils`. | Import `utils` berhasil dideteksi. |
| TS-02 | Ekstraksi `from ... import ...` | Source code berisi `from services import user`. | Import dari `services` berhasil dideteksi. |
| TS-03 | Import dalam komentar atau string | Source code memiliki teks `import` di komentar atau string. | Teks tersebut tidak dianggap sebagai import. |
| TS-04 | Import multiline | Source code menggunakan penulisan import dalam beberapa baris. | Import tetap berhasil diekstraksi. |

## 5. Dependency Resolver

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| RES-01 | Resolusi absolute import | File menggunakan `import utils` dan `utils.py` tersedia di proyek. | Import berhasil dihubungkan ke file lokal yang sesuai. |
| RES-02 | Resolusi `from ... import ...` | File menggunakan `from services import user` dan modul tersedia. | Dependency berhasil ditemukan. |
| RES-03 | Resolusi relative import satu tingkat | File menggunakan `from . import helper`. | Resolver dapat menentukan modul relatif yang dituju. |
| RES-04 | Resolusi relative import bertingkat | File menggunakan `from ..package import module`. | Resolver dapat menentukan modul berdasarkan struktur package. |
| RES-05 | Modul eksternal atau standard library | Source code mengimpor modul yang bukan bagian dari proyek. | Modul tersebut tidak keliru dianggap sebagai file dependency internal. |

## 6. Dependency Graph Builder

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| GRF-01 | Membentuk graph sederhana | Beberapa file memiliki hubungan dependency. | Graph menampilkan hubungan antarfile dengan benar. |
| GRF-02 | File tanpa dependency | Terdapat file Python yang tidak mengimpor modul lokal lain. | File tetap tercatat dengan daftar dependency kosong. |
| GRF-03 | Dependency duplikat | Satu file mengimpor modul yang sama lebih dari satu kali. | Dependency tidak dicatat sebagai relasi duplikat. |

## 7. JSON Exporter

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| EXP-01 | Ekspor dependency graph | Graph yang telah dibentuk diekspor ke JSON. | File JSON berhasil dibuat dengan struktur sesuai format yang disepakati. |
| EXP-02 | Ekspor ke direktori output | Path output berada pada direktori yang belum tersedia. | Sistem menangani direktori output sesuai aturan implementasi dan menghasilkan file JSON pada lokasi yang ditentukan. |

## 8. Graphviz dan HTML

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| VIS-01 | Visualisasi graph sederhana | Graph memiliki beberapa file dan hubungan dependency. | Visualisasi menampilkan node dan hubungan antarfile dengan benar. |
| VIS-02 | Visualisasi graph tanpa dependency | Graph berisi file tanpa hubungan dependency. | Sistem tetap dapat menghasilkan visualisasi tanpa mengalami kegagalan. |
| VIS-03 | Ekspor visualisasi HTML | Hasil graph diekspor ke lokasi `output.graph`. | File HTML berhasil dibuat dan menampilkan visualisasi dependency graph. |

## 9. Integrasi Aplikasi

| ID | Skenario | Input/Kondisi | Hasil yang Diharapkan |
|---|---|---|---|
| INT-01 | Menjalankan seluruh alur analisis | Aplikasi dijalankan menggunakan file konfigurasi `.pds` yang valid. | Parser, semantic analysis, scanner, ekstraksi import, resolver, graph builder, dan exporter berjalan sesuai alur. |
| INT-02 | Menangani konfigurasi tidak valid | Aplikasi dijalankan menggunakan konfigurasi yang memiliki kesalahan. | Proses dihentikan pada tahap yang sesuai dan sistem menampilkan pesan kesalahan. |

---

## Catatan

Hasil yang diharapkan pada dokumen ini merupakan target pengujian berdasarkan spesifikasi dan pembagian komponen proyek. Detail validasi, format JSON, serta perilaku output perlu disesuaikan dengan aturan dan implementasi PyDepSpec yang telah disepakati.