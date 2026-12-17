
# TEMPLATE PROYEK DOMAIN-SPECIFIC LANGUAGE (DSL)

## 1. Identitas Proyek
- Nama DSL: PyDepSpec (Python Dependency Specification Language)
- Nama Kelompok: 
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
Jelaskan karakteristik, pengguna, dan ruang lingkup DSL.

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
Cantumkan seluruh sumber yang digunakan.


## Panduan Proyek DSL

1. [Buka Template Proyek DSL](templates/README.md)
2. [Buka Dokumentasi Perkuliahan](docs/README.md)
3. [Buka Folder Pengumpulan Proyek](dsl-projects/)

