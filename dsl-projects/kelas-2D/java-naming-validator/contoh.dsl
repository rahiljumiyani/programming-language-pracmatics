# Aturan penamaan Java (R01-R15)
pattern UpperCamelCase = /^[A-Z][a-zA-Z0-9]*$/
pattern lowerCamelCase = /^[a-z][a-zA-Z0-9]*$/
pattern UPPER_SNAKE_CASE = /^[A-Z][A-Z0-9]*(_[A-Z0-9]+)*$/
pattern lowercase = /^[a-z][a-z0-9]*$/
pattern TypeVariable = /^([A-Z][0-9]?|[A-Z][a-zA-Z0-9]*T)$/

rule R01 for package {
    match lowercase
    severity error
    message "Segmen package harus huruf kecil dan angka"
}

rule R02 for class {
    match UpperCamelCase
    severity error
    message "Class harus UpperCamelCase"
}

rule R03 for interface {
    match UpperCamelCase
    severity error
    message "Interface harus UpperCamelCase"
}

rule R04 for enum {
    match UpperCamelCase
    severity error
    message "Enum harus UpperCamelCase"
}

rule R05 for method {
    match lowerCamelCase
    severity error
    message "Method harus lowerCamelCase"
}

rule R06 for constant {
    match UPPER_SNAKE_CASE
    severity error
    message "Konstanta harus UPPER_SNAKE_CASE"
}

rule R07 for enum_constant {
    match UPPER_SNAKE_CASE
    severity error
    message "Enum constant harus UPPER_SNAKE_CASE"
}

rule R08 for field {
    match lowerCamelCase
    severity error
    message "Field harus lowerCamelCase"
}

rule R09 for parameter {
    match lowerCamelCase
    severity error
    message "Parameter harus lowerCamelCase"
}

rule R10 for local_variable {
    match lowerCamelCase
    severity error
    message "Variabel lokal harus lowerCamelCase"
}

rule R11 for type_variable {
    match TypeVariable
    severity error
    message "Type variable tidak sesuai pola"
}

rule R12 for identifier {
    forbid /^[_$]|[_$]$|^s_|^m[A-Z]/
    severity error
    message "Prefix atau suffix khusus tidak boleh dipakai"
}

rule R13 for identifier {
    match /^[A-Za-z0-9_]+$/
    severity error
    message "Hanya huruf dan angka ASCII"
}

rule R14 for field, parameter, local_variable {
    min_length 2
    allow "i", "j", "k", "m", "n", "c", "d", "e"
    severity warning
    message "Hindari nama satu huruf"
}

rule R15 for constructor {
    same_as class
    severity error
    message "Nama constructor harus sama dengan nama class"
}