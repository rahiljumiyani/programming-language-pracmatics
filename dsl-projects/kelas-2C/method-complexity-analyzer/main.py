import sys
from pathlib import Path
from lark import Lark, Tree, UnexpectedInput, LarkError

GRAMMAR_PATH = Path(__file__).parent / "grammar.lark"


def load_parser() -> Lark:
    """Memuat grammar.lark dan membuat objek parser Lark (LALR)."""
    grammar_text = GRAMMAR_PATH.read_text(encoding="utf-8")
    return Lark(grammar_text, parser="lalr")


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
        method_name = str(method_tree.children[0])
        print(f"- {method_name}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        input_path = Path(sys.argv[1])
        code = input_path.read_text(encoding="utf-8")
    else:
        code = """
        method hitungTotal(harga, qty) {
            var total = harga * qty;
            return total;
        }
        """
    run_validator(code)