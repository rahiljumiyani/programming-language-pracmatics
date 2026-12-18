import sys
from lark import Lark

parser = Lark.open("grammar.lark", parser="lalr")
with open(sys.argv[1], encoding="utf-8") as f:
    print(parser.parse(f.read()).pretty())