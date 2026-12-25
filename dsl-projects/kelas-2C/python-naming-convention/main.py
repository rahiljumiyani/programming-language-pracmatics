"""NAPY CONPY - Python Naming Convention Validator DSL.

Alur kerja:
1. Membaca dan mem-parse file aturan DSL menggunakan Lark (LALR(1)) dari grammar.lark.
2. Mengubah parse tree menjadi struktur aturan melalui DSLTransformer.
3. Menjalankan Semantic Analysis Tahap 1 terhadap aturan DSL (Bagian 6.3 README).
4. Mengekstrak entitas kode Python menggunakan modul ast & ast.NodeVisitor.
5. Menjalankan Validasi Penamaan Tahap 2 sesuai urutan evaluasi (Bagian 6.4 README).
"""

from __future__ import annotations

import argparse
import ast
import copy
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from lark import Lark, Token, Transformer, UnexpectedInput, LarkError

GRAMMAR_PATH = Path(__file__).resolve().parent / "grammar.lark"

PEP8_DEFAULTS: dict[str, dict[str, Any]] = {
    "class": {
        "style": "CapWords",
        "allow_leading_underscore": True,
        "allow_dunder": False,
        "forbid": ["l", "O", "I"],
    },
    "method": {
        "style": "snake_case",
        "allow_leading_underscore": True,
        "allow_dunder": True,
        "forbid": ["l", "O", "I"],
    },
    "function": {
        "style": "snake_case",
        "allow_leading_underscore": True,
        "allow_dunder": True,
        "forbid": ["l", "O", "I"],
    },
    "variable": {
        "style": "snake_case",
        "allow_leading_underscore": True,
        "allow_dunder": False,
        "forbid": ["l", "O", "I"],
    },
    "constant": {
        "style": "UPPER_SNAKE_CASE",
        "allow_leading_underscore": True,
        "allow_dunder": True,
        "forbid": ["l", "O", "I"],
    },
}

STYLE_PATTERNS: dict[str, re.Pattern[str]] = {
    "CapWords": re.compile(r"^[A-Z][a-zA-Z0-9]*$"),
    "snake_case": re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$"),
    "UPPER_SNAKE_CASE": re.compile(r"^[A-Z][A-Z0-9]*(_[A-Z0-9]+)*$"),
    "camelCase": re.compile(r"^[a-z][a-zA-Z0-9]*$"),
    "lowercase": re.compile(r"^[a-z][a-z0-9]*$"),
}


# ---------------------------------------------------------------------------
# Struktur Data
# ---------------------------------------------------------------------------

@dataclass
class RawProperty:
    name: str
    value: Any
    line: int | None = None


@dataclass
class RawRule:
    entity: str
    properties: list[RawProperty]
    line: int | None = None


@dataclass
class ParsedDSL:
    preset: str | None
    rules: list[RawRule] = field(default_factory=list)


@dataclass
class Diagnostic:
    level: str  # "ERROR" | "WARNING"
    message: str
    line: int | None = None


@dataclass
class IdentifierInfo:
    name: str
    entity: str
    lineno: int


@dataclass
class Violation:
    lineno: int
    entity: str
    name: str
    rule: str
    message: str


# ---------------------------------------------------------------------------
# Tahap 0: Parser Lark & Transformer
# ---------------------------------------------------------------------------

def _decode_escaped_string(token: Token) -> str:
    return str(ast.literal_eval(str(token)))


class DSLTransformer(Transformer):
    """Mengubah parse tree Lark menjadi ParsedDSL tanpa menghapus duplikasi."""

    def start(self, items: list[Any]) -> ParsedDSL:
        preset: str | None = None
        rules: list[RawRule] = []
        for item in items:
            if isinstance(item, tuple) and item[0] == "preset":
                preset = item[1]
            elif isinstance(item, RawRule):
                rules.append(item)
        return ParsedDSL(preset=preset, rules=rules)

    def preset_stmt(self, items: list[Token]) -> tuple[str, str]:
        return ("preset", str(items[0]))

    def rule_stmt(self, items: list[Any]) -> RawRule:
        entity_token: Token = items[0]
        properties: list[RawProperty] = items[1:]
        return RawRule(
            entity=str(entity_token),
            properties=properties,
            line=entity_token.line,
        )

    def style_prop(self, items: list[Token]) -> RawProperty:
        tok = items[0]
        return RawProperty("style", str(tok), tok.line)

    def min_length_prop(self, items: list[Token]) -> RawProperty:
        tok = items[0]
        return RawProperty("min_length", int(str(tok)), tok.line)

    def max_length_prop(self, items: list[Token]) -> RawProperty:
        tok = items[0]
        return RawProperty("max_length", int(str(tok)), tok.line)

    def prefix_prop(self, items: list[Token]) -> RawProperty:
        tok = items[0]
        return RawProperty("prefix", _decode_escaped_string(tok), tok.line)

    def suffix_prop(self, items: list[Token]) -> RawProperty:
        tok = items[0]
        return RawProperty("suffix", _decode_escaped_string(tok), tok.line)

    def allow_leading_underscore_prop(self, items: list[Token]) -> RawProperty:
        tok = items[0]
        return RawProperty("allow_leading_underscore", str(tok) == "true", tok.line)

    def allow_dunder_prop(self, items: list[Token]) -> RawProperty:
        tok = items[0]
        return RawProperty("allow_dunder", str(tok) == "true", tok.line)

    def exclude_prop(self, items: list[Any]) -> RawProperty:
        values, line = items[0]
        return RawProperty("exclude", values, line)

    def forbid_prop(self, items: list[Any]) -> RawProperty:
        values, line = items[0]
        return RawProperty("forbid", values, line)

    def message_prop(self, items: list[Token]) -> RawProperty:
        tok = items[0]
        return RawProperty("message", _decode_escaped_string(tok), tok.line)

    def string_list(self, items: list[Token | None]) -> tuple[list[str], int | None]:
        tokens = [tok for tok in items if tok is not None]
        line = tokens[0].line if tokens else None
        return ([_decode_escaped_string(tok) for tok in tokens], line)


def build_parser(grammar_path: Path = GRAMMAR_PATH) -> Lark:
    grammar_text = grammar_path.read_text(encoding="utf-8")
    return Lark(grammar_text, parser="lalr", start="start")


def parse_dsl(dsl_text: str, grammar_path: Path = GRAMMAR_PATH) -> ParsedDSL:
    parser = build_parser(grammar_path)
    tree = parser.parse(dsl_text)
    return DSLTransformer().transform(tree)


# ---------------------------------------------------------------------------
# Tahap 1: Semantic Analysis pada Aturan DSL (Bagian 6.3)
# ---------------------------------------------------------------------------

def _check_affix_style_compatibility(
    kind: str, affix: str, style: str
) -> str | None:
    """Mengembalikan pesan error jika prefix/suffix bertentangan mutlak dengan style."""
    if affix == "":
        return f"Nilai '{kind}' tidak boleh berupa string kosong."

    if style == "snake_case":
        if not re.fullmatch(r"[a-z0-9_]+", affix):
            return (
                f"{kind} '{affix}' bertentangan dengan style 'snake_case' "
                "(hanya boleh huruf kecil, angka, dan underscore)."
            )
    elif style == "UPPER_SNAKE_CASE":
        if not re.fullmatch(r"[A-Z0-9_]+", affix):
            return (
                f"{kind} '{affix}' bertentangan dengan style 'UPPER_SNAKE_CASE' "
                "(hanya boleh huruf kapital, angka, dan underscore)."
            )
    elif style == "CapWords":
        if not re.fullmatch(r"[A-Za-z0-9]+", affix):
            return (
                f"{kind} '{affix}' bertentangan dengan style 'CapWords' "
                "(tidak boleh mengandung underscore atau karakter non-alfanumerik)."
            )
        if kind == "prefix" and not affix[0].isupper():
            return (
                f"prefix '{affix}' bertentangan dengan style 'CapWords' "
                "(harus diawali huruf kapital)."
            )
    elif style == "camelCase":
        if not re.fullmatch(r"[A-Za-z0-9]+", affix):
            return (
                f"{kind} '{affix}' bertentangan dengan style 'camelCase' "
                "(tidak boleh mengandung underscore atau karakter non-alfanumerik)."
            )
        if kind == "prefix" and not affix[0].islower():
            return (
                f"prefix '{affix}' bertentangan dengan style 'camelCase' "
                "(harus diawali huruf kecil)."
            )
    elif style == "lowercase":
        if not re.fullmatch(r"[a-z0-9]+", affix):
            return (
                f"{kind} '{affix}' bertentangan dengan style 'lowercase' "
                "(hanya boleh huruf kecil dan angka tanpa underscore)."
            )
    return None


def analyze_dsl(parsed: ParsedDSL) -> tuple[dict[str, dict[str, Any]], list[Diagnostic]]:
    """Membangun rule table (setelah merge preset) dan memvalidasi semantik DSL."""
    diagnostics: list[Diagnostic] = []
    use_pep8 = parsed.preset == "pep8"

    rule_table: dict[str, dict[str, Any]] = (
        copy.deepcopy(PEP8_DEFAULTS) if use_pep8 else {}
    )

    # Poin 8: File hanya berisi preset tanpa blok rule
    if not parsed.rules and not use_pep8:
        diagnostics.append(
            Diagnostic(
                "WARNING",
                "Menggunakan 'preset none' tanpa blok 'rule': tidak ada aturan yang akan divalidasi.",
                line=1,
            )
        )

    seen_entities: set[str] = set()

    for raw_rule in parsed.rules:
        entity = raw_rule.entity

        # Poin 1a: Deteksi duplikasi blok rule untuk entitas yang sama
        if entity in seen_entities:
            diagnostics.append(
                Diagnostic(
                    "ERROR",
                    f"Duplikasi blok 'rule {entity}': setiap entitas hanya boleh didefinisikan sekali.",
                    line=raw_rule.line,
                )
            )
            continue
        seen_entities.add(entity)

        # Poin 1b: Deteksi duplikasi properti dalam satu blok rule
        seen_props: dict[str, RawProperty] = {}
        for prop in raw_rule.properties:
            if prop.name in seen_props:
                diagnostics.append(
                    Diagnostic(
                        "ERROR",
                        f"Duplikasi properti '{prop.name}' pada 'rule {entity}'.",
                        line=prop.line or raw_rule.line,
                    )
                )
                continue
            seen_props[prop.name] = prop

        # Merge per-properti dengan default preset pep8 (jika aktif)
        merged = dict(rule_table.get(entity, {}))
        for name, prop in seen_props.items():
            merged[name] = prop.value

        # Poin 4: Kelengkapan properti 'style'
        if not use_pep8 and "style" not in seen_props:
            diagnostics.append(
                Diagnostic(
                    "ERROR",
                    f"Blok 'rule {entity}' wajib mendefinisikan properti 'style' ketika tidak menggunakan 'preset pep8'.",
                    line=raw_rule.line,
                )
            )

        # Poin 2: Konsistensi min_length dan max_length
        min_len = merged.get("min_length")
        max_len = merged.get("max_length")
        if min_len is not None and min_len < 1:
            prop_line = seen_props["min_length"].line if "min_length" in seen_props else raw_rule.line
            diagnostics.append(
                Diagnostic(
                    "ERROR",
                    f"Nilai 'min_length' pada 'rule {entity}' harus >= 1 (ditemukan {min_len}).",
                    line=prop_line,
                )
            )
        if max_len is not None and max_len < 1:
            prop_line = seen_props["max_length"].line if "max_length" in seen_props else raw_rule.line
            diagnostics.append(
                Diagnostic(
                    "ERROR",
                    f"Nilai 'max_length' pada 'rule {entity}' harus >= 1 (ditemukan {max_len}).",
                    line=prop_line,
                )
            )
        if (
            min_len is not None
            and max_len is not None
            and min_len >= 1
            and max_len >= 1
            and min_len > max_len
        ):
            diagnostics.append(
                Diagnostic(
                    "ERROR",
                    f"Pada 'rule {entity}', 'min_length' ({min_len}) tidak boleh lebih besar dari 'max_length' ({max_len}).",
                    line=raw_rule.line,
                )
            )

        # Poin 3: Kontradiksi exclude vs forbid (dicek setelah merge dengan preset)
        exclude_set = set(merged.get("exclude", []))
        forbid_set = set(merged.get("forbid", []))
        conflict = sorted(exclude_set & forbid_set)
        if conflict:
            names = ", ".join(repr(n) for n in conflict)
            diagnostics.append(
                Diagnostic(
                    "ERROR",
                    f"Kontradiksi aturan pada 'rule {entity}': nama {names} muncul sekaligus di 'exclude' dan 'forbid'.",
                    line=raw_rule.line,
                )
            )

        # Poin 5: Konsistensi prefix/suffix terhadap style
        style = merged.get("style")
        if style:
            for affix_kind in ("prefix", "suffix"):
                if affix_kind in seen_props:
                    err = _check_affix_style_compatibility(
                        affix_kind, seen_props[affix_kind].value, style
                    )
                    if err:
                        diagnostics.append(
                            Diagnostic(
                                "ERROR",
                                f"Pada 'rule {entity}': {err}",
                                line=seen_props[affix_kind].line or raw_rule.line,
                            )
                        )

        # Poin 6: Penanganan daftar kosong exclude: [] / forbid: []
        if "exclude" in seen_props and len(seen_props["exclude"].value) == 0:
            diagnostics.append(
                Diagnostic(
                    "WARNING",
                    f"Properti 'exclude: []' pada 'rule {entity}' kosong dan tidak memiliki efek.",
                    line=seen_props["exclude"].line or raw_rule.line,
                )
            )
        if "forbid" in seen_props and len(seen_props["forbid"].value) == 0 and not use_pep8:
            diagnostics.append(
                Diagnostic(
                    "WARNING",
                    f"Properti 'forbid: []' pada 'rule {entity}' kosong dan tidak memiliki efek.",
                    line=seen_props["forbid"].line or raw_rule.line,
                )
            )

        # Poin 7: Override gaya non-PEP 8 (valid, hanya catatan warning jika preset pep8 aktif)
        if use_pep8 and "style" in seen_props:
            default_style = PEP8_DEFAULTS[entity]["style"]
            chosen_style = seen_props["style"].value
            if chosen_style != default_style:
                diagnostics.append(
                    Diagnostic(
                        "WARNING",
                        f"Pada 'rule {entity}', style '{chosen_style}' berbeda dari standar PEP 8 ('{default_style}').",
                        line=seen_props["style"].line or raw_rule.line,
                    )
                )

        rule_table[entity] = merged

    return rule_table, diagnostics


# ---------------------------------------------------------------------------
# Tahap 2: Ekstraksi AST Python & Validasi Penamaan (Bagian 6.4)
# ---------------------------------------------------------------------------

def _is_final_annotation(annotation: ast.expr | None) -> bool:
    if annotation is None:
        return False
    if isinstance(annotation, ast.Name):
        return annotation.id == "Final"
    if isinstance(annotation, ast.Attribute):
        return annotation.attr == "Final"
    if isinstance(annotation, ast.Subscript):
        return _is_final_annotation(annotation.value)
    return False


def _extract_target_names(target: ast.expr) -> list[tuple[str, int]]:
    results: list[tuple[str, int]] = []
    if isinstance(target, ast.Name):
        results.append((target.id, target.lineno))
    elif isinstance(target, ast.Attribute):
        if isinstance(target.value, ast.Name) and target.value.id == "self":
            results.append((target.attr, target.lineno))
    elif isinstance(target, (ast.Tuple, ast.List)):
        for elt in target.elts:
            results.extend(_extract_target_names(elt))
    elif isinstance(target, ast.Starred):
        results.extend(_extract_target_names(target.value))
    return results


class EntityExtractor(ast.NodeVisitor):
    """Mengekstrak nama entitas Python beserta jenis dan nomor barisnya."""

    def __init__(self) -> None:
        self.entities: list[IdentifierInfo] = []
        self._scope_stack: list[str] = ["module"]

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self.entities.append(IdentifierInfo(node.name, "class", node.lineno))
        self._scope_stack.append("class")
        self.generic_visit(node)
        self._scope_stack.pop()

    def _visit_function(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        is_method = self._scope_stack[-1] == "class"
        entity_type = "method" if is_method else "function"
        self.entities.append(IdentifierInfo(node.name, entity_type, node.lineno))

        # Ekstrak parameter fungsi/method sebagai variable (kecuali self/cls pada method)
        all_args: list[ast.arg] = (
            list(node.args.posonlyargs)
            + list(node.args.args)
            + list(node.args.kwonlyargs)
        )
        if node.args.vararg:
            all_args.append(node.args.vararg)
        if node.args.kwarg:
            all_args.append(node.args.kwarg)

        for arg in all_args:
            if is_method and arg.arg in ("self", "cls"):
                continue
            self.entities.append(IdentifierInfo(arg.arg, "variable", arg.lineno))

        self._scope_stack.append("function")
        for stmt in node.body:
            self.visit(stmt)
        self._scope_stack.pop()

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self._visit_function(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self._visit_function(node)

    def visit_Assign(self, node: ast.Assign) -> None:
        is_module_scope = self._scope_stack[-1] == "module"
        entity_type = "constant" if is_module_scope else "variable"
        for target in node.targets:
            for name, lineno in _extract_target_names(target):
                self.entities.append(IdentifierInfo(name, entity_type, lineno))
        self.generic_visit(node)

    def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
        is_module_scope = self._scope_stack[-1] == "module"
        is_final = _is_final_annotation(node.annotation)
        entity_type = "constant" if (is_module_scope or is_final) else "variable"
        for name, lineno in _extract_target_names(node.target):
            self.entities.append(IdentifierInfo(name, entity_type, lineno))
        self.generic_visit(node)

    def visit_For(self, node: ast.For) -> None:
        for name, lineno in _extract_target_names(node.target):
            self.entities.append(IdentifierInfo(name, "variable", lineno))
        self.generic_visit(node)

    def visit_AsyncFor(self, node: ast.AsyncFor) -> None:
        for name, lineno in _extract_target_names(node.target):
            self.entities.append(IdentifierInfo(name, "variable", lineno))
        self.generic_visit(node)


def _is_dunder(name: str) -> bool:
    return len(name) >= 4 and name.startswith("__") and name.endswith("__")


def validate_python_source(
    source: str, rule_table: dict[str, dict[str, Any]]
) -> list[Violation]:
    tree = ast.parse(source)
    extractor = EntityExtractor()
    extractor.visit(tree)

    violations: list[Violation] = []

    for info in extractor.entities:
        rule = rule_table.get(info.entity)
        if rule is None:
            continue

        custom_msg: str | None = rule.get("message")

        def make_violation(rule_name: str, default_msg: str) -> Violation:
            return Violation(
                lineno=info.lineno,
                entity=info.entity,
                name=info.name,
                rule=rule_name,
                message=custom_msg or default_msg,
            )

        # 1. Cek forbid
        if info.name in rule.get("forbid", []):
            violations.append(
                make_violation(
                    "forbid",
                    f"Nama '{info.name}' termasuk dalam daftar nama terlarang (forbid).",
                )
            )
            continue

        # 2. Cek exclude
        if info.name in rule.get("exclude", []):
            continue

        # 3. Cek allow_dunder
        if _is_dunder(info.name) and rule.get("allow_dunder", False):
            continue

        # 4. Penanganan allow_leading_underscore
        normalized = info.name
        if info.name.startswith("_"):
            if not rule.get("allow_leading_underscore", True):
                violations.append(
                    make_violation(
                        "allow_leading_underscore",
                        f"Nama '{info.name}' tidak boleh diawali underscore ('_').",
                    )
                )
                continue
            normalized = info.name.lstrip("_")
            if normalized == "":
                continue

        # 5. Cek style
        style = rule.get("style")
        if style and not STYLE_PATTERNS[style].match(normalized):
            violations.append(
                make_violation(
                    "style",
                    f"Nama '{info.name}' tidak sesuai dengan gaya '{style}'.",
                )
            )
            continue

        # 6. Cek prefix dan suffix
        prefix = rule.get("prefix")
        if prefix and not normalized.startswith(prefix):
            violations.append(
                make_violation(
                    "prefix",
                    f"Nama '{info.name}' harus diawali prefix '{prefix}'.",
                )
            )
            continue

        suffix = rule.get("suffix")
        if suffix and not normalized.endswith(suffix):
            violations.append(
                make_violation(
                    "suffix",
                    f"Nama '{info.name}' harus diakhiri suffix '{suffix}'.",
                )
            )
            continue

        # 7. Cek min_length dan max_length
        min_length = rule.get("min_length")
        if min_length is not None and len(normalized) < min_length:
            violations.append(
                make_violation(
                    "min_length",
                    f"Nama '{info.name}' terlalu pendek (panjang {len(normalized)}, minimal {min_length}).",
                )
            )
            continue

        max_length = rule.get("max_length")
        if max_length is not None and len(normalized) > max_length:
            violations.append(
                make_violation(
                    "max_length",
                    f"Nama '{info.name}' terlalu panjang (panjang {len(normalized)}, maksimal {max_length}).",
                )
            )
            continue

    return violations


# ---------------------------------------------------------------------------
# CLI Entry Point
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    arg_parser = argparse.ArgumentParser(
        description="NAPY CONPY - Validator Konvensi Penamaan Python berbasis DSL"
    )
    arg_parser.add_argument("rules_file", type=Path, help="Path ke file aturan DSL")
    arg_parser.add_argument("target_file", type=Path, help="Path ke file Python (.py) target")
    args = arg_parser.parse_args(argv)

    if not args.rules_file.is_file():
        print(f"[ERROR] File aturan DSL tidak ditemukan: {args.rules_file}", file=sys.stderr)
        return 2
    if not args.target_file.is_file():
        print(f"[ERROR] File Python target tidak ditemukan: {args.target_file}", file=sys.stderr)
        return 2

    dsl_text = args.rules_file.read_text(encoding="utf-8")
    try:
        parsed = parse_dsl(dsl_text)
    except (UnexpectedInput, LarkError) as exc:
        print(f"[SYNTAX ERROR] Gagal mem-parse {args.rules_file}:\n{exc}", file=sys.stderr)
        return 1

    rule_table, diagnostics = analyze_dsl(parsed)
    errors = [d for d in diagnostics if d.level == "ERROR"]
    warnings = [d for d in diagnostics if d.level == "WARNING"]

    for w in warnings:
        loc = f" (baris {w.line})" if w.line else ""
        print(f"[WARNING]{loc} {w.message}")

    if errors:
        for e in errors:
            loc = f" (baris {e.line})" if e.line else ""
            print(f"[SEMANTIC ERROR]{loc} {e.message}", file=sys.stderr)
        return 1

    target_source = args.target_file.read_text(encoding="utf-8")
    try:
        violations = validate_python_source(target_source, rule_table)
    except SyntaxError as exc:
        print(f"[PYTHON SYNTAX ERROR] Gagal mem-parse {args.target_file}: {exc}", file=sys.stderr)
        return 1

    if not violations:
        print(f"[OK] Semua penamaan pada '{args.target_file}' sesuai dengan aturan DSL.")
        return 0

    print(f"[GAGAL] Ditemukan {len(violations)} pelanggaran penamaan pada '{args.target_file}':")
    for v in violations:
        print(f"  Baris {v.lineno:>3} | {v.entity:<8} | {v.name} | [{v.rule}] {v.message}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
