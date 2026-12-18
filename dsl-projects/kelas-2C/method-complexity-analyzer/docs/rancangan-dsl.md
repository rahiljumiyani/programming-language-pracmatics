Rancangan Domain-Specific Language (DSL)

Method Complexity Analyzer

**1. Latar Belakang**

Dalam pengembangan perangkat lunak, sebuah method dapat memiliki struktur dan tingkat kompleksitas yang berbeda-beda. Method dengan jumlah parameter yang terlalu banyak, statement yang berlebihan, maupun struktur kode yang sulit dipahami dapat menyulitkan proses pemeliharaan dan pengembangan perangkat lunak. Pemeriksaan kompleksitas method secara manual juga membutuhkan waktu dan ketelitian, terutama ketika jumlah method dalam suatu program semakin banyak.

Berdasarkan permasalahan tersebut, kami mengembangkan Method Complexity Analyzer, yaitu sebuah Domain-Specific Language (DSL) yang digunakan untuk mendefinisikan struktur method dan membantu menganalisis kompleksitasnya.

**2. Tujuan Pengembangan**

Pengembangan Method Complexity Analyzer bertujuan untuk:

1. Menyediakan bahasa khusus untuk mendefinisikan struktur method secara sederhana.
2. Mengidentifikasi parameter dan statement yang terdapat dalam suatu method.
3. Menganalisis struktur method berdasarkan aturan kompleksitas yang telah ditentukan.
4. Membantu mendeteksi struktur method yang berpotensi sulit dipelihara.
5. Menghasilkan informasi analisis dan validasi sebagai bahan evaluasi terhadap struktur method.

**3. Karakteristik DSL**

Method Complexity Analyzer memiliki beberapa karakteristik sebagai berikut:

1. Berorientasi pada method, yaitu setiap deklarasi dimulai dengan keyword method.
2. Memiliki deklarasi parameter, yang dituliskan di dalam tanda kurung setelah nama method.
3. Menggunakan blok statement, yang dibatasi oleh tanda kurung kurawal {}.
4. Mendukung statement dasar, seperti deklarasi variabel, assignment, pemanggilan fungsi, dan return.
5. Mendukung struktur kontrol, seperti if-else dan switch-case.
6. Memiliki proses parsing dan analisis, menggunakan Python dan library Lark.

**4. Pengguna DSL**

DSL ini dirancang sebagai alat bantu bagi mahasiswa dan pengembang perangkat lunak yang ingin mempelajari atau mengevaluasi struktur serta kompleksitas suatu method. Pengguna dapat menuliskan deklarasi method menggunakan sintaks DSL, kemudian menjalankan proses analisis untuk memperoleh informasi mengenai struktur method tersebut.

**5. Ruang Lingkup DSL**

Ruang lingkup pengembangan Method Complexity Analyzer meliputi:

1. Mendefinisikan method beserta nama dan parameternya.
2. Mendukung deklarasi variabel dan assignment.
3. Mendukung statement pemanggilan fungsi dan return.
4. Mendukung struktur percabangan if-else dan switch-case.
5. Mengidentifikasi jumlah parameter dan statement.
6. Menganalisis percabangan, cyclomatic complexity, dan kedalaman nesting.
7. Memvalidasi method berdasarkan aturan yang telah ditentukan.

**6. Struktur Dasar DSL**

Secara umum, struktur deklarasi method dalam DSL dituliskan menggunakan format berikut:

method nama_method(parameter1, parameter2) {
    statement;
}

Keterangan:
- method merupakan keyword untuk mendeklarasikan method.
- nama_method merupakan nama method yang didefinisikan.
- Parameter dituliskan di dalam tanda kurung dan dipisahkan dengan koma.
- Statement dituliskan di dalam blok kurung kurawal.
- Setiap statement dasar diakhiri dengan tanda titik koma (;).

Contoh penggunaan:

method hitungTotal(harga, qty) {
    var total = harga * qty;
    simpan(total);
    return total;
}

Contoh tersebut mendefinisikan method hitungTotal dengan dua parameter, yaitu harga dan qty. Di dalam method terdapat deklarasi variabel, pemanggilan fungsi, dan statement return.

**7. Grammar Dasar DSL**

Grammar dasar digunakan untuk mendefinisikan struktur method, parameter, blok, dan statement menggunakan format Lark.

start: method_decl+

method_decl: "method" NAME "(" param_list? ")" block

param_list: param ("," param)*
param: NAME

block: "{" statement* "}"

?statement: var_decl
          | assign_stmt
          | return_stmt
          | call_stmt

var_decl: "var" NAME ("=" expr)? ";"
assign_stmt: NAME "=" expr ";"
return_stmt: "return" expr? ";"
call_stmt: NAME "(" arg_list? ")" ";"

arg_list: expr ("," expr)*

Grammar tersebut mendefinisikan bahwa sebuah program DSL dapat memiliki satu atau lebih deklarasi method. Setiap method memiliki nama, daftar parameter yang bersifat opsional, serta blok yang berisi statement.

Grammar dasar ini menjadi fondasi untuk pengembangan struktur percabangan dan aturan analisis semantik pada bagian selanjutnya.

**8. Standar Acuan Percabangan dan Nesting**

Selain ketentuan parameter dan statement pada bagian sebelumnya, analisis kompleksitas method juga merujuk pada standar percabangan dan kedalaman *nesting* berikut:

1. **Cyclomatic Complexity — McCabe (1976) & NIST SP 500-235 (1996):**
   Mengukur kompleksitas percabangan berdasarkan jumlah jalur eksekusi independen di dalam method dengan rumus $V(G) = 1 + P$, di mana $P$ adalah jumlah titik percabangan (`if`, `else if`, dan `case`). Cabang `else` dan `default` tidak menambah nilai $P$ karena bukan kondisi keputusan baru. Berdasarkan *NIST Special Publication 500-235* (Watson & McCabe, 1996), batas kompleksitas yang disarankan adalah $V(G) \le 10$ (maksimal 9 percabangan) agar method tetap mudah diuji dan rendah risiko kesalahan.
2. **Kedalaman Nesting — Clean Code (Martin, 2008, Bab 3: *Blocks and Indenting*):**
   Blok percabangan bersarang (*nested*) di dalam fungsi sebaiknya dijaga tetap dangkal (maksimal 2 level) agar alur logika mudah diikuti tanpa perlu melacak indentasi yang terlalu dalam.

**9. Tabel Pemetaan Standar Acuan → Elemen Grammar → Rules Validasi**

| No | Aturan (Rule) | Elemen Grammar Terkait | Batas Valid | Standar Acuan |
|---|---|---|---|---|
| 1 | `MAX_PARAMS` | `method_decl`, `param_list`, `param` | $\le 3$ parameter | *Clean Code* (Martin, 2008 — Bab 3: *Function Arguments*)|
| 2 | `UNIQUE_PARAMS` | `param_list`, `param` | Tanpa duplikasi nama | Prinsip semantik dasar bahasa pemrograman |
| 3 | `MAX_STATEMENTS` | `block`, `statement` (`var_decl`, `assign_stmt`, `return_stmt`, `call_stmt`, `if_stmt`, `switch_stmt`) | $\le 20$ statement | *Clean Code* (Martin, 2008 — Bab 3: *Small!*) |
| 4 | `MAX_CYCLOMATIC` | `if_stmt`, `else_part` (`else_if_branch`), `case_clause` | $V(G) = 1 + P \le 10$ (maks 9 percabangan) | McCabe (1976) & NIST SP 500-235 (Watson & McCabe, 1996) |
| 5 | `MAX_NESTING` | `if_stmt`, `else_part` (`else_if_branch`, `else_branch`), `switch_stmt`, `block` | $\le 2$ level | *Clean Code* (Martin, 2008 — Bab 3: *Blocks and Indenting*) |

**10. Contoh Sintaks DSL yang Disepakati**

Berikut contoh sintaks DSL valid sederhana yang mencakup deklarasi method, parameter, statement dasar, dan percabangan dengan kompleksitas serta kedalaman *nesting* yang memenuhi seluruh aturan:

```text
method cekStatusDiskon(total, member) {
    var potongan = 0;
    if (total >= 500) {
        if (member == true) {
            potongan = 20;
        } else {
            potongan = 10;
        }
    } else {
        potongan = 0;
    }
    return potongan;
}