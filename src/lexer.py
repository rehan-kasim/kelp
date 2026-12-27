#Kelpxer (Cool Name) 

def is_letter(char):
    return ('a' <= char <= 'z') or ('A' <= char <= 'Z') or char == '_'

def lexer(code):

    tokens = []
    i = 0
    n = len(code)
    keyWords = {'print'}
    symbols = {
        '(': 'L_BRACKET',
        ')': 'R_BRACKET',
    }
    while i < n:
        
        char = code[i]
        if char in ' \n\t\r':
            i += 1
        
        elif char in symbols:
            tokens.append((symbols[char], char))
            i += 1
 
        elif char == '"':
            i += 1
            start = i
            while i < n and code[i] != '"':
                i += 1
            if i >= n:
                raise SyntaxError("Error : String not closed with quotes")
            tokens.append(('STRING',(code[start:i])))
            i += 1

        elif is_letter(char):
            start = i

            while i < n and is_letter(code[i]):
                i += 1
            word = code[start:i]

            if word in keyWords:
                tokens.append(('KEYWORD',word))
            else:
                tokens.append(('IDENT',word))

        else:
            raise SyntaxError(f"Error : Unexpected character {char!r} at position {i}")

    return tokens
