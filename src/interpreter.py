from errors import KelpRuntimeError

# kelpreter

def get_value(value,variables):
    if value['kind'] == 'IDENT':
        name = value['value']
        if name not in variables:
            raise KelpRuntimeError(f"Undefined variable '{name}'")
        return variables[name]
    return value['value']

def interpreter(statements):

    variables = {}

    for stmt in statements:
        if stmt['type'] == 'LET':
            variables[stmt['name']] = get_value(stmt['value'], variables)

        if stmt['type'] == 'PRINT':
            print(get_value(stmt['value'], variables))
