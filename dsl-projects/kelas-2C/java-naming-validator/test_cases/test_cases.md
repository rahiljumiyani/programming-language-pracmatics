# Rencana Pengujian dan Verifikasi Parsing Minggu 1 - Java Naming Convention DSL

- **Folder Proyek:** `dsl-projects/kelas-2C/java-naming-validator/`
- **Acuan Rancangan:** [docs/rancangan-dsl.md](../docs/rancangan-dsl.md)
- **Status Eksekusi:** **Direncanakan — belum dieksekusi pada main.py, Tahap Evaluasi Kemajuan Minggu 1**

Dokumen ini memuat dua bagian utama: hasil verifikasi kompilasi dan parsing sintaksis `grammar.lark` pada Minggu 1 terhadap berkas contoh `test_cases/contoh_draf.dsl`, serta matriks skenario pengujian terencana untuk implementasi validator penuh pada Minggu 2 dan Minggu 3.

---

## 1. Verifikasi Parsing Sintaksis Minggu 1 - Aktual

Pada Minggu 1, verifikasi dilakukan secara langsung menggunakan Python `3.10.6` dan Lark `1.3.1` dengan parser `LALR(1)`.

### 1.1 Eksekusi `main.py`

Perintah:
```powershell
python dsl-projects/kelas-2C/java-naming-validator/main.py
```

Output aktual:
```text
Status Minggu 1: grammar.lark berhasil dimuat dengan parser LALR(1).
Tahap analisis semantik dan validasi aturan penamaan dijadwalkan pada Minggu 2.
```

### 1.2 Verifikasi Parse Tree terhadap `test_cases/contoh_draf.dsl`

Perintah:
```powershell
python -c "from pathlib import Path; from lark import Lark; p = Lark.open('dsl-projects/kelas-2C/java-naming-validator/grammar.lark', parser='lalr'); t = p.parse(Path('dsl-projects/kelas-2C/java-naming-validator/test_cases/contoh_draf.dsl').read_text(encoding='utf-8')); print(t.pretty())"
```

Output `tree.pretty()` aktual:
```text
start
  statement
    policy_block
      GoogleJavaStandard
      rule_block
        class
        directive
          case_directive	UpperCamelCase
        directive
          length_directive
            2
            64
        directive
          forbid_char_directive
            string_list
              "$"
              "_"
        directive
          strict_acronym_directive	true
      rule_block
        method
        directive
          case_directive	lowerCamelCase
        directive
          length_directive
            2
            64
        directive
          forbid_char_directive
            string_list
              "$"
              "_"
        directive
          strict_acronym_directive	true
      rule_block
        variable
        directive
          case_directive	lowerCamelCase
        directive
          length_directive
            2
            48
        directive
          forbid_char_directive
            string_list	"$"
        directive
          forbid_prefix_directive
            string_list
              "_"
              "$"
        directive
          allow_single_char_directive
            string_list
              "i"
              "j"
              "k"
              "x"
              "y"
        directive
          strict_acronym_directive	true
      rule_block
        constant
        directive
          case_directive	UPPER_SNAKE_CASE
        directive
          length_directive
            2
            64
        directive
          forbid_char_directive
            string_list	"$"
        directive
          require_modifier_directive
            modifier_list
              static
              final
  statement
    validate_block
      GoogleJavaStandard
      member_decl
        modifiers	public
        member_body
          class_decl
            OrderService
            member_decl
              modifiers
                public
                static
                final
              member_body
                constant_decl
                  type_spec
                    qualified_name	int
                  MAX_RETRY_COUNT
            member_decl
              modifiers	private
              member_body
                variable_decl
                  type_spec
                    qualified_name	List
                    generic_args
                      type_spec
                        qualified_name	Order
                  pendingOrders
            member_decl
              modifiers	private
              member_body
                variable_decl
                  type_spec
                    qualified_name	String
                    array_dim
                  activeRegions
            member_decl
              modifiers	public
              member_body
                method_decl
                  type_spec
                    qualified_name	void
                  processOrder
                  param_list
                    param_decl
                      type_spec
                        qualified_name	int
                      orderId
                    param_decl
                      type_spec
                        qualified_name	String
                      customerName
                  local_decl
                    modifiers
                    local_body
                      variable_decl
                        type_spec
                          qualified_name	int
                        i
                  local_decl
                    modifiers	final
                    local_body
                      variable_decl
                        type_spec
                          qualified_name	String
                        orderStatus
```

---

## 2. Matriks Skenario Pengujian Terencana - Minggu 2 dan Minggu 3

Seluruh skenario validasi semantik pada tabel berikut berstatus **Direncanakan — belum dieksekusi pada main.py, Tahap Evaluasi Kemajuan Minggu 1**.

| ID | Kategori | Skenario Input | Aturan Diuji | Ekspektasi Hasil | Status |
|---|---|---|---|---|---|
| `TC-01` | Valid | Policy lengkap `GoogleJavaStandard` dan deklarasi `OrderService` sesuai `contoh_draf.dsl` mencakup `class`, `method`, `variable`, `param`, variabel lokal `i`, dan `constant` `static final` | `PS01`-`PS05`, `JN01`-`JN10` | `VALID` tanpa pelanggaran | Direncanakan - Parsing sintaksis lolos Minggu 1 |
| `TC-02` | Invalid - Class | Nama class `order_service` dan `orderService` yang melanggar `UpperCamelCase` serta `Order$Service` | `JN02`, `JN03` | `INVALID` dengan diagnostik `JN03` dan `JN02` | Direncanakan |
| `TC-03` | Invalid - Method | Nama method `ProcessOrder`, `calculate_total`, dan `getURL` saat `strict_acronym true` | `JN04`, `JN09` | `INVALID` dengan diagnostik `JN04` dan `JN09` | Direncanakan |
| `TC-04` | Invalid - Variable | Field `_orderCount`, parameter `$price`, variabel lokal `TotalPrice`, dan variabel satu karakter `z` di luar daftar `allow_single_char` | `JN02`, `JN05`, `JN08` | `INVALID` dengan diagnostik `JN02`, `JN05`, dan `JN08` | Direncanakan |
| `TC-05` | Invalid - Constant | Konstanta `maxRetryCount` yang melanggar `UPPER_SNAKE_CASE` dan konstanta `public int TIMEOUT_MS` yang tidak memiliki `static final` | `JN06`, `JN07` | `INVALID` dengan diagnostik `JN06` dan `JN07` | Direncanakan |
| `TC-06` | Invalid - Keyword & Scope | Deklarasi `private variable int return;`, `private variable String package;`, serta duplikasi nama field `pendingOrders` dan parameter-lokal `orderId` | `JN01`, `JN10` | `INVALID` dengan diagnostik `JN01` dan `JN10` | Direncanakan |
| `TC-07` | Invalid - Akronim | Class `XMLHttpRequest` dan variable `htmlDOMParser` saat `strict_acronym true` | `JN09` | `INVALID` dengan diagnostik `JN09` | Direncanakan |
| `TC-08` | Invalid - Policy `PS01` & `PS02` | Duplikasi blok `rule for class` dalam satu policy dan direktif `length 64 .. 2;` serta `length 0 .. 10;` | `PS01`, `PS02` | `POLICY ERROR` dengan kode `PS01` dan `PS02` | Direncanakan |
| `TC-09` | Invalid - Policy `PS03`, `PS04`, `PS05` | `validate using UnknownPolicy`, duplikasi direktif `case`, konflik `allow_single_char "_"` dengan `forbid_char "_"`, dan `require_modifier public, private;` | `PS03`, `PS04`, `PS05` | `POLICY ERROR` dengan kode `PS03`, `PS04`, dan `PS05` | Direncanakan |
| `TC-10` | Invalid - Sintaks DSL | Blok `policy` tanpa tanda titik koma `;` pada akhir direktif `case UpperCamelCase` atau kurung kurawal `{` tidak ditutup | Parser `LALR(1)` | `SYNTAX ERROR` dari Lark dengan posisi baris dan kolom | Direncanakan |
