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