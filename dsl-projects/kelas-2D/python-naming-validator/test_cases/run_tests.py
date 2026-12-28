"""Menjalankan seluruh test case dan mencetak tabel hasil (Markdown).
Jalankan dari folder proyek:  python test_cases/run_tests.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import DSLSyntaxError, validate  # noqa: E402

# (id, input, jenis, ekspektasi)
# ekspektasi: ("VALID",) | ("INVALID",) | ("SEMANTIC ERROR",) | ("LEXICAL ERROR",) | ("SYNTAX ERROR",)
CASES = [
    ("TC-01", "class UserAccount;", "Valid: class PascalCase", "VALID"),
    ("TC-02", "method calculate_total;", "Valid: method snake_case", "VALID"),
    ("TC-03", "method _internal_sync;", "Valid: private method", "VALID"),
    ("TC-04", "method __str__;", "Valid: dunder method", "VALID"),
    ("TC-05", "variable order_count;", "Valid: variable snake_case", "VALID"),
    ("TC-06", "constant MAX_RETRY;", "Valid: constant UPPER_SNAKE_CASE", "VALID"),
    ("TC-07", "class Order { variable item_id; method save; constant TAX_RATE; }",
     "Valid: blok class dengan scope", "VALID"),
    ("TC-08", "class Empty { }", "Valid: blok class kosong", "VALID"),
    ("TC-09", "variable user@name;", "Lexical error: karakter ilegal", "LEXICAL ERROR"),
    ("TC-10", "class 123Account;", "Lexical error: diawali angka", "LEXICAL ERROR"),
    ("TC-11", "variable total_price", "Syntax error: titik koma hilang", "SYNTAX ERROR"),
    ("TC-12", "function hitung_luas;", "Syntax error: kategori tidak dikenal", "SYNTAX ERROR"),
    ("TC-13", "class Order { method save;", "Syntax error: kurung } tidak ditutup", "SYNTAX ERROR"),
    ("TC-14", "class Order { class Inner; }", "Syntax error: class bersarang tidak didukung", "SYNTAX ERROR"),
    ("TC-15", "class user_account;", "Semantic: class bukan PascalCase", "INVALID"),
    ("TC-16", "class User_Account;", "Semantic: class memakai underscore", "INVALID"),
    ("TC-17", "method GetUserData;", "Semantic: method bukan snake_case", "INVALID"),
    ("TC-18", "variable totalPrice;", "Semantic: variable camelCase", "INVALID"),
    ("TC-19", "constant api_secret;", "Semantic: constant huruf kecil", "INVALID"),
    ("TC-20", "constant Max_Retry;", "Semantic: constant campuran", "INVALID"),
    ("TC-21", "variable O;", "Semantic: karakter terlarang 'O'", "INVALID"),
    ("TC-22", "variable l;", "Semantic: karakter terlarang 'l'", "INVALID"),
    ("TC-23", "variable x;\nvariable x;", "Semantic: duplikasi di scope sama", "SEMANTIC ERROR"),
    ("TC-24", "variable x;\nclass A { variable x; }", "Valid: nama sama beda scope", "VALID"),
    ("TC-25", "# komentar\nvariable ok_name; # komentar akhir", "Valid: komentar diabaikan", "VALID"),
    ("TC-26", "classFoo;", "Syntax error: keyword menempel", "SYNTAX ERROR"),
    ("TC-27", "variablex;", "Syntax error: keyword menempel", "SYNTAX ERROR"),
    ("TC-28", "class _Private;", "Valid: class internal", "VALID"),
    ("TC-29", "constant _MAX;", "Valid: constant internal", "VALID"),
    ("TC-30", "variable a;\nmethod a;", "Semantic: nama sama beda kategori", "SEMANTIC ERROR"),
]


def run(src):
    try:
        reports = validate(src)
    except DSLSyntaxError as e:
        return e.kind, f"{e.kind} baris {e.line}"
    statuses = {r.status for r in reports}
    if "SEMANTIC ERROR" in statuses:
        return "SEMANTIC ERROR", "; ".join(str(r) for r in reports if r.status == "SEMANTIC ERROR")
    if "INVALID" in statuses:
        return "INVALID", "; ".join(r.name for r in reports if r.status == "INVALID")
    return "VALID", "semua sesuai"


if __name__ == "__main__":
    fails = 0
    print("| ID | Input | Jenis | Diharapkan | Hasil Aktual | Status |")
    print("|---|---|---|---|---|---|")
    for cid, src, kind, exp in CASES:
        got, _ = run(src)
        ok = got == exp
        fails += not ok
        shown = src.replace("\n", "\\n")
        print(f"| {cid} | `{shown}` | {kind} | {exp} | {got} | {'Lulus' if ok else 'GAGAL'} |")
    print(f"\nTotal: {len(CASES)} kasus, {len(CASES) - fails} lulus, {fails} gagal.")
    sys.exit(1 if fails else 0)
