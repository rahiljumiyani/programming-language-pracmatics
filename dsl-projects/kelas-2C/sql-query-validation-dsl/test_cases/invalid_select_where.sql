-- TC11: SELECT tanpa daftar kolom
SELECT FROM mahasiswa;

-- TC12: SELECT tanpa FROM
SELECT nama;

-- TC13: WHERE tanpa kondisi
SELECT nama FROM mahasiswa
WHERE;

-- TC14: Operator perbandingan tidak valid
SELECT nama FROM mahasiswa
WHERE umur === 18;

-- TC15: Query tanpa nama tabel
SELECT nama FROM;

-- TC16: Query tanpa terminator
SELECT nama FROM mahasiswa

-- TC17: Kondisi WHERE tidak lengkap
SELECT nama FROM mahasiswa
WHERE umur >=;

-- TC18: Kolom tanpa nama
SELECT , umur FROM mahasiswa;
