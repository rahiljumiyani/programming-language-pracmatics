-- TC01: SELECT satu kolom
SELECT nama FROM mahasiswa;

-- TC02: SELECT beberapa kolom
SELECT nama, umur FROM mahasiswa;

-- TC03: SELECT seluruh kolom
SELECT * FROM mahasiswa;

-- TC04: WHERE dengan operator sama dengan
SELECT nama FROM mahasiswa
WHERE jurusan = 'Informatika';

-- TC05: WHERE dengan operator perbandingan
SELECT nama FROM mahasiswa
WHERE umur >= 18;

-- TC06: WHERE menggunakan AND
SELECT nama FROM mahasiswa
WHERE umur > 18 AND jurusan = 'Informatika';

-- TC07: WHERE menggunakan OR
SELECT nama FROM mahasiswa
WHERE umur < 18 OR umur > 25;

-- TC08: WHERE menggunakan NOT
SELECT nama FROM mahasiswa
WHERE NOT umur = 18;

-- TC09: WHERE menggunakan IS NULL
SELECT nama FROM mahasiswa
WHERE jurusan IS NULL;

-- TC10: WHERE menggunakan tanda kurung
SELECT nama FROM mahasiswa
WHERE (umur > 18 AND jurusan = 'Informatika');
