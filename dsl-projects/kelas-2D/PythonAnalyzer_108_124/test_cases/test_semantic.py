import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import json
from main import validate_semantics, load_grammar, extract_config


class TestSemanticAnalysis(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.base_path = Path(self.temp_dir.name)

        self.root_dir = self.base_path / "my_python_app"
        self.root_dir.mkdir()

        self.config_path = self.base_path / "example.pds"

        self.config = {
            "project": "my_python_app",
            "root": str(self.root_dir),
            "include": ["**/*.py"],
            "exclude": [],
            "output": {
                "json": "./reports/dependencies.json",
                "graph": "./reports/dependencies.html"
            }
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_valid_configuration(self):
        errors = validate_semantics(self.config, self.config_path)
        self.assertEqual(errors, [])

    def test_empty_project_name(self):
        self.config["project"] = "   "
        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("Nama proyek" in e for e in errors))

    def test_empty_root(self):
        self.config["root"] = ""
        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("root" in e.lower() for e in errors))

    def test_root_not_found(self):
        self.config["root"] = str(self.base_path / "missing")
        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("tidak ditemukan" in e for e in errors))

    def test_root_is_file(self):
        file_path = self.base_path / "not_a_directory.txt"
        file_path.write_text("test")
        self.config["root"] = str(file_path)

        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("bukan direktori" in e for e in errors))

    def test_empty_include(self):
        self.config["include"] = []
        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("include" in e for e in errors))

    def test_duplicate_include(self):
        self.config["include"] = ["**/*.py", "**/*.py"]
        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("duplikat" in e for e in errors))

    def test_invalid_json_extension(self):
        self.config["output"]["json"] = "./reports/result.txt"
        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("JSON" in e for e in errors))

    def test_invalid_graph_extension(self):
        self.config["output"]["graph"] = "./reports/result.txt"
        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("graph" in e for e in errors))

    def test_same_output_path(self):
        self.config["output"]["json"] = "./reports/result.json"
        self.config["output"]["graph"] = "./reports/result.json"

        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(any("tidak boleh sama" in e for e in errors))


    
    def test_missing_exclude_is_valid(self):
        config_text = f'''
        project "my_python_app" {{
            root = {json.dumps(str(self.root_dir))}
            include = ["**/*.py"]
            output {{
                json = "./reports/dependencies.json"
                graph = "./reports/dependencies.html"
            }}
        }}
        '''

        parser = load_grammar()
        parse_tree = parser.parse(config_text)
        config = extract_config(parse_tree)

        self.assertEqual(config["exclude"], [])

        errors = validate_semantics(config, self.config_path)
        self.assertEqual(errors, [])

    def test_empty_include_pattern(self):
        self.config["include"] = [""]

        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(
            any("include" in e.lower() and "kosong" in e.lower()
                for e in errors)
        )

    def test_whitespace_exclude_pattern(self):
        self.config["exclude"] = ["   "]

        errors = validate_semantics(self.config, self.config_path)
        self.assertTrue(
            any("exclude" in e.lower() and "kosong" in e.lower()
                for e in errors)
        )


if __name__ == "__main__":
    unittest.main()
