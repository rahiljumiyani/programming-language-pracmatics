# Aturan NAPY CONPY berbasis preset PEP 8 dengan kustomisasi proyek
preset pep8

rule class {
    style: CapWords
    min_length: 2
}

rule method {
    style: snake_case
    allow_leading_underscore: true
    allow_dunder: true
}

rule variable {
    style: snake_case
    min_length: 2
    max_length: 30
    exclude: ["i", "j", "k"]
    forbid: ["l", "O", "I"]
    message: "Nama variabel harus menggunakan snake_case sesuai standar proyek."
}

rule constant {
    style: UPPER_SNAKE_CASE
}
