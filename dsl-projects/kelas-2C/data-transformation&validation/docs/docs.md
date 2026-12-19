# Dokumentasi Rancangan dan Pengembangan DataRapi

## Keputusan rancangan
- **Kata kunci seperti kalimat** (`VALIDATE umur BETWEEN 17 AND 60`) agar mudah dibaca bukan programmer.
- **Dua kelompok perintah**: `TRANSFORM` mengubah data, `VALIDATE` hanya memeriksa.
- **Empat operasi saja** supaya ruang lingkup versi awal tetap kecil dan bisa diuji.

## Alur kerja

```mermaid
flowchart LR
    A[aturan.dsl] --> B[Parser Lark]
    B --> C[Semantic analysis]
    C --> D[Eksekusi per baris]
    E[data.csv] --> D
    D --> F[LOLOS / DITOLAK]
```

Jika ada syntax error atau semantic error, program berhenti sebelum data diproses.

## Hal yang perlu diperhatikan
- Perintah dijalankan sesuai urutan penulisan, jadi letakkan `TRANSFORM` sebelum `VALIDATE` pada kolom yang sama.
- Nilai umur yang bukan bilangan bulat dianggap tidak valid.
- Data yang ditolak tetap ditampilkan beserta alasannya.

## Tahapan pengembangan
1. Menentukan studi kasus data pendaftaran mahasiswa.
2. Merancang perintah dan grammar.
3. Membuat semantic analysis dan eksekusi.
4. Menguji kasus valid dan tidak valid.

## Rencana pengembangan
- Kolom dan tipenya bisa didefinisikan lewat DSL.
- Validasi email yang lebih lengkap.
- Menyimpan hasil yang sudah dirapikan ke CSV baru.
