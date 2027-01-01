from lexer import lexer, token_positions


def parse_arg(tokens, i, n):
    args = []
    
    while i < n and tokens[i][0] != 'R_PAREN':
        arg, i = parse_or(tokens, i, n)
        args.append(arg)

        if i < n and tokens[i][0] == 'COMMA':
            i += 1
            if i < n and tokens[i][0] == 'R_PAREN':
                raise error_at(tokens, i, ": Trailing comma is not accepted")
                
        elif i < n and tokens[i][0] != 'R_PAREN':
            raise error_at(tokens, i, ": Expected ',' '.' after the arguments")
        
    if i >= n:
        raise error_at(tokens, i, ": Expected ')' after the arguments")
    i += 1
    return args, i

def parse_call(tokens, i, n):
    name = tokens[i][1]
    args, i = parse_arg(tokens, i + 2, n)
    return {'kind':'CALL', 'name':name, 'args':args}, i

def parse_function(tokens, i, n):
    if i >= n or tokens[i][0] != 'IDENT':
        raise error_at(tokens, i, ": Expected a name after 'function'")
    name = tokens[i][1]
    i += 1

    if i >= n or tokens[i][0] != 'L_PAREN':
        raise error_at(tokens, i, f": Expected '(' after the '{name}'")
    i += 1

    params = []

    while i < n and tokens[i][0] != 'R_PAREN':
        if tokens[i][0] != 'IDENT':
                raise error_at(tokens, i, ": Expected parameters for the function")
        params.append(tokens[i][1])
        i += 1

        if i < n and tokens[i][0] == 'COMMA':
            i += 1
            if i < n and tokens[i][0] == 'R_PAREN':
                raise error_at(tokens, i, ": Trailing comma is not accepted")
        elif i < n and tokens[i][0] != 'R_PAREN':
            raise error_at(tokens, i, ": Expected ',' or ')' after the parameter")

    if i >= n:
        raise error_at(tokens, i, ": Expected ')' after the parameters")
    i += 1
    
    body, i = parse_block(tokens, i, n)
    return {'type': 'FUNCTION', 'name': name, 'params': params, 'body': body}, i

def error_at(tokens, i, message):
    if not tokens:
        return SyntaxError(f"Error : {message}")
        
    if i >= len(tokens):
        i = len(tokens) - 1
        message += " (end of code)"
    line, column = token_positions[i]
    return SyntaxError(f"Error at line {line}, column {column} {message}")

CONVERSIONS = ('int', 'str', 'float', 'bool')

def parse_conversion(tokens, i, n):
    target = tokens[i][1]
    i += 1

    if i >= n or tokens[i][0] != 'L_PAREN':
        raise error_at(tokens, i, f": Expected '(' after '{target}'")
    i += 1

    operand, i = parse_or(tokens, i, n)

    if i >= n or tokens[i][0] != 'R_PAREN':
        raise error_at(tokens, i, f": Expected ')' after {target}")
    i += 1

    return {'kind': 'CONVERT', 'target': target, 'operand': operand}, i

def parse_unary(tokens, i, n):
    if i < n and tokens[i][0] == 'MINUS':
        i += 1
        operand ,i = parse_unary(tokens, i, n)
        return {'kind':'UNARY', 'op':'-', 'operand':operand}, i
    return parse_power(tokens, i, n)

def parse_power(tokens, i, n):
    left,  i = parse_factor(tokens, i, n)
    if i < n and tokens[i][0] == 'POWER':
        op = tokens[i][1]
        i += 1
        right , i = parse_unary(tokens, i, n)
        left = {'kind': 'BINARY', 'op': op, 'left':left, 'right':right}
    return left, i

def make_assign(name, op, right, pos):
    left = {'kind':'IDENT', 'value':name}
    value = {'kind': 'BINARY', 'op': op, 'left': left, 'right': right}
    return{'type': 'ASSIGN', 'name': name, 'value': value, 'pos': pos}

def parse_for(tokens, i, n):
    if i >= n or tokens[i][0] != 'L_PAREN':
        raise error_at(tokens, i, ": Expected '(' after for")
    i += 1

    if i >= n:
        raise error_at(tokens, i, ": Expected a intializer in the for loop")

    init, i = parse_statement(tokens, i, n)

    if init['type'] not in ('LET', 'ASSIGN'):
        raise error_at(tokens, i, ": The for-loop intializer must be 'let i = 0' or 'i = 0'")

    if i >= n or tokens[i][0] != 'SEMICOLON':
        raise error_at(tokens, i, ": Expected ';' after the for-loop intializer")
    i += 1

    condition, i = parse_or(tokens, i, n)

    if i >= n or tokens[i][0] != 'SEMICOLON':
        raise error_at(tokens, i, ": Expected ';' after the for-loop condition")
    i += 1

    if i >= n:
        raise error_at(tokens, i, ": Expected an update statement in the for-loop")

    update, i = parse_statement(tokens, i, n)
    if update['type'] != 'ASSIGN':
        raise error_at(tokens, i, ": The for-loop update statement must be like 'i = i + 1'")

    if i >= n or tokens[i][0] != 'R_PAREN':
        raise error_at(tokens, i, ": Expected ')' after the for-loop update ")
    i += 1

    block, i = parse_block(tokens, i, n)

    return {'type':'FOR', 'init':init, 'condition':condition, 'update':update, 'block':block}, i

def parse_while(tokens, i, n):
    if i >= n or tokens[i][0] != 'L_PAREN':
        raise error_at(tokens, i, ": Expected '(' after 'while'")
    i += 1

    condition, i = parse_or(tokens, i, n)

    if i >= n or tokens[i][0] != 'R_PAREN':
        raise error_at(tokens, i, ": Expected ')' after the condition")
    i += 1

    block, i = parse_block(tokens, i, n)

    return {'type':'WHILE', 'condition':condition, 'block':block}, i

def parse_block(tokens, i, n):
    if i >= n or tokens[i][0] != 'L_BRACE':
        raise error_at(tokens, i, ": Expected '{' to start a block")
    i += 1

    statements = []
    while i < n and tokens[i][0] != 'R_BRACE':
        statement, i = parse_statement(tokens, i, n)
        if statement['type'] == 'IMPORT':
            raise error_at(tokens, i - 1, ": 'import' is only allowed top level")
        statements.append(statement)
 
    if i >= n:
        raise error_at(tokens, i, ": Expected '}' to close the block")
    return statements, i + 1

def parse_if(tokens, i, n):
    if i >= n or tokens[i][0] != 'L_PAREN':
        raise error_at(tokens, i, ": Expected '(' after 'if'")
    i += 1

    condition, i = parse_or(tokens, i, n)

    if i >= n or tokens[i][0] != 'R_PAREN':
        raise error_at(tokens, i, ": Expected ')' after the condition")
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
    start = i

    if tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'print':
        i += 1
        if i >= n or tokens[i][0] != 'L_PAREN':
            raise error_at(tokens, i, ": Expected a '(' after print")
        i += 1
        value, i = parse_or(tokens, i, n)
        if i >= n or tokens[i][0] != 'R_PAREN':
            raise error_at(tokens, i, ": Expected ')' after the value")
        i += 1
        return {'type': 'PRINT', 'value': value, 'pos': token_positions[start]}, i

    elif tokens[i][0] == 'IDENT' and i + 3 < n and tokens[i + 1][0] == 'DOT' and tokens[i + 3][0] == 'L_PAREN':
        value, i = parse_or(tokens, i, n)
        return {'type':'EXPRESSION', 'value':value, 'pos':token_positions[start]}, i
  

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'import':
        i += 1
        if i >= n or tokens[i][0] != 'IDENT':   
            raise error_at(tokens, i, ": Expected identifier after 'import'")
        name = tokens[i][1]
        i += 1
        return {'type':'IMPORT', 'name':name, 'pos': token_positions[start]}, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'let':
        i += 1
        if i >= n or tokens[i][0] != 'IDENT':
            raise error_at(tokens, i, ": Expected a variable name after 'let'")
        name = tokens[i][1]
        i += 1
        if i >= n or tokens[i][0] != 'EQUALS':
            raise error_at(tokens, i, f": Expected '=' after '{name}'")
        i += 1
        value, i = parse_or(tokens, i, n)
        return {'type': 'LET', 'name': name, 'value': value, 'pos': token_positions[start]}, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'if':
        stmt, i = parse_if(tokens, i + 1, n)
        stmt['pos'] = token_positions[start]
        return stmt, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'const':
        i += 1
        if i >= n or tokens[i][0] != 'IDENT':
            raise error_at(tokens, i, ": Expected a variable name after 'const'")
        name = tokens[i][1]
        i += 1
        if i < n and tokens[i][0] == 'EQUALS':
            i += 1
            value, i = parse_or(tokens, i, n)
        else:
            value = {'kind': 'NULL', 'value': None}
        return {'type':'CONST', 'name':name, 'value':value, 'pos':token_positions[start]}, i

    elif tokens[i][0] == 'IDENT' and i + 1 < n and tokens[i + 1][0] == 'L_PAREN':
        value, i = parse_or(tokens, i, n)
        return {'type': 'EXPRESSION', 'value':value, 'pos': token_positions[start]}, i

    elif tokens[i][0] == 'IDENT':
        name = tokens[i][1]
        i += 1
        if i >= n:
            raise error_at(tokens, i, f": Expected '=' after '{name}'")

        if tokens[i][0] in ('PLUS_EQUALS', 'MINUS_EQUALS', 'STAR_EQUALS', 'SLASH_EQUALS', 'MODULO_EQUALS'):
            op = tokens[i][1][0]
            i += 1
            right, i = parse_or(tokens, i, n)
            return make_assign(name, op, right, token_positions[start]), i

        if tokens[i][0] in ('PLUS_PLUS', 'MINUS_MINUS'):
            op = tokens[i][1][0]
            i += 1
            return make_assign(name, op, {'kind': 'INT', 'value': 1}, token_positions[start]), i

        if tokens[i][0] != 'EQUALS':
            raise error_at(tokens, i, f": Expected '=' after '{name}'")
        i += 1
        value, i = parse_or(tokens, i, n)
        return {'type': 'ASSIGN', 'name': name, 'value':value, 'pos': token_positions[start]}, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'while':
        stmt, i = parse_while(tokens, i + 1, n)
        stmt['pos'] = token_positions[start]
        return stmt, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'for':
        stmt, i = parse_for(tokens, i + 1, n)
        stmt['pos'] = token_positions[start]
        return stmt, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'function':
        stmt, i = parse_function(tokens, i + 1, n)
        stmt['pos'] = token_positions[start]
        return stmt, i

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'break':
        return {'type':'BREAK', 'pos': token_positions[start]}, i + 1

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'continue':
        return {'type':'CONTINUE', 'pos': token_positions[start]}, i + 1

    elif tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'return':
        i += 1
        if i >= n or tokens[i][0] == 'R_BRACE':
            return {'type': 'RETURN', 'value': None, 'pos': token_positions[start]}, i
        value, i = parse_or(tokens, i, n)
        return {'type': 'RETURN', 'value': value, 'pos': token_positions[start]}, i
        
    else:
        raise error_at(tokens, i, f": Unexpected Token {tokens[i]}")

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
        raise error_at(tokens, i, ": Expected a value but the code ended")

    token_type, token_value = tokens[i]

    if token_type == 'IDENT' and i + 1 < n and tokens[i + 1][0] == 'DOT':
        if i + 2 >= n or tokens[i + 2][0] != 'IDENT':
            raise error_at(tokens, i + 2, ": Expected a name after '.'")
            
        module = token_value
        member = tokens[i + 2][1]
        if i + 3 < n and tokens[i + 3][0] == 'L_PAREN':
            args, i = parse_arg(tokens, i + 4, n)
            return {'kind':'CALL', 'name': member, 'module': module, 'args': args}, i
            
        return {'kind': 'MEMBER', 'module': module, 'name':member}, i + 3
    
    if token_type == 'IDENT' and token_value in CONVERSIONS:
        return parse_conversion(tokens, i, n)

    if token_type == 'IDENT' and i + 1 < n and tokens[i + 1][0] == 'L_PAREN':
        return parse_call(tokens, i, n)

    if token_type in ('INT', 'FLOAT', 'STRING', 'IDENT', 'BOOLEAN', 'NULL'):
        return {'kind': token_type,'value' : token_value} ,i + 1

    if token_type == 'L_PAREN':
        node, i = parse_or(tokens, i + 1, n)
        if i >= n or tokens[i][0] != 'R_PAREN':
            raise error_at(tokens, i, ": Expected ')' to close the bracket")
        return node ,i + 1

    raise error_at(tokens, i, f": Unexpected token {tokens[i]}")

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
    print(parser(lexer('import math\nprint(math.sqrt(16))\nmath.show()')))
