from pathlib import Path
from lark import Lark
from lark.exceptions import UnexpectedInput


# Menentukan lokasi file grammar
BASE_DIR = Path(__file__).resolve().parent.parent
GRAMMAR_PATH = BASE_DIR / "dsl" / "grammar_select_where.lark"


class SQLParser:

    def __init__(self):
        # Membaca file grammar
        with open(GRAMMAR_PATH, "r", encoding="utf-8") as file:
            grammar = file.read()

        # Membuat parser berdasarkan grammar Lark
        self.parser = Lark(
            grammar,
            parser="lalr",
            lexer="contextual"
        )

    def parse(self, query):
        try:
            # Memproses query SQL
            tree = self.parser.parse(query)

            return {
                "valid": True,
                "tree": tree,
                "error": None
            }

        except UnexpectedInput as error:
            return {
                "valid": False,
                "tree": None,
                "error": str(error)
            }


if __name__ == "__main__":
    sql_parser = SQLParser()

    query = """
    SELECT nama, umur
    FROM mahasiswa
    WHERE umur >= 18;
    """

    result = sql_parser.parse(query)

    if result["valid"]:
        print("Query berhasil diproses!")
        print(result["tree"].pretty())
    else:
        print("Query tidak valid!")
        print(result["error"])
