# Test Cases dan Hasil Pengujian

Seluruh kasus dijalankan otomatis dengan `python test_cases/run_tests.py` (Python 3 + Lark). Tabel di bawah adalah keluaran asli program.

Keterangan hasil: `VALID` = sesuai PEP 8; `INVALID` = melanggar PEP 8 (semantic); `SEMANTIC ERROR` = duplikasi di Symbol Table; `LEXICAL ERROR` / `SYNTAX ERROR` = gagal pada tahap parsing.

## Hasil Pengujian
| ID | Input | Jenis | Diharapkan | Hasil Aktual | Status |
|---|---|---|---|---|---|
| TC-01 | `class UserAccount;` | Valid: class PascalCase | VALID | VALID | Lulus |
| TC-02 | `method calculate_total;` | Valid: method snake_case | VALID | VALID | Lulus |
| TC-03 | `method _internal_sync;` | Valid: private method | VALID | VALID | Lulus |
| TC-04 | `method __str__;` | Valid: dunder method | VALID | VALID | Lulus |
| TC-05 | `variable order_count;` | Valid: variable snake_case | VALID | VALID | Lulus |
| TC-06 | `constant MAX_RETRY;` | Valid: constant UPPER_SNAKE_CASE | VALID | VALID | Lulus |
| TC-07 | `class Order { variable item_id; method save; constant TAX_RATE; }` | Valid: blok class dengan scope | VALID | VALID | Lulus |
| TC-08 | `class Empty { }` | Valid: blok class kosong | VALID | VALID | Lulus |
| TC-09 | `variable user@name;` | Lexical error: karakter ilegal | LEXICAL ERROR | LEXICAL ERROR | Lulus |
| TC-10 | `class 123Account;` | Lexical error: diawali angka | LEXICAL ERROR | LEXICAL ERROR | Lulus |
| TC-11 | `variable total_price` | Syntax error: titik koma hilang | SYNTAX ERROR | SYNTAX ERROR | Lulus |
| TC-12 | `function hitung_luas;` | Syntax error: kategori tidak dikenal | SYNTAX ERROR | SYNTAX ERROR | Lulus |
| TC-13 | `class Order { method save;` | Syntax error: kurung } tidak ditutup | SYNTAX ERROR | SYNTAX ERROR | Lulus |
| TC-14 | `class Order { class Inner; }` | Syntax error: class bersarang tidak didukung | SYNTAX ERROR | SYNTAX ERROR | Lulus |
| TC-15 | `class user_account;` | Semantic: class bukan PascalCase | INVALID | INVALID | Lulus |
| TC-16 | `class User_Account;` | Semantic: class memakai underscore | INVALID | INVALID | Lulus |
| TC-17 | `method GetUserData;` | Semantic: method bukan snake_case | INVALID | INVALID | Lulus |
| TC-18 | `variable totalPrice;` | Semantic: variable camelCase | INVALID | INVALID | Lulus |
| TC-19 | `constant api_secret;` | Semantic: constant huruf kecil | INVALID | INVALID | Lulus |
| TC-20 | `constant Max_Retry;` | Semantic: constant campuran | INVALID | INVALID | Lulus |
| TC-21 | `variable O;` | Semantic: karakter terlarang 'O' | INVALID | INVALID | Lulus |
| TC-22 | `variable l;` | Semantic: karakter terlarang 'l' | INVALID | INVALID | Lulus |
| TC-23 | `variable x;\nvariable x;` | Semantic: duplikasi di scope sama | SEMANTIC ERROR | SEMANTIC ERROR | Lulus |
| TC-24 | `variable x;\nclass A { variable x; }` | Valid: nama sama beda scope | VALID | VALID | Lulus |
| TC-25 | `# komentar\nvariable ok_name; # komentar akhir` | Valid: komentar diabaikan | VALID | VALID | Lulus |
| TC-26 | `classFoo;` | Syntax error: keyword menempel | SYNTAX ERROR | SYNTAX ERROR | Lulus |
| TC-27 | `variablex;` | Syntax error: keyword menempel | SYNTAX ERROR | SYNTAX ERROR | Lulus |
| TC-28 | `class _Private;` | Valid: class internal | VALID | VALID | Lulus |
| TC-29 | `constant _MAX;` | Valid: constant internal | VALID | VALID | Lulus |
| TC-30 | `variable a;\nmethod a;` | Semantic: nama sama beda kategori | SEMANTIC ERROR | SEMANTIC ERROR | Lulus |

Total: 30 kasus, 30 lulus, 0 gagal.

## Contoh Keluaran Galat
Lexical error (`variable user@name;`):
```
[LEXICAL ERROR] Baris 2, Kolom 14: karakter tidak dikenali '@'.
variable user@name;
             ^
```
Syntax error (`variable total_price` tanpa titik koma):
```
[SYNTAX ERROR] Baris 1, Kolom 10: token akhir file tidak diharapkan. Diharapkan: SEMICOLON.
```
