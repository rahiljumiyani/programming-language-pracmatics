import sys
import json
from pathlib import Path

from lark import Lark, UnexpectedInput


BASE_DIR = Path(__file__).resolve().parent
GRAMMAR_FILE = BASE_DIR / "grammar.lark"


def load_grammar():
    """Membaca grammar PyDepSpec dari file grammar.lark."""
    try:
        with open(GRAMMAR_FILE, "r", encoding="utf-8") as file:
            grammar = file.read()

        return Lark(grammar, parser="lalr", start="start")

    except FileNotFoundError:
        print("Error: File grammar.lark tidak ditemukan.")
        sys.exit(1)


def parse_config(config_path):
    """Membaca dan mem-parsing file konfigurasi PyDepSpec."""
    parser = load_grammar()

    try:
        with open(config_path, "r", encoding="utf-8") as file:
            config_text = file.read()

        parse_tree = parser.parse(config_text)

        print("Konfigurasi PyDepSpec berhasil diparsing.")
        print("\nParse Tree:")
        print(parse_tree.pretty())

        return parse_tree

    except FileNotFoundError:
        print(f"Error: File konfigurasi '{config_path}' tidak ditemukan.")
        return None

    except UnexpectedInput as error:
        print("Error: Sintaks konfigurasi PyDepSpec tidak valid.")
        print(error)
        return None


def main():
    if len(sys.argv) != 2:
        print("Penggunaan:")
        print("python main.py <file_konfigurasi>")
        return

    config_path = Path(sys.argv[1])

    if not config_path.is_absolute():
        config_path = Path.cwd() / config_path

    parse_config(config_path)


if __name__ == "__main__":
    main()
