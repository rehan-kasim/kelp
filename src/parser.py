from lexer import lexer

CONVERSIONS = ('int', 'str', 'float', 'bool')

def parse_conversion(tokens, i, n):
    target = tokens[i][1]
    i += 1

    if i >= n or tokens[i][0] != 'L_PAREN':
        raise SyntaxError(f": Expected '(' after '{target}'")
    i += 1

    operand, i = parse_or(tokens, i, n)

    if i >= n or tokens[i][0] != 'R_PAREN':
        raise SyntaxError(f": Expected ')' after {target}")
    i += 1
        
    return {'kind': 'CONVERT', 'target': target, 'operand': operand}, i
    
def parse_unary(tokens, i, n):
    if i < n and tokens[i][0] == 'MINUS':
        i += 1
        operand ,i = parse_unary(tokens, i, n)
        return {'kind':'UNARY', 'op':'-', 'operand':operand}, i
    return parse_factor(tokens, i, n)

def parse_power(tokens, i, n):
    left,  i = parse_factor(tokens, i, n)
    if i < n and tokens[i][0] == 'POWER':
        op = tokens[i][1]
        i += 1
        right , i = parse_power(tokens, i, n)
        left = {'kind': 'BINARY', 'op': op, 'left':left, 'right':right}
    return left, i

def make_assign(name, op, right):
    left = {'kind':'IDENT', 'value':name}
    value = {'kind': 'BINARY', 'op': op, 'left': left, 'right': right}
    return{'type': 'ASSIGN', 'name': name, 'value': value}

def parse_for(tokens, i, n):
    if i >= n or tokens[i][0] != 'L_PAREN':
        raise SyntaxError(": Expected '(' after for")
    i += 1

    if i >= n:
        raise SyntaxError(": Expected a intializer in the for loop")

    init, i = parse_statement(tokens, i, n)

    if init['type'] not in ('LET', 'ASSIGN'):
        raise SyntaxError(": The for-loop intializer must be 'let i = 0' or 'i = 0'")

    if i >= n or tokens[i][0] != 'SEMICOLON':
        raise SyntaxError(": Expected ';' after the for-loop intializer")
    i += 1

    condition, i = parse_or(tokens, i, n)

    if i >= n or tokens[i][0] != 'SEMICOLON':
        raise SyntaxError(": Expected ';' after the for-loop condition")
    i += 1

    if i >= n:
        raise SyntaxError(": Expected an update statement in the for-loop")

    update, i = parse_statement(tokens, i, n)
    if update['type'] != 'ASSIGN':
        raise SyntaxError(": The for-loop update statement must be like 'i = i + 1'")

    if i >= n or tokens[i][0] != 'R_PAREN':
        raise SyntaxError(": Expected ')' after the for-loop update ")
    i += 1

    block, i = parse_block(tokens, i, n)

    return {'type':'FOR', 'init':init, 'condition':condition, 'update':update, 'block':block}, i

def parse_while(tokens, i, n):
    if i >= n or tokens[i][0] != 'L_PAREN':
        raise SyntaxError(": Expected '(' after 'while'")
    i += 1

    condition, i = parse_or(tokens, i, n)

    if i >= n or tokens[i][0] != 'R_PAREN':
        raise SyntaxError(": Expected ')' after the condition")
    i += 1

    block, i = parse_block(tokens, i, n)

    return {'type':'WHILE', 'condition':condition, 'block':block}, i

def parse_block(tokens, i, n):
    if i >= n or tokens[i][0] != 'L_BRACE':
        raise SyntaxError(": Expected '{' to start a block")
    i += 1

    statements = []
    while i < n and tokens[i][0] != 'R_BRACE':
        statement, i = parse_statement(tokens, i, n)
        statements.append(statement)

    if i >= n:
        raise SyntaxError(": Expected '}' to close the block")
    return statements, i + 1

def parse_if(tokens, i, n):
    if i >= n or tokens[i][0] != 'L_PAREN':
        raise SyntaxError(": Expected '(' after 'if'")
    i += 1

    condition, i = parse_or(tokens, i, n)

    if i >= n or tokens[i][0] != 'R_PAREN':
        raise SyntaxError(": Expected ')' after the condition")
    i += 1

    then_block, i = parse_block(tokens, i, n)

    else_block = []

    if i < n and tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'else':
        i += 1
        if i < n and tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'if':
            i += 1
            nested, i = parse_if(tokens, i, n)
            else_block = [nested]
        else:
            else_block, i = parse_block(tokens, i, n)

    return {'type':'IF','condition': condition, 'then':then_block, 'else':else_block}, i

def parse_statement(tokens, i, n):

    if tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'print':
        i += 1
        if i >= n or tokens[i][0] != 'L_PAREN':
            raise SyntaxError(": Expected a '(' after print")
        i += 1
        value, i = parse_or(tokens, i, n)
        if i >= n or tokens[i][0] != 'R_PAREN':
            raise SyntaxError(": Expected ')' after the value")
        i += 1
        return {'type': 'PRINT', 'value': value}, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'let':
        i += 1
        if i >= n or tokens[i][0] != 'IDENT':
            raise SyntaxError(": Expected a variable name after 'let'")
        name = tokens[i][1]
        i += 1
        if i >= n or tokens[i][0] != 'EQUALS':
            raise SyntaxError(f": Expected '=' after '{name}'")
        i += 1
        value, i = parse_or(tokens, i, n)
        return {'type': 'LET', 'name': name, 'value': value}, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'if':
        return parse_if(tokens, i + 1, n)

    elif tokens[i][0] == 'IDENT':
        name = tokens[i][1]
        i += 1
        if i >= n:
            raise SyntaxError(f": Expected '=' after '{name}'")

        if tokens[i][0] in ('PLUS_EQUALS', 'MINUS_EQUALS', 'STAR_EQUALS', 'SLASH_EQUALS', 'MODULO_EQUALS'):
            op = tokens[i][1][0]
            i += 1
            right, i = parse_or(tokens, i, n)
            return make_assign(name, op, right), i

        if tokens[i][0] in ('PLUS_PLUS', 'MINUS_MINUS'):
            op = tokens[i][1][0]
            i += 1
            return make_assign(name, op, {'kind': 'INT', 'value': 1}), i

        if tokens[i][0] != 'EQUALS':
            raise SyntaxError(f": Expected '=' after '{name}'")
        i += 1
        value, i = parse_or(tokens, i, n)
        return {'type': 'ASSIGN', 'name': name, 'value':value}, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'while':
        return parse_while(tokens, i + 1, n)

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'for':
        return parse_for(tokens, i + 1, n)

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'break':
        return {'type':'BREAK'}, i + 1

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'continue':
        return {'type':'CONTINUE'}, i + 1

    else:
        raise SyntaxError(f": Unexpected Token {tokens[i]}")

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
        raise SyntaxError(": Expected a value but the code ended")

    token_type, token_value = tokens[i]

    
    if token_type == 'IDENT' and token_value in CONVERSIONS:
        return parse_conversion(tokens, i, n)

    if token_type in ('INT', 'FLOAT', 'STRING', 'IDENT', 'BOOLEAN', 'NULL'):
        return {'kind': token_type,'value' : token_value} ,i + 1

    if token_type == 'L_PAREN':
        node, i = parse_or(tokens, i + 1, n)
        if i >= n or tokens[i][0] != 'R_PAREN':
            raise SyntaxError(": Expected ')' to close the bracket")
        return node ,i + 1

    raise SyntaxError(f": Unexpected token {tokens[i]}")

def parse_term(tokens, i, n):
    left, i = parse_unary(tokens, i, n)
    while i < n and tokens[i][0] in ('STAR', 'SLASH', 'MODULO'):
        op = tokens[i][1]
        i += 1
        right, i = parse_unary(tokens, i, n)
        left = {'kind': 'BINARY' ,'op' : op ,'left' : left ,'right' : right}
    return left, i

def parser(tokens):

    i = 0
    n = len(tokens)
    statements = []

    while i < n:
        statement, i = parse_statement(tokens, i, n)
        statements.append(statement)

    return statements

if __name__ == '__main__':
    print(parser(lexer('for (let i = 0; i < 3; i++) {print(i)}')))
