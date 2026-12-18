from lark import Lark, UnexpectedInput

# Membaca grammar DSL dari file grammar.lark
parser = Lark.open("grammar.lark", parser="lalr")

# Contoh konfigurasi DSL valid
config_valid = """
format python {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: false
}
"""

# Contoh konfigurasi DSL invalid
config_invalid = """
format java {
    indentation: spaces 4
    max_line_length: 79
    trailing_whitespace: false
}
"""


def cek_konfigurasi(config):
    try:
        parser.parse(config)
        print("Konfigurasi berhasil diparsing!")
    except UnexpectedInput as error:
        print("Konfigurasi memiliki kesalahan sintaks.")
        print(error)


print("=== Pengujian Konfigurasi Valid ===")
cek_konfigurasi(config_valid)

print("\n=== Pengujian Konfigurasi Invalid ===")
cek_konfigurasi(config_invalid)
