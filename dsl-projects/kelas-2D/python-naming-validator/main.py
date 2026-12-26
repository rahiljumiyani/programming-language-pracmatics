"""PyNameDSL - Python Naming Convention Validator (PEP 8) berbasis Python + Lark.

Pipeline: skrip DSL -> Lexer/Parser LALR (Lark) -> Parse Tree -> AST (Transformer)
          -> Semantic Analyzer (Symbol Table + aturan PEP 8) -> laporan.

Pemakaian:
    python main.py                 # menjalankan contoh bawaan
    python main.py skrip.pydsl     # memvalidasi file DSL
"""
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from lark import Lark, Transformer, v_args
from lark.exceptions import (UnexpectedCharacters, UnexpectedEOF,
                             UnexpectedInput, UnexpectedToken)

GRAMMAR_PATH = Path(__file__).with_name("grammar.lark")


# ---------- 1. AST ----------
@dataclass
class DeclNode:
    category: str
    name: str
    line: int
    scope: str = "global"


@dataclass
class ClassBlockNode:
    name: str
    line: int
    members: list


@dataclass
class Report:
    status: str      # VALID | INVALID | SEMANTIC ERROR
    line: int
    scope: str
    category: str
    name: str
    message: str

    def __str__(self):
        return (f"[{self.status}] Baris {self.line} ({self.scope}): "
                f"{self.category} '{self.name}' {self.message}")


class DSLSyntaxError(Exception):
    """Galat leksikal atau sintaksis dari tahap parsing."""

    def __init__(self, kind, line, column, detail, context):
        super().__init__(detail)
        self.kind, self.line, self.column = kind, line, column
        self.detail, self.context = detail, context

    def __str__(self):
        return (f"[{self.kind}] Baris {self.line}, Kolom {self.column}: "
                f"{self.detail}\n{self.context}")


# ---------- 2. Transformer: Parse Tree -> AST ----------
@v_args(meta=True)
class DSLTransformer(Transformer):
    def simple_decl(self, meta, children):
        return DeclNode(str(children[0]), str(children[1]), meta.line)

    def member_decl(self, meta, children):
        return DeclNode(str(children[0]), str(children[1]), meta.line)

    def class_block(self, meta, children):
        name = str(children[1])
        members = list(children[2:])
        for m in members:
            m.scope = f"class:{name}"
        return ClassBlockNode(name, meta.line, members)

    def statement(self, meta, children):
        return children[0]

    def start(self, meta, children):
        return list(children)


# ---------- 3. Semantic Analyzer ----------
def _words(name):
    name = name.strip("_")
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    return [w for w in re.split(r"_+", name) if w]


def suggest(category, name):
    w = [x.lower() for x in _words(name)]
    if not w:
        return None
    if category == "class":
        return "".join(x.capitalize() for x in w)
    if category == "constant":
        return "_".join(w).upper()
    return "_".join(w)


class Pep8SemanticAnalyzer:
    RULES = {
        "class": (re.compile(r"^[A-Z][a-zA-Z0-9]*$"),
                  "PascalCase/CapWords (contoh: UserAccount)"),
        "method": (re.compile(r"^(_?[a-z][a-z0-9_]*|__[a-z][a-z0-9_]*__)$"),
                   "snake_case (contoh: calculate_total, _helper, __init__)"),
        "variable": (re.compile(r"^_?[a-z][a-z0-9_]*$"),
                     "snake_case (contoh: total_price)"),
        "constant": (re.compile(r"^[A-Z][A-Z0-9_]*$"),
                     "UPPER_SNAKE_CASE (contoh: MAX_RETRY)"),
    }
    FORBIDDEN_SINGLE_CHARS = {"l", "O", "I"}

    def __init__(self):
        self.symbol_table = {}   # (scope, category, name) -> line
        self.results = []

    def _add(self, status, node, message):
        self.results.append(Report(status, node.line, node.scope,
                                   node.category, node.name, message))

    def validate_node(self, node):
        key = (node.scope, node.category, node.name)
        if key in self.symbol_table:
            self._add("SEMANTIC ERROR", node,
                      f"dideklarasikan ganda pada scope '{node.scope}' "
                      f"(pertama kali di baris {self.symbol_table[key]}).")
            return
        self.symbol_table[key] = node.line

        if node.name in self.FORBIDDEN_SINGLE_CHARS:
            self._add("INVALID", node,
                      "dilarang PEP 8: karakter tunggal 'l', 'O', 'I' mudah "
                      "tertukar dengan angka 1 dan 0.")
            return

        pattern, desc = self.RULES[node.category]
        if pattern.match(node.name):
            self._add("VALID", node, "sesuai konvensi PEP 8.")
        else:
            s = suggest(node.category, node.name)
            hint = f" Saran: '{s}'." if s and s != node.name else ""
            self._add("INVALID", node, f"melanggar PEP 8, harusnya {desc}.{hint}")

    def analyze(self, ast):
        for item in ast:
            if isinstance(item, ClassBlockNode):
                self.validate_node(DeclNode("class", item.name, item.line))
                for m in item.members:
                    self.validate_node(m)
            else:
                self.validate_node(item)
        return self.results


# ---------- 4. Pipeline ----------
def parse(source, grammar_path=GRAMMAR_PATH):
    parser = Lark(Path(grammar_path).read_text(encoding="utf-8"),
                  parser="lalr", propagate_positions=True)
    try:
        return DSLTransformer().transform(parser.parse(source))
    except UnexpectedCharacters as e:
        raise DSLSyntaxError("LEXICAL ERROR", e.line, e.column,
                             f"karakter tidak dikenali '{e.char}'.",
                             e.get_context(source))
    except UnexpectedEOF as e:
        raise DSLSyntaxError("SYNTAX ERROR", e.line, e.column,
                             "skrip berakhir sebelum waktunya "
                             "(titik koma ';' atau '}' kemungkinan hilang).", "")
    except UnexpectedToken as e:
        got = "akhir file" if e.token.type == "$END" else f"'{e.token}'"
        exp = ", ".join(sorted(e.expected)) if e.expected else "-"
        raise DSLSyntaxError("SYNTAX ERROR", e.line, e.column,
                             f"token {got} tidak diharapkan. Diharapkan: {exp}.",
                             e.get_context(source))


def validate(source):
    """Mengembalikan list[Report]; melempar DSLSyntaxError jika gagal parsing."""
    return Pep8SemanticAnalyzer().analyze(parse(source))


SAMPLE = """
# Pengujian deklarasi tingkat modul
constant MAX_CONNECTIONS;
constant api_key;
variable total_price;
variable O;

class PaymentProcessor {
    constant DEFAULT_CURRENCY;
    variable transaction_id;
    method __init__;
    method processPayment;
}
class user_account;
"""


def main(argv):
    if len(argv) > 1:
        source = Path(argv[1]).read_text(encoding="utf-8")
    else:
        source = SAMPLE
    try:
        reports = validate(source)
    except DSLSyntaxError as err:
        print(err)
        return 2
    for r in reports:
        print(r)
    bad = sum(r.status != "VALID" for r in reports)
    print(f"\nRingkasan: {len(reports) - bad} valid, {bad} pelanggaran dari {len(reports)} deklarasi.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
