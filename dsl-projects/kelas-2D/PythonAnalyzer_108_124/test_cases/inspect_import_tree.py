import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from main import create_python_parser


source_code = """
import utils
import pandas as pd

from services import user
from services import user, admin as a

from . import helper
from ..package import module
"""

parser = create_python_parser()
tree = parser.parse(source_code.encode("utf-8"))


def print_tree(node, source_code, depth=0):
    indentation = "    " * depth
    node_text = source_code[node.start_byte:node.end_byte]

    print(f"{indentation}{node.type}: {node_text!r}")

    for child in node.children:
        print_tree(child, source_code, depth + 1)


print_tree(tree.root_node, source_code)
