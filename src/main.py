from lexer import lexer
from parser import parser
from interpreter import interpreter

code = input(">>")
interpreter(parser(lexer(code)))