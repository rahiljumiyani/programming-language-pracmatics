from pathlib import Path
from lark import Lark
from lark.exceptions import UnexpectedInput

# Menentukan lokasi file grammar
BASE_DIR = Path(__file__).resolve().parent.parent
GRAMMAR_PATH = BASE_DIR / "dsl" / "grammar_select_where.lark"

# Membaca grammar
with open(GRAMMAR_PATH, "r", encoding="utf-8") as file:
    grammar = file.read()

# Membuat parser Lark
parser = Lark(
    grammar,
    parser="lalr",
    lexer="contextual"
)

# Daftar test case
test_cases = [
    # Query valid
    ("TC01", "SELECT nama FROM mahasiswa;", True),
    ("TC02", "SELECT nama, umur FROM mahasiswa;", True),
    ("TC03", "SELECT * FROM mahasiswa;", True),
    ("TC04", "SELECT nama FROM mahasiswa WHERE jurusan = 'Informatika';", True),
    ("TC05", "SELECT nama FROM mahasiswa WHERE umur >= 18;", True),
    ("TC06", "SELECT nama FROM mahasiswa WHERE umur > 18 AND jurusan = 'Informatika';", True),
    ("TC07", "SELECT nama FROM mahasiswa WHERE umur < 18 OR umur > 25;", True),
    ("TC08", "SELECT nama FROM mahasiswa WHERE NOT umur = 18;", True),
    ("TC09", "SELECT nama FROM mahasiswa WHERE jurusan IS NULL;", True),
    ("TC10", "SELECT nama FROM mahasiswa WHERE (umur > 18 AND jurusan = 'Informatika');", True),

    # Query tidak valid
    ("TC11", "SELECT FROM mahasiswa;", False),
    ("TC12", "SELECT nama;", False),
    ("TC13", "SELECT nama FROM mahasiswa WHERE;", False),
    ("TC14", "SELECT nama FROM mahasiswa WHERE umur === 18;", False),
    ("TC15", "SELECT nama FROM;", False),
    ("TC16", "SELECT nama FROM mahasiswa", False),
    ("TC17", "SELECT nama FROM mahasiswa WHERE umur >=;", False),
    ("TC18", "SELECT , umur FROM mahasiswa;", False),
]

# Menjalankan pengujian
passed = 0
failed = 0

print("=" * 65)
print("PENGUJIAN GRAMMAR SELECT DAN WHERE")
print("=" * 65)

for test_id, query, expected in test_cases:
    try:
        parser.parse(query)
        actual = True
    except UnexpectedInput:
        actual = False

    if actual == expected:
        status = "PASS"
        passed += 1
    else:
        status = "FAIL"
        failed += 1

    print(f"{test_id} | Expected: {str(expected):5} | Actual: {str(actual):5} | {status}")

print("=" * 65)
print(f"Total pengujian : {len(test_cases)}")
print(f"Berhasil        : {passed}")
print(f"Gagal           : {failed}")
print("=" * 65)

if failed == 0:
    print("SEMUA TEST CASE BERHASIL!")
else:
    print("MASIH ADA TEST CASE YANG PERLU DIPERBAIKI.")
