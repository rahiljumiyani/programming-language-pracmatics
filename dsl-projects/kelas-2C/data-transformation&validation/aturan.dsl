# Aturan data pendaftaran mahasiswa
TRANSFORM nama TRIM
TRANSFORM nama TITLECASE
VALIDATE umur BETWEEN 17 AND 60
VALIDATE email CONTAINS "@"
