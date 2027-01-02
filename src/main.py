import sys
import os

from errors import KelpRuntimeError
from lexer import lexer
from parser import parser
from interpreter import interpreter
    
def run(code, path):
    try:
        tokens = lexer(code)
        statements = parser(tokens)
        interpreter(statements, os.path.dirname(os.path.abspath(path)))
    except SyntaxError as error:
        print(f"Kelp SyntaxError {error}")
    except KelpRuntimeError as error:
        print(f"Kelp RuntimeError {error}")
    except KeyboardInterrupt:
        print("\n Stopped")

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <file.kelp>")
        return

    path = sys.argv[1]

    if not path.endswith('.kelp'):
        print("Error : Kelp files must end with .kelp")
        return
    try:
        with open(path,'r', encoding = 'utf-8') as f:
            code = f.read()
    except FileNotFoundError:
        print(f"Error : File {path} not found")
        return
    
    run(code, path)

if __name__ == '__main__':
    main()