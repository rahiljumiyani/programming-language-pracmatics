import re
import sys
import json
from pathlib import Path

from lark import Lark, UnexpectedInput
import tree_sitter_python
from tree_sitter import Language, Parser


BASE_DIR = Path(__file__).resolve().parent
GRAMMAR_FILE = BASE_DIR / "grammar.lark"


def load_grammar():
    """Membaca grammar PyDepSpec dan membuat parser."""
    try:
        grammar = GRAMMAR_FILE.read_text(encoding="utf-8")
        return Lark(grammar, parser="lalr", start="start")
    except FileNotFoundError:
        print("Error: File grammar.lark tidak ditemukan.")
        sys.exit(1)


def get_string(node):
    """Mengambil nilai string dari node grammar."""
    return json.loads(str(node.children[0]))


def get_string_list(node):
    """Mengambil seluruh elemen dari string_list."""
    return [json.loads(str(token)) for token in node.children]


def extract_config(parse_tree):
    """Mengubah parse tree menjadi struktur konfigurasi Python."""
    project_node = next(parse_tree.find_data("project_decl"))
    root_node = next(parse_tree.find_data("root_decl"))
    include_node = next(parse_tree.find_data("include_decl"))
    output_node = next(parse_tree.find_data("output_decl"))

    exclude_nodes = list(parse_tree.find_data("exclude_decl"))
    json_node = next(output_node.find_data("json_decl"))
    graph_node = next(output_node.find_data("graph_decl"))

    return {
        "project": json.loads(str(project_node.children[0])),
        "root": get_string(root_node),
        "include": get_string_list(
            next(include_node.find_data("string_list"))
        ),
        "exclude": (
            get_string_list(
                next(exclude_nodes[0].find_data("string_list"))
            )
            if exclude_nodes else []
        ),
        "output": {
            "json": get_string(json_node),
            "graph": get_string(graph_node),
        },
    }


def validate_semantics(config, config_path):
    """Memeriksa aturan semantik konfigurasi PyDepSpec."""
    errors = []

    if not config["project"].strip():
        errors.append("Nama proyek tidak boleh kosong.")

    if not config["root"].strip():
        errors.append("Direktori root tidak boleh kosong.")
    else:
        root_path = Path(config["root"])

        if not root_path.is_absolute():
            root_path = config_path.parent / root_path

        if not root_path.exists():
            errors.append(
                f"Direktori root tidak ditemukan: {root_path}"
            )
        elif not root_path.is_dir():
            errors.append(
                f"Root bukan direktori: {root_path}"
            )

    if not config["include"]:
        errors.append("Daftar include wajib berisi minimal satu pola.")

    for field in ("include", "exclude"):
        patterns = config[field]

        for pattern in patterns:
            if not pattern.strip():
                errors.append(
                    f"Pola pada daftar {field} tidak boleh kosong."
                )

        if len(patterns) != len(set(patterns)):
            errors.append(
                f"Daftar {field} mengandung pola duplikat."
            )

    json_path = Path(config["output"]["json"])
    graph_path = Path(config["output"]["graph"])

    if json_path.suffix.lower() != ".json":
        errors.append("Output JSON harus menggunakan ekstensi .json.")

    if graph_path.suffix.lower() != ".html":
        errors.append("Output graph harus menggunakan ekstensi .html.")

    if not json_path.is_absolute():
        json_path = config_path.parent / json_path

    if not graph_path.is_absolute():
        graph_path = config_path.parent / graph_path

    if json_path.resolve() == graph_path.resolve():
        errors.append("Lokasi output JSON dan graph tidak boleh sama.")

    return errors


def resolve_root(config, config_path):
    """Mengubah root menjadi path absolut."""
    root_path = Path(config["root"])

    if not root_path.is_absolute():
        root_path = config_path.parent / root_path

    return root_path.resolve()


def find_python_files(config, config_path):
    """Menemukan file Python berdasarkan pola include dan exclude."""
    root_path = resolve_root(config, config_path)

    if not root_path.is_dir():
        return []

    included_files = set()

    # Mengumpulkan file berdasarkan pola include.
    for pattern in config["include"]:
        for file_path in root_path.glob(pattern):
            if file_path.is_file() and file_path.suffix == ".py":
                included_files.add(file_path.resolve())

    excluded_files = set()

    # Mengumpulkan file berdasarkan pola exclude.
    for pattern in config["exclude"]:
        for file_path in root_path.glob(pattern):
            if file_path.is_file():
                excluded_files.add(file_path.resolve())

    return sorted(included_files - excluded_files)


def create_python_parser():
    """Membuat parser Tree-sitter untuk bahasa Python."""
    language = Language(tree_sitter_python.language())
    return Parser(language)


def extract_imports(file_path, parser):
    """Mengambil import dan from-import dari file Python."""
    source_code = file_path.read_bytes()
    tree = parser.parse(source_code)

    imports = []

    def visit(node):
        if node.type in (
            "import_statement",
            "import_from_statement"
        ):
            imports.append(
                source_code[node.start_byte:node.end_byte].decode("utf-8")
            )

        for child in node.children:
            visit(child)

    visit(tree.root_node)

    return imports

def extract_imports_structured(file_path, parser):
    """Mengambil import Python dalam bentuk data terstruktur."""
    source_code = file_path.read_bytes()
    tree = parser.parse(source_code)

    imports = []

    def get_text(node):
        return source_code[node.start_byte:node.end_byte].decode("utf-8")

    def parse_import_item(node):
        """Mengambil nama import dan alias jika tersedia."""
        if node.type == "aliased_import":
            children = node.named_children

            return {
                "name": get_text(children[0]),
                "alias": get_text(children[1])
            }

        return {
            "name": get_text(node),
            "alias": None
        }

    def visit(node):
        if node.type == "import_statement":
            for child in node.named_children:
                if child.type in ("dotted_name", "aliased_import"):
                    item = parse_import_item(child)

                    imports.append({
                        "type": "import",
                        "module": item["name"],
                        "alias": item["alias"],
                        "level": 0
                    })

        elif node.type == "import_from_statement":
            children = node.named_children

            if not children:
                return

            module_node = children[0]
            module_text = get_text(module_node)

            level = 0

            if module_node.type == "relative_import":
                level = len(module_text) - len(module_text.lstrip("."))
                module_text = module_text[level:]

            imported_names = [
                parse_import_item(child)
                for child in children[1:]
            ]

            imports.append({
                "type": "from_import",
                "module": module_text,
                "names": imported_names,
                "level": level
            })

        for child in node.children:
            visit(child)

    visit(tree.root_node)

    return imports


def resolve_module(module_name, root_path):
    """Mencari file Python yang sesuai dengan nama modul."""
    module_path = root_path.joinpath(*module_name.split("."))

    candidates = [
        module_path.with_suffix(".py"),
        module_path / "__init__.py",
    ]

    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()

    return None


def resolve_imports(import_statements, root_path):
    """Mengubah pernyataan import menjadi path file internal."""
    dependencies = set()

    for statement in import_statements:
        statement = statement.strip()

        # Menangani: import module atau import module.submodule
        if statement.startswith("import "):
            imported_modules = statement[len("import "):]

            for item in imported_modules.split(","):
                module_name = item.strip().split(" as ")[0].strip()

                target = resolve_module(module_name, root_path)

                if target:
                    dependencies.add(target)

        # Menangani: from package import module
        elif statement.startswith("from "):
            match = re.match(
                r"from\s+([\w.]+)\s+import\s+(.+)",
                statement,
                re.DOTALL,
            )

            if not match:
                continue

            module_name = match.group(1)
            imported_names = match.group(2)

            # Menghapus tanda kurung pada multiline import.
            imported_names = imported_names.strip().strip("()")

            base_module = resolve_module(module_name, root_path)

            if base_module:
                dependencies.add(base_module)

            # Memeriksa apakah nama yang diimpor merupakan submodul.
            for item in imported_names.split(","):
                imported_name = item.strip().split(" as ")[0].strip()

                if not imported_name or imported_name == "*":
                    continue

                if not imported_name.isidentifier():
                    continue

                full_module_name = f"{module_name}.{imported_name}"
                target = resolve_module(full_module_name, root_path)

                if target:
                    dependencies.add(target)

    return dependencies

def resolve_imports_structured(import_statements, root_path, source_file):
    """Mengubah structured import menjadi path file internal project."""
    root_path = Path(root_path).resolve()
    source_file = Path(source_file).resolve()

    dependencies = set()

    def add_dependency(module_name):
        if not module_name:
            return

        target = resolve_module(module_name, root_path)

        if target and target != source_file:
            dependencies.add(target)

    def resolve_relative_module(module_name, level):
        """
        Mengubah relative import menjadi nama modul absolut
        berdasarkan lokasi file yang melakukan import.
        """
        source_module = source_file.relative_to(root_path).with_suffix("")
        parts = list(source_module.parts)

        # File __init__.py dianggap sebagai bagian package,
        # sedangkan file Python biasa bukan bagian package.
        if parts[-1] == "__init__":
            package_parts = parts[:-1]
        else:
            package_parts = parts[:-1]

        # level 1 berarti package saat ini.
        # level 2 berarti naik satu package.
        remove_count = level - 1

        if remove_count > len(package_parts):
            return None

        if remove_count:
            package_parts = package_parts[:-remove_count]

        if module_name:
            package_parts.extend(module_name.split("."))

        return ".".join(package_parts)

    for statement in import_statements:
        import_type = statement.get("type")
        module_name = statement.get("module", "")
        level = statement.get("level", 0)

        if import_type == "import":
            add_dependency(module_name)

        elif import_type == "from_import":
            if level > 0:
                module_name = resolve_relative_module(module_name, level)

            if module_name is None:
                continue

            # Cari package atau modul dasar.
            add_dependency(module_name)

            # Cari kemungkinan submodul dari nama yang diimpor.
            for item in statement.get("names", []):
                imported_name = item.get("name")

                if not imported_name or imported_name == "*":
                    continue

                if not imported_name.isidentifier():
                    continue

                full_module_name = (
                    f"{module_name}.{imported_name}"
                    if module_name
                    else imported_name
                )

                add_dependency(full_module_name)

    return dependencies

def build_dependency_graph(config, config_path):
    """Membangun graph dependency antarfile Python."""
    files = find_python_files(config, config_path)
    parser = create_python_parser()
    root_path = resolve_root(config, config_path)

    graph = {}

    for file_path in files:
        relative_path = file_path.relative_to(root_path).as_posix()

        # Mengambil import dalam bentuk terstruktur.
        import_statements = extract_imports_structured(
            file_path, parser
        )

        # Mencari file internal yang menjadi dependency.
        resolved_dependencies = resolve_imports_structured(
            import_statements,
            root_path,
            file_path,
        )

        graph[relative_path] = sorted(
            dependency.relative_to(root_path).as_posix()
            for dependency in resolved_dependencies
            if dependency != file_path.resolve()
        )

    return graph


def analyze_dependencies(config, config_path):
    """Menganalisis import seluruh file Python yang ditemukan."""
    files = find_python_files(config, config_path)
    parser = create_python_parser()

    results = {}

    for file_path in files:
        relative_path = file_path.relative_to(
            resolve_root(config, config_path)
        ).as_posix()

        results[relative_path] = extract_imports_structured(
            file_path, parser
        )

    return results

def parse_config(config_path):
    """Mem-parsing dan memvalidasi konfigurasi PyDepSpec."""
    parser = load_grammar()

    try:
        config_text = config_path.read_text(encoding="utf-8")
        parse_tree = parser.parse(config_text)

        print("Sintaks konfigurasi berhasil diparsing.")

        config = extract_config(parse_tree)
        errors = validate_semantics(config, config_path)

        if errors:
            print("\nValidasi semantik gagal:")

            for error in errors:
                print(f"- {error}")

            return

        print("Validasi semantik berhasil.")

        dependency_graph = build_dependency_graph(config, config_path)

        print("\nHasil dependency graph:")
        print(json.dumps(dependency_graph, indent=4))

        print("\nHasil konfigurasi:")
        print(json.dumps(config, indent=4))

    except FileNotFoundError as error:
        print(f"Error: File tidak ditemukan: {error}")

    except UnexpectedInput as error:
        print("Error: Sintaks konfigurasi tidak valid.")
        print(error)

    except (StopIteration, IndexError, ValueError) as error:
        print(f"Error saat membaca struktur konfigurasi: {error}")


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
