import sys
import tempfile
import unittest
import textwrap
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from main import create_python_parser, extract_imports


class TestImportExtraction(unittest.TestCase):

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

        return extract_imports(file_path, self.parser)

    def test_simple_import(self):
        source = """ import utils """
        imports = self.extract_from_source(source)

        self.assertEqual(imports, ["import utils"])

    def test_from_import(self):
        source = """ from services import user """
        imports = self.extract_from_source(source)

        self.assertEqual(imports, ["from services import user"])

    def test_ignore_comments_and_strings(self):
        source = '''
        # import fake_module

        message = "import another_fake_module"

        # from fake_package import fake_module

        import utils
        '''
        imports = self.extract_from_source(source)

        self.assertEqual(imports, ["import utils"])

    def test_multiline_import(self):
        source = """
        from services import (
            user,
            admin,
        )
        """
        imports = self.extract_from_source(source)

        self.assertEqual(
            imports,
            ["from services import (\n    user,\n    admin,\n)"]
        )


if __name__ == "__main__":
    unittest.main()
