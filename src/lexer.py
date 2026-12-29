#Kelpxer (Cool Name) 

def is_letter(char):
    return ('a' <= char <= 'z') or ('A' <= char <= 'Z') or char == '_'

def is_letter_or_digit(char):
    return is_letter(char) or ('0' <= char <= '9')

def lex_number(start, i, code, tokens):
    if '.' in code[start:i]:
        tokens.append(('FLOAT', float(code[start:i])))
    tokens.append(('INT', int(code[start:i])))

def lexer(code):

    tokens = []
    i = 0
    n = len(code)
    keywords = {'print', 'let', 'if', 'else' ,'while' ,'for' ,'break' ,'continue'} 
    symbols = {
        '(': 'L_PAREN',
        ')': 'R_PAREN',
        '{': 'L_BRACE',
        '}': 'R_BRACE',
        '[': 'L_BRACKET',
        ']': 'R_BRACKET',
        '+': 'PLUS',
        '-': 'MINUS',
        '/': 'SLASH',
        '*': 'STAR',
        '%': 'MODULO',
        ';': 'SEMICOLON'
    }

    single_symbols = {
        '<': 'LESS',
        '>': 'GREATER',
        '=': 'EQUALS',
    }

    double_symbols = {
        '==': 'EQUAL_EQUAL', 
        '!=': 'NOT_EQUAL',
        '<=': 'LESS_EQUAL',
        '>=': 'GREATER_EQUAL',
    }

    compound_symbols = {
        '+=' : 'PLUS_EQUALS',
        '-=' : 'MINUS_EQUALS',
        '*=' : 'STAR_EQUALS',
        '/=' : 'SLASH_EQUALS',
        '%=' : 'MODULO_EQUALS',
        '++' : 'PLUS_PLUS',
        '--' : 'MINUS_MINUS',
        '**' : 'POWER'
    }
    
    while i < n:
        
        char = code[i]
        if char in ' \n\t\r':
            i += 1
        
        elif char in '=!<>':
            if i + 1 < n and code[i + 1] == '=':
                pair = char + '='
                tokens.append((double_symbols[pair], pair))
                i += 2
            elif char in single_symbols:
                tokens.append((single_symbols[char], char))
                i += 1
            else : 
                raise SyntaxError(f": '!' must be followed by '=' at position{i}")

        elif code[i:i + 2] in compound_symbols:
            pair = code[i: i + 2]
            tokens.append((compound_symbols[pair], pair))
            i += 2

        elif char in symbols:
            tokens.append((symbols[char], char))
            i += 1
        
        elif '0' <= char <= '9':
            start = i
            i += 1

            while i < n and '0' <= code[i] <= '9':
                i += 1
            lex_number(start, i, code, tokens)

            if i + 1 < n and code[i] == '.' and '0' <= code[i + 1] <= '9':
                i += 1

                while i < n and '0' <= code[i] <= '9':
                    i += 1

                if i + 1 <= n and code[i] == '.' and '0' <= code[i + 1] <= '9':
                    raise SyntaxError(f": Number has two decimal point at {code[i]}")
            lex_number(start, i, code, tokens)
                
        elif char == '"' or char == "'":
            quote = char
            i += 1
            start = i
            while i < n and code[i] != quote:
                i += 1
            if i >= n:
                raise SyntaxError(f": String not closed with {quote}")
            tokens.append(('STRING',(code[start:i])))
            i += 1

        elif is_letter(char):
            start = i

            while i < n and is_letter_or_digit(code[i]):
                i += 1
            word = code[start:i]

            if word == 'true':
                tokens.append(('BOOLEAN',True))
            elif word == 'false':
                tokens.append(('BOOLEAN',False))
            elif word == 'null':
                tokens.append(('NULL', None))
            elif word == 'and':
                tokens.append(('AND','and'))
            elif word == 'or':
                tokens.append(('OR','or'))
            elif word == 'not':
                tokens.append(('NOT','not'))
            elif word in keywords:
                tokens.append(('KEYWORD',word))
            else:
                tokens.append(('IDENT',word))

        elif char == '#':
            while i < n and code[i] != '\n':
                i += 1

        else:
            raise SyntaxError(f"Error : Unexpected character {char!r} at position {i}")

    return tokens

if __name__ == '__main__':
    print(lexer('8**1'))