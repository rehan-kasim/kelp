from multiprocessing import Value

from lexer import lexer

def parse_value(tokens,i,n,where):
    if i >= n or tokens[i][0] not in ('STRING','NUMBER','IDENT'):
        raise SyntaxError(f"Error : Expected a String, number or variable {where}")

    value = {'kind':tokens[i][0],'value': tokens[i][1]}
    return value, i + 1

def parser(tokens):

    i = 0
    n = len(tokens)
    statements = []

    while i < n:
        if tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'print':
            i += 1

            if i >= n or tokens[i][0] != 'L_BRACKET':
                raise SyntaxError("Error : Expected a '(' after print statements")
            i +=1

            value, i = parse_value(tokens, i, n, "after '('")

            if i >= n  or tokens[i][0] != 'R_BRACKET':
                raise SyntaxError("Error : Expected ')' after a String")
            i += 1

            statements.append({'type': 'PRINT' , 'value' : value     })

        elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'let':
            i += 1

            if i >= n or tokens[i][0] != 'IDENT':
                raise SyntaxError("Error : Expected a variable name after 'let'")
            name = tokens[i][1]
            i += 1

            if i >= n or tokens[i][0] != 'EQUALS':
                raise SyntaxError(f"Error : Expected '=' after '{name}'")

            i += 1
            value, i = parse_value(tokens, i, n, "after '='")

            statements.append({'type':'LET','name': name,'value' : value})
        else :
            raise SyntaxError(f"Error : Unexpected Token {tokens[i]}")

    return statements

if __name__ == '__main__':
    print(parser(lexer('let age = 25\nprint(age)')))
