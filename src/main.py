import sys


from lexer import lexer
from parser import parser
from interpreter import interpreter
from errors import KelpRuntimeError

def run(code):
    try:
        tokens = lexer(code)
        statements = parser(tokens)
        interpreter(statements)
        
    except SyntaxError as error:
        print(f"Kelp SyntaxError {error}")
    except KelpRuntimeError as error:
        print(f"Kelp RuntimeError {error}")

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
    
    run(code)

if __name__ == '__main__':
    main()