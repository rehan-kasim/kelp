from parser import parser

def interpreter(statements):
    for stmt in statements:
        if stmt['type'] == 'PRINT':
            print(stmt['value'])