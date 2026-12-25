# Contoh file DSL dengan kesalahan semantik
preset pep8

rule variable {
    min_length: 10
    max_length: 5
    exclude: ["l"]
}

rule function {
    suffix: "Service"
}

rule variable {
    style: snake_case
}
