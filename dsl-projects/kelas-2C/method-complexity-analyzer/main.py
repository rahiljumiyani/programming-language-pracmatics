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

# Konstanta Batas Standar Acuan
# - Clean Code (Martin, 2008): MAX_PARAMS = 3, MAX_STATEMENTS = 20, MAX_NESTING_DEPTH = 2
# - McCabe (1976) / NIST SP 500-235 (1996): MAX_CYCLOMATIC_COMPLEXITY = 10
MAX_PARAMS = 3
MAX_STATEMENTS = 20
MAX_CYCLOMATIC_COMPLEXITY = 10
MAX_NESTING_DEPTH = 2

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

def compute_max_nesting(node, current_depth: int = 0) -> int:
    """Menghitung kedalaman nesting percabangan maksimum secara rekursif."""
    if not isinstance(node, Tree):
        return current_depth

    if node.data == "if_stmt":
        max_depth = current_depth + 1
        # child[1] adalah block milik if
        max_depth = max(max_depth, compute_max_nesting(node.children[1], current_depth + 1))

        # child[2] (opsional) adalah else_if_branch atau else_branch
        if len(node.children) == 3:
            else_node = node.children[2]
            if else_node.data == "else_if_branch":
                # else if sejajar (tidak menambah kedalaman nesting)
                max_depth = max(max_depth, compute_max_nesting(else_node.children[0], current_depth))
            elif else_node.data == "else_branch":
                max_depth = max(max_depth, compute_max_nesting(else_node.children[0], current_depth + 1))
        return max_depth

    if node.data == "switch_stmt":
        max_depth = current_depth + 1
        for child in node.children[1:]:
            max_depth = max(max_depth, compute_max_nesting(child, current_depth + 1))
        return max_depth

    max_depth = current_depth
    for child in node.children:
        max_depth = max(max_depth, compute_max_nesting(child, current_depth))
    return max_depth

def analyze_branches_and_nesting(method_tree: Tree) -> dict:
    """Menghitung jumlah percabangan, Cyclomatic Complexity (1 + P), dan nesting depth."""
    if_count = sum(1 for _ in method_tree.find_data("if_stmt"))
    case_count = sum(1 for _ in method_tree.find_data("case_clause"))
    branch_count = if_count + case_count
    cyclomatic_complexity = 1 + branch_count
    max_nesting_depth = compute_max_nesting(method_tree, 0)

    return {
        "branch_count": branch_count,
        "cyclomatic_complexity": cyclomatic_complexity,
        "max_nesting_depth": max_nesting_depth,
    }

def validate_method(metrics: dict) -> dict:
    """Memvalidasi metrik method terhadap standar acuan."""
    violations = []

    if metrics["param_count"] > MAX_PARAMS:
        violations.append(
            f"[PARAM] Jumlah parameter ({metrics['param_count']}) melebihi batas maksimal ({MAX_PARAMS}). "
            "Saran: Gabungkan parameter terkait ke dalam objek/parameter object (Clean Code)."
        )

    if metrics["duplicate_params"]:
        dup_str = ", ".join(metrics["duplicate_params"])
        violations.append(
            f"[SEMANTIC] Terdapat nama parameter duplikat: {dup_str}. "
            "Saran: Gunakan nama parameter yang unik."
        )

    if metrics["statement_count"] > MAX_STATEMENTS:
        violations.append(
            f"[STATEMENT] Jumlah statement ({metrics['statement_count']}) melebihi batas maksimal ({MAX_STATEMENTS}). "
            "Saran: Pecah method menjadi beberapa helper method kecil (Extract Method)."
        )

    if metrics["cyclomatic_complexity"] > MAX_CYCLOMATIC_COMPLEXITY:
        violations.append(
            f"[COMPLEXITY] Cyclomatic Complexity ({metrics['cyclomatic_complexity']}) melebihi batas maksimal "
            f"({MAX_CYCLOMATIC_COMPLEXITY}). Saran: Sederhanakan percabangan atau gunakan polymorphism/lookup."
        )

    if metrics["max_nesting_depth"] > MAX_NESTING_DEPTH:
        violations.append(
            f"[NESTING] Kedalaman nesting ({metrics['max_nesting_depth']}) melebihi batas maksimal "
            f"({MAX_NESTING_DEPTH}). Saran: Gunakan guard clause (early return) untuk mengurangi nesting."
        )

    return {
        "status": "VALID" if not violations else "INVALID",
        "violations": violations,
    }


def print_report(metrics: dict, result: dict) -> None:
    """Menampilkan laporan hasil analisis dan validasi secara rapi."""
    print("=" * 60)
    print(f"Method               : {metrics['name']}({', '.join(metrics['params'])})")
    print(f"Jumlah Parameter     : {metrics['param_count']} (maks {MAX_PARAMS})")
    print(f"Jumlah Statement     : {metrics['statement_count']} (maks {MAX_STATEMENTS})")
    print(f"Jumlah Percabangan   : {metrics['branch_count']}")
    print(f"Cyclomatic Complexity: {metrics['cyclomatic_complexity']} (maks {MAX_CYCLOMATIC_COMPLEXITY})")
    print(f"Max Nesting Depth    : {metrics['max_nesting_depth']} (maks {MAX_NESTING_DEPTH})")
    print(f"Status Validasi      : {result['status']}")
    if result["violations"]:
        print("Pelanggaran:")
        for i, msg in enumerate(result["violations"], start=1):
            print(f"  {i}. {msg}")
    print("=" * 60)

def run_validator(source_code: str) -> None:
    """Menjalankan proses parsing, analisis semantik, dan validasi terhadap kode DSL."""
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
        part1 = analyze_params_and_statements(method_tree)
        part2 = analyze_branches_and_nesting(method_tree)
        metrics = {**part1, **part2}
        result = validate_method(metrics)
        print_report(metrics, result)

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