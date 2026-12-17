import sys
from pathlib import Path
from lark import Lark, Tree, UnexpectedInput, LarkError

GRAMMAR_PATH = Path(__file__).parent / "grammar.lark"
# Daftar node yang dihitung sebagai executable statement
EXECUTABLE_STATEMENTS = {
    "var_decl",
    "assign_stmt",
    "return_stmt",
    "call_stmt",
    "if_stmt",
    "switch_stmt",
}


def load_parser() -> Lark:
    """Memuat grammar.lark dan membuat objek parser Lark (LALR)."""
    grammar_text = GRAMMAR_PATH.read_text(encoding="utf-8")
    return Lark(grammar_text, parser="lalr")

def analyze_params_and_statements(method_tree: Tree) -> dict:
    """Menghitung jumlah parameter, deteksi duplikat parameter, dan jumlah statement."""

    method_name = str(method_tree.children[0])

    # Mengambil seluruh parameter method
    params = [
        str(p.children[0])
        for p in method_tree.find_data("param")
    ]

    # Deteksi duplikasi nama parameter
    seen = set()
    duplicate_params = []

    for p in params:
        if p in seen and p not in duplicate_params:
            duplicate_params.append(p)

        seen.add(p)

    # Menghitung seluruh executable statement
    statement_count = sum(
        1
        for node in method_tree.iter_subtrees()
        if node.data in EXECUTABLE_STATEMENTS
    )

    return {
        "name": method_name,
        "params": params,
        "param_count": len(params),
        "duplicate_params": duplicate_params,
        "statement_count": statement_count,
    }


def run_validator(source_code: str) -> None:
    """Menjalankan proses parsing terhadap kode DSL."""
    parser = load_parser()
    try:
        tree = parser.parse(source_code)
    except UnexpectedInput as err:
        print(f"[SYNTAX ERROR] Baris {err.line}, Kolom {err.column}:")
        print(err.get_context(source_code))
        return
    except LarkError as err:
        print(f"[PARSER ERROR] {err}")
        return

    print("Parsing berhasil! Daftar method ditemukan:")
    for method_tree in tree.find_data("method_decl"):
        metrics = analyze_params_and_statements(method_tree)

        print(f"- Method: {metrics['name']}")
        print(f"  Parameter: {metrics['params']}")
        print(f"  Jumlah Parameter: {metrics['param_count']}")
        print(f"  Parameter Duplikat: {metrics['duplicate_params']}")
        print(f"  Jumlah Statement: {metrics['statement_count']}")
