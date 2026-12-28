# Rancangan DSL: Python Naming Convention Validator (PyNameDSL)

## 1. Standar Acuan
**PEP 8 – Style Guide for Python Code**, bagian *Naming Conventions* (https://peps.python.org/pep-0008/).

- **Ruang lingkup yang dipakai:** penamaan class, method, variable, dan constant, serta larangan nama karakter tunggal `l`, `O`, `I`.
- **Di luar ruang lingkup:** nama module/package, argumen fungsi, exception, type variable, dan aturan format kode non-penamaan (indentasi, panjang baris).
- **Alasan pemilihan:** (1) standar de facto komunitas Python dan dasar linter populer; (2) aturan eksplisit dan mekanis sehingga dapat diformalkan ke grammar dan regex; (3) memiliki empat kategori jelas yang membuat pemisahan fase compiler (lexical, syntax, semantic) mudah didemonstrasikan.

## 2. Pemetaan PEP 8 → Grammar → Rules

| Ketentuan PEP 8 | Grammar (`grammar.lark`) | Rule semantik (`main.py`) | Regex |
|---|---|---|---|
| Class: CapWords | `CLASS_KW IDENTIFIER` (global) / `class_block` | `RULES["class"]` | `^_?[A-Z][a-zA-Z0-9]*$` |
| Method: lowercase_with_underscores | `METHOD_KW IDENTIFIER` (global) / `member_decl` | `RULES["method"]` | `^(_?[a-z][a-z0-9_]*\|__[a-z][a-z0-9_]*__)$` |
| Non-public: awalan `_` | idem | bagian `_?` pada regex method dan variable | |
| Magic method: `__nama__` | idem | alternatif `__[a-z][a-z0-9_]*__` pada method | |
| Variable: lowercase_with_underscores | `VARIABLE_KW IDENTIFIER` / `member_decl` | `RULES["variable"]` | `^_?[a-z][a-z0-9_]*$` |
| Constant: UPPER_CASE_WITH_UNDERSCORES | `CONSTANT_KW IDENTIFIER` / `member_decl` | `RULES["constant"]` | `^_?[A-Z][A-Z0-9_]*$` |
| Hindari `l`, `O`, `I` | `IDENTIFIER` menerima nama 1 huruf | `FORBIDDEN_SINGLE_CHARS` | |
| (turunan) tidak boleh ada nama ganda | struktur scope (`class_block`) | Symbol Table `(scope, name)` | |

## 3. Arsitektur Pemrosesan
```
Skrip DSL
  -> Lark Lexer + LALR(1) Parser   (Lexical Error / Syntax Error)
  -> Parse Tree
  -> DSLTransformer                (AST: DeclNode, ClassBlockNode)
  -> Pep8SemanticAnalyzer          (Symbol Table + aturan PEP 8)
  -> Laporan: VALID / INVALID / SEMANTIC ERROR
```

## 4. Penjelasan Aturan Produksi
- `start: statement+`: skrip wajib memuat minimal satu pernyataan.
- `statement: class_block | simple_decl ";"`: pernyataan berupa blok class (tanpa `;` penutup) atau deklarasi tunggal yang wajib diakhiri `;`.
- `class_block: CLASS_KW IDENTIFIER "{" member_decl* "}"`: membuat scope `class:<Nama>` berisi nol atau lebih anggota.
- `member_decl`: anggota blok hanya boleh `method`, `variable`, atau `constant` (class bersarang tidak didukung).
- `simple_decl`: deklarasi di scope global untuk keempat kategori.
- Terminal: keyword (`class`, `method`, `variable`, `constant`), `IDENTIFIER` `/[a-zA-Z_][a-zA-Z0-9_]*/`, komentar `#...` dan whitespace diabaikan.

## 5. Mengapa Validasi Nama di Semantic Analysis?
Secara sintaksis `class user_account;` dan `class UserAccount;` sama-sama berbentuk `KEYWORD IDENTIFIER ;`. Hanya dengan mengetahui kategori deklarasi (konteks) kita bisa menilai apakah ejaan nama benar. Itu tugas semantic analysis, bukan parser.

## 6. Klasifikasi Galat
| Jenis | Contoh | Tahap |
|---|---|---|
| Lexical Error | `variable user@name;` | Lexer |
| Syntax Error | `variable total_price` (tanpa `;`), `function f;` | Parser |
| Semantic Error / Invalid | `class user_account;`, deklarasi ganda | Semantic Analyzer |

## 7. Keputusan Rancangan dan Batasan
- Nama sama pada scope berbeda diperbolehkan (`variable x;` global dan di dalam class).
- Nama yang sama pada scope yang sama dianggap duplikasi, walaupun kategorinya berbeda.
- Class bersarang dan inheritance sengaja dikeluarkan dari ruang lingkup agar grammar tetap sederhana dan bebas konflik.
