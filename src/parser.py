from lexer import lexer

def parse_comparisons(tokens, i, n):
    left, i = parse_expression(tokens, i, n)
    if i < n and tokens[i][0] in ('EQUAL_EQUAL','NOT_EQUAL','LESS','GREATER','LESS_EQUAL','GREATER_EQUAL'):
        op = tokens[i][1]
        i += 1
        right, i = parse_expression(tokens, i, n)
        left = {'kind':'COMPARE', 'op':op, 'left':left, 'right':right}
    return left, i
            

def parse_or(tokens, i, n):
    left, i = parse_and(tokens, i, n)
    while i < n and tokens[i][0] == 'OR':
        op = tokens[i][1]
        i += 1
        right, i = parse_and(tokens, i, n)
        left = {'kind':'LOGICAL', 'op':op, 'left':left, 'right' : right}
    return left, i

def parse_and(tokens, i, n):
    left, i = parse_not(tokens, i, n)
    while i < n and tokens[i][0] == 'AND':
        op = tokens[i][1]
        i += 1
        right, i = parse_not(tokens, i, n)
        left = {'kind' : 'LOGICAL', 'op' : op, 'left' : left, 'right' : right}
    return left, i
    
def parse_not(tokens, i, n):
    if i < n and tokens[i][0] == 'NOT':
        i += 1
        operand, i = parse_not(tokens, i, n)
        return {'kind': 'UNARY', 'op': 'not', 'operand': operand}, i
    return parse_comparisons(tokens, i, n)

def parse_expression(tokens, i, n):
    left, i = parse_term(tokens, i, n)
    while i < n and tokens[i][0] in ('MINUS','PLUS'):
        op = tokens[i][1]
        i += 1
        right, i = parse_term(tokens, i, n)
        left = {'kind': 'BINARY' ,'op' : op ,'left' : left ,'right' : right}
    return left, i

def parse_factor(tokens, i, n):
    if i >= n:
        raise SyntaxError("Error : Expected a value but the code ended")

    token_type, token_value = tokens[i]

    if token_type in ('NUMBER', 'STRING', 'IDENT','BOOLEAN'):
        return {'kind': token_type,'value' : token_value} ,i + 1

    if token_type == 'L_BRACKET':
        node, i = parse_or(tokens, i + 1, n)
        if i >= n or tokens[i][0] != 'R_BRACKET':
            raise SyntaxError("Error : Expected ')' to close the bracket")
        return node ,i + 1
 
    raise SyntaxError(f"Error : Unexpected token {tokens[i]}")

def parse_term(tokens, i, n):
    left, i = parse_factor(tokens, i, n)
    while i < n and tokens[i][0] in ('STAR','SLASH'):
        op = tokens[i][1]
        i += 1
        right, i = parse_factor(tokens, i, n)
        left = {'kind': 'BINARY' ,'op' : op ,'left' : left ,'right' : right}
    return left, i

def parser(tokens):

    i = 0
    n = len(tokens)
    statements = []

    while i < n:
        if tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'print':
            i += 1

            if i >= n or tokens[i][0] != 'L_BRACKET':
                raise SyntaxError("Error : Expected '(' after print statements")
            i +=1

            value, i = parse_or(tokens, i, n)

            if i >= n  or tokens[i][0] != 'R_BRACKET':
                raise SyntaxError("Error : Expected ')' to end print statements")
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
            value, i = parse_or(tokens, i, n)

            statements.append({'type':'LET','name': name,'value' : value})

        elif tokens[i][0] == "IDENT":
            name = tokens[i][1]
            i += 1

            if i >= n or tokens[i][0] != 'EQUALS':
                raise SyntaxError(f"Error : Expected a '=' after token {name}")

            i += 1

            value, i = parse_or(tokens, i, n)

            statements.append({'type' : 'ASSIGN', 'name' : name, 'value' : value})
        
        else :
            raise SyntaxError(f"Error : Unexpected Token {tokens[i]}")

    return statements

if __name__ == '__main__':
    print(parser(lexer('print(1 + 2 > 5)')))
