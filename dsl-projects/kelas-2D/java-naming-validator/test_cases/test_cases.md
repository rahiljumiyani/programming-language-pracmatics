# Test Cases - Java Naming Validator

_(PIC: Muhamad Akmal Rizqillah untuk test sintaks DSL; Muhammad Iqbal untuk test semantic. Setiap kasus mencantumkan ID aturan R01-R15 yang diuji.)_

## A. Test sintaks DSL

| No | Input DSL | Valid? | Ekspektasi | Hasil |
|---|---|---|---|---|
| V1 | `rule R02 for class { match /^[A-Z][a-zA-Z0-9]*$/ severity error message "x" }` | Ya | Berhasil di-parse | Berhasil di-parse |
| V2 | `rule R14 for field, parameter { min_length 2 allow "i", "j" severity warning message "x" }` | Ya | Berhasil di-parse | Berhasil di-parse |
| V3 | `rule R15 for constructor { same_as class severity error message "x" }` | Ya | Berhasil di-parse | Berhasil di-parse |
| I1 | `rule R02 for class { match /^A$/ message "x" }` | Tidak | Ditolak parser | UnexpectedToken |
| I2 | `rule R02 for module { match /^A$/ severity error message "x" }` | Tidak | Ditolak parser | UnexpectedToken |
| I3 | `rule R02 for class { match /^A$ severity error message "x" }` | Tidak | Ditolak parser | UnexpectedCharacters |

## B. Test semantic (validasi penamaan)

| No | Kode Java | Aturan | Ekspektasi | Hasil |
|---|---|---|---|---|
