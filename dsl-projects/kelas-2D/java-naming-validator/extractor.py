"""Mengambil semua nama yang dideklarasikan di kode Java lewat Tree-sitter."""
from dataclasses import dataclass

import tree_sitter_java
from tree_sitter import Language, Parser

BAHASA = Language(tree_sitter_java.language())

# Node deklarasi yang namanya ada di field "name" -> jenis elemen di DSL.
# Record diperlakukan sebagai class, annotation type sebagai interface.
JENIS = {
    "class_declaration": "class",
    "record_declaration": "class",
    "interface_declaration": "interface",
    "annotation_type_declaration": "interface",
    "enum_declaration": "enum",
    "enum_constant": "enum_constant",
    "method_declaration": "method",
    "annotation_type_element_declaration": "method",
    "constructor_declaration": "constructor",
    "compact_constructor_declaration": "constructor",
    "formal_parameter": "parameter",
    "catch_formal_parameter": "parameter",
    "enhanced_for_statement": "local_variable",
    "resource": "local_variable",
    "instanceof_expression": "local_variable",
}
TIPE = {"class", "interface", "enum"}


class JavaSyntaxError(Exception):
    pass


@dataclass
class Nama:
    teks: str
    jenis: str
    baris: int
    kelas: str = None  # nama tipe yang memuatnya, dipakai R15


def _jenis_field(node):
    """static final -> constant, selain itu field biasa."""
    modifier = {m.type for c in node.children if c.type == "modifiers" for m in c.children}
    return "constant" if {"static", "final"} <= modifier else "field"


def _identifier(node):
    """Semua identifier di bawah node, urut dari kiri (untuk nama package)."""
    if node.type == "identifier":
        return [node]
    return [i for c in node.children for i in _identifier(c)]


def _deklarasi(node):
    """Hasilkan (node nama, jenis) yang dideklarasikan langsung oleh node ini."""
    t = node.type
    if t in JENIS:
        # Field "name" bisa kosong, misalnya pada o instanceof String tanpa variabel.
        return [(node.child_by_field_name("name"), JENIS[t])]
    if t == "package_declaration":
        bagian = [c for c in node.children if c.type in ("identifier", "scoped_identifier")]
        return [(i, "package") for c in bagian for i in _identifier(c)]
    if t in ("field_declaration", "constant_declaration", "local_variable_declaration"):
        # constant_declaration = field di interface, otomatis static final (JLS 9.3).
        jenis = {"constant_declaration": "constant",
                 "local_variable_declaration": "local_variable"}.get(t) or _jenis_field(node)
        return [(d.child_by_field_name("name"), jenis)
                for d in node.children_by_field_name("declarator")]
    if t == "spread_parameter":  # int... angka
        return [(c.child_by_field_name("name"), "parameter")
                for c in node.children if c.type == "variable_declarator"]
    if t == "type_parameter":
        return [(c, "type_variable") for c in node.children if c.type == "type_identifier"]
    if t == "inferred_parameters":  # (a, b) -> ...
        return [(c, "parameter") for c in node.children]
    if t == "lambda_expression":  # a -> ...
        return [(node.child_by_field_name("parameters"), "parameter")]
    if t in ("record_pattern_component", "type_pattern"):
        return [(c, "local_variable") for c in node.children[-1:]]
    return []


def _posisi_error(akar):
    tumpukan = [akar]
    while tumpukan:
        node = tumpukan.pop()
        if node.is_error or node.is_missing:
            return node.start_point[0] + 1
        tumpukan.extend(c for c in reversed(node.children) if c.has_error or c.is_missing)
    return 1


def ekstrak(teks):
    """Kembalikan daftar Nama, urut sesuai posisi di kode."""
    akar = Parser(BAHASA).parse(teks.encode("utf-8")).root_node
    if akar.has_error:
        raise JavaSyntaxError(f"baris {_posisi_error(akar)}: kode Java tidak bisa di-parse")

    hasil = []
    tumpukan = [(akar, None)]  # stack, bukan rekursi, supaya ekspresi panjang aman
    while tumpukan:
        node, kelas = tumpukan.pop()
        for simpul, jenis in _deklarasi(node):
            # Unnamed variable "_" bukan identifier di Tree-sitter, jadi ikut terlewati.
            if simpul is None or simpul.type not in ("identifier", "type_identifier"):
                continue
            hasil.append((simpul.start_byte,
                          Nama(simpul.text.decode("utf-8"), jenis, simpul.start_point[0] + 1, kelas)))
        if JENIS.get(node.type) in TIPE:
            kelas = node.child_by_field_name("name").text.decode("utf-8")
        tumpukan.extend((c, kelas) for c in node.children)
    return [nama for _, nama in sorted(hasil, key=lambda h: h[0])]
