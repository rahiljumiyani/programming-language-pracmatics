import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from main import create_python_parser, extract_imports_structured, resolve_imports_structured


class TestStructuredResolver(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.root_path = Path(self.temp_dir.name)

        # Membuat struktur project contoh.
        (self.root_path / "main.py").write_text(
            "import utils\n"
            "from services import user\n",
            encoding="utf-8"
        )

        (self.root_path / "utils.py").write_text(
            "# Utility module\n",
            encoding="utf-8"
        )

        services = self.root_path / "services"
        services.mkdir()

        (services / "__init__.py").write_text(
            "# Package initialization\n",
            encoding="utf-8"
        )

        (services / "user.py").write_text(
            "from . import helper\n",
            encoding="utf-8"
        )

        (services / "helper.py").write_text(
            "# Helper module\n",
            encoding="utf-8"
        )

        self.parser = create_python_parser()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_import_local_module(self):
        source_file = self.root_path / "main.py"
        imports = extract_imports_structured(source_file, self.parser)

        dependencies = resolve_imports_structured(
            imports, self.root_path, source_file
        )

        self.assertIn((self.root_path / "utils.py").resolve(), dependencies)

    def test_import_submodule_from_package(self):
        source_file = self.root_path / "main.py"
        imports = extract_imports_structured(source_file, self.parser)

        dependencies = resolve_imports_structured(
            imports, self.root_path, source_file
        )

        self.assertIn(
            (self.root_path / "services" / "user.py").resolve(),
            dependencies
        )

    def test_relative_import(self):
        source_file = self.root_path / "services" / "user.py"
        imports = extract_imports_structured(source_file, self.parser)

        dependencies = resolve_imports_structured(
            imports, self.root_path, source_file
        )

        self.assertIn(
            (self.root_path / "services" / "helper.py").resolve(),
            dependencies
        )

    def test_external_module_is_ignored(self):
        source_file = self.root_path / "main.py"

        source_file.write_text(
            "import pandas\n",
            encoding="utf-8"
        )

        imports = extract_imports_structured(source_file, self.parser)

        dependencies = resolve_imports_structured(
            imports, self.root_path, source_file
        )

        self.assertNotIn(
            (self.root_path / "pandas.py").resolve(),
            dependencies
        )

    def test_nested_relative_import(self):
        services = self.root_path / "services"
        shared = services / "shared"
        sub = services / "sub"

        shared.mkdir(parents=True)
        sub.mkdir(parents=True)

        (shared / "__init__.py").write_text(
            "# Shared package\n", encoding="utf-8"
        )
        (shared / "helper.py").write_text(
            "# Helper module\n", encoding="utf-8"
        )
        (sub / "__init__.py").write_text(
            "# Sub package\n", encoding="utf-8"
        )

        source_file = sub / "user.py"
        source_file.write_text(
            "from ..shared import helper\n",
            encoding="utf-8"
        )

        imports = extract_imports_structured(
            source_file, self.parser
        )

        dependencies = resolve_imports_structured(
            imports, self.root_path, source_file
        )

        self.assertIn(
            (shared / "helper.py").resolve(),
            dependencies
        )

    def test_relative_import_from_init_file(self):
        source_file = self.root_path / "services" / "__init__.py"

        source_file.write_text(
            "from . import user\n",
            encoding="utf-8"
        )

        imports = extract_imports_structured(
            source_file, self.parser
        )

        dependencies = resolve_imports_structured(
            imports, self.root_path, source_file
        )

        self.assertIn(
            (self.root_path / "services" / "user.py").resolve(),
            dependencies
        )

if __name__ == "__main__":
    unittest.main()
