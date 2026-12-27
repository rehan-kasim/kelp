from lexer import lexer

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
            
            if i >= n or tokens[i][0] not in ('STRING','NUMBER'):
                raise SyntaxError("Error : Expected a string or number after '('")
            message = tokens[i][1]
            i += 1
            
            if i >= n  or tokens[i][0] != 'R_BRACKET':
                raise SyntaxError("Error : Expected ')' after a String")
            i += 1

            statements.append({'type': 'PRINT' , 'value' : message })
        else :
            raise SyntaxError(f"Error : Unexpected Token {tokens[i]}")

    return statements