"""Java Naming Convention DSL - Kerangka awal untuk Evaluasi Kemajuan Minggu 1.

Modul ini memuat definisi grammar Lark untuk memverifikasi kompilasi LALR(1).
Implementasi Transformer, analisis semantik dua tahap, dan mesin validasi
aturan penamaan Java dijadwalkan pada Minggu 2.
"""

from pathlib import Path
from lark import Lark

GRAMMAR_PATH = Path(__file__).resolve().parent / "grammar.lark"


def load_parser() -> Lark:
    """Memuat berkas grammar.lark menggunakan parser LALR(1) dari Lark."""
    return Lark.open(str(GRAMMAR_PATH), parser="lalr", propagate_positions=True)


def analyze_policy_semantics(tree):
    """TODO Minggu 2: Validasi konsistensi internal blok policy (aturan PS01-PS05)."""
    raise NotImplementedError("Analisis semantik policy dijadwalkan pada Minggu 2.")


def validate_java_declarations(tree, policies):
    """TODO Minggu 2: Validasi deklarasi Java dan scoped symbol table (aturan JN01-JN10)."""
    raise NotImplementedError("Validasi deklarasi Java dijadwalkan pada Minggu 2.")


def main() -> None:
    """Memverifikasi bahwa grammar.lark berhasil dimuat tanpa galat LALR(1)."""
    load_parser()
    print("Status Minggu 1: grammar.lark berhasil dimuat dengan parser LALR(1).")
    print("Tahap analisis semantik dan validasi aturan penamaan dijadwalkan pada Minggu 2.")


if __name__ == "__main__":
    main()
