from lexer import lexer

def parser(tokens):

    i = 0
    n = len(tokens)
    statements = []

    while i < n:
        if tokens[i][0] == 'KEYWORD' and tokens[i][1] == 'print':
            statements.append(('type','PRINT'))
            i += 1

            if i >= n or tokens[i][0] != 'L_BRACKET':
                
        

print(parser(lexer('print("msg")')))