import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from main import create_python_parser, extract_imports_structured


class TestStructuredImportExtraction(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.base_path = Path(self.temp_dir.name)
        self.parser = create_python_parser()

    def tearDown(self):
        self.temp_dir.cleanup()

    def extract_from_source(self, source_code):
        file_path = self.base_path / "sample.py"
        source_code = textwrap.dedent(source_code).lstrip()
        file_path.write_bytes(source_code.encode("utf-8"))

        return extract_imports_structured(file_path, self.parser)

    def test_simple_import(self):
        imports = self.extract_from_source("import utils")

        self.assertEqual(imports, [
            {
                "type": "import",
                "module": "utils",
                "alias": None,
                "level": 0
            }
        ])

    def test_import_with_alias(self):
        imports = self.extract_from_source("import pandas as pd")

        self.assertEqual(imports, [
            {
                "type": "import",
                "module": "pandas",
                "alias": "pd",
                "level": 0
            }
        ])

    def test_from_import_multiple_names(self):
        imports = self.extract_from_source(
            "from services import user, admin as a"
        )

        self.assertEqual(imports, [
            {
                "type": "from_import",
                "module": "services",
                "names": [
                    {"name": "user", "alias": None},
                    {"name": "admin", "alias": "a"}
                ],
                "level": 0
            }
        ])

    def test_relative_import(self):
        imports = self.extract_from_source(
            "from . import helper"
        )

        self.assertEqual(imports, [
            {
                "type": "from_import",
                "module": "",
                "names": [
                    {"name": "helper", "alias": None}
                ],
                "level": 1
            }
        ])

    def test_nested_relative_import(self):
        imports = self.extract_from_source(
            "from ..package import module"
        )

        self.assertEqual(imports, [
            {
                "type": "from_import",
                "module": "package",
                "names": [
                    {"name": "module", "alias": None}
                ],
                "level": 2
            }
        ])



    def test_multiple_import(self):
        imports = self.extract_from_source("import os, sys")

        self.assertEqual(imports, [
            {
                "type": "import",
                "module": "os",
                "alias": None,
                "level": 0
            },
            {
                "type": "import",
                "module": "sys",
                "alias": None,
                "level": 0
            }
        ])

    def test_dotted_module_import(self):
        imports = self.extract_from_source(
            "import package.utils"
        )

        self.assertEqual(imports, [
            {
                "type": "import",
                "module": "package.utils",
                "alias": None,
                "level": 0
            }
        ])

    def test_wildcard_import(self):
        imports = self.extract_from_source(
            "from package import *"
        )

        self.assertEqual(imports, [
            {
                "type": "from_import",
                "module": "package",
                "names": [
                    {"name": "*", "alias": None}
                ],
                "level": 0
            }
        ])

    def test_multiline_from_import(self):
        source = """
        from package import (
            user,
            admin,
        )
        """

        imports = self.extract_from_source(source)

        self.assertEqual(imports, [
            {
                "type": "from_import",
                "module": "package",
                "names": [
                    {"name": "user", "alias": None},
                    {"name": "admin", "alias": None}
                ],
                "level": 0
            }
        ])

    def test_nested_import(self):
        source = """
        def load_user():
            import services.user

        class UserService:
            def load(self):
                from services import admin
        """

        imports = self.extract_from_source(source)

        self.assertEqual(imports, [
            {
                "type": "import",
                "module": "services.user",
                "alias": None,
                "level": 0
            },
            {
                "type": "from_import",
                "module": "services",
                "names": [
                    {"name": "admin", "alias": None}
                ],
                "level": 0
            }
        ])

if __name__ == "__main__":
    unittest.main()
