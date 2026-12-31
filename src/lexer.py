#Kelpxer (Cool Name)

def position_of(code, index):
    line = code.count('\n', 0, index) + 1
    last_newline = code.rfind('\n', 0, index)
    column = index - last_newline
    return line, column

def is_letter(char):
    return ('a' <= char <= 'z') or ('A' <= char <= 'Z') or char == '_'

def is_letter_or_digit(char):
    return is_letter(char) or ('0' <= char <= '9')

def lex_number(start, i, code, tokens):
    if '.' in code[start:i]:
        tokens.append(('FLOAT', float(code[start:i])))
    else:
        tokens.append(('INT', int(code[start:i])))

token_positions = []
def lexer(code):

    token_positions.clear()
    tokens = []
    i = 0
    n = len(code)
    keywords = {'print', 'let', 'if', 'else' ,'while' ,'for' ,'break' ,'continue' ,'function' , 'return', 'const', 'import'}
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
        ';': 'SEMICOLON',
        ',': 'COMMA',
        '.': 'DOT'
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

    escapes = {
        'n' : '\n',
        't' : '\t',
        '"' : '"',
        "'" : "'",
        '\\' : '\\'
    }

    while i < n:
        start_index = i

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

            if i + 1 < n and code[i] == '.' and '0' <= code[i + 1] <= '9':
                i += 1

                while i < n and '0' <= code[i] <= '9':
                    i += 1

                if i + 1 <= n and code[i] == '.' and '0' <= code[i + 1] <= '9':
                    raise SyntaxError(f": Number has two decimal point at {code[i]}")
            lex_number(start, i, code, tokens)

        elif char == '"' or char == "'":
            i += 1
            quote = char
            text = ''

            while i < n and code[i] != quote:

                if code[i] == '\\':
                    i += 1

                    if i >= n:
                        raise SyntaxError(": String not closed with quotes")

                    escape = code[i]

                    if escape in escapes:
                        text += escapes[escape]
                    else:
                        raise SyntaxError(f": Unknown escape sequence '\\{escape}'")
                    i += 1
                else:
                    text += code[i]
                    i += 1

            if i >= n:
                raise SyntaxError(": String not closed with quotes")

            tokens.append(('STRING', text))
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
            if  i + 1 < n and code[i + 1] == '*':
                i += 2
                while i + 1  < n and code[i:i + 2] != '*#':
                    i += 1
                if i + 1  >= n:
                    raise SyntaxError(": Multi line comments must end with *#")
                i += 2
            while i < n and code[i] != '\n':
                i += 1

        else:
            raise SyntaxError(f": Unexpected character {char!r} at position {i}")

        while len(token_positions) < len(tokens):
            token_positions.append(position_of(code, start_index))

    return tokens

if __name__ == '__main__':
    print(lexer('import math'))
