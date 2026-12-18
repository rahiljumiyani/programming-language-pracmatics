# Test Cases SELECT dan WHERE

## A. Query Valid

| ID | Pengujian | Hasil |
|---|---|---|
| TC01 | SELECT satu kolom | Valid |
| TC02 | SELECT beberapa kolom | Valid |
| TC03 | SELECT seluruh kolom | Valid |
| TC04 | WHERE operator sama dengan | Valid |
| TC05 | WHERE operator perbandingan | Valid |
| TC06 | WHERE menggunakan AND | Valid |
| TC07 | WHERE menggunakan OR | Valid |
| TC08 | WHERE menggunakan NOT | Valid |
| TC09 | WHERE menggunakan IS NULL | Valid |
| TC10 | WHERE menggunakan tanda kurung | Valid |

## B. Query Tidak Valid

| ID | Pengujian | Hasil |
|---|---|---|
| TC11 | SELECT tanpa daftar kolom | Invalid |
| TC12 | SELECT tanpa FROM | Invalid |
| TC13 | WHERE tanpa kondisi | Invalid |
| TC14 | Operator perbandingan tidak valid | Invalid |
| TC15 | FROM tanpa nama tabel | Invalid |
| TC16 | Query tanpa terminator | Invalid |
| TC17 | Kondisi WHERE tidak lengkap | Invalid |
| TC18 | Kolom tanpa nama | Invalid |

## C. Tujuan Pengujian

Pengujian dilakukan untuk memastikan grammar
SELECT dan WHERE mampu mengenali query yang
sesuai dengan aturan sintaks DSL serta menolak
query yang memiliki kesalahan sintaks.

## D. Kriteria Keberhasilan

1. Seluruh query valid berhasil diproses parser.
2. Seluruh query tidak valid ditolak parser.
3. Kesalahan sintaks dapat diidentifikasi.
4. Hasil pengujian didokumentasikan.
