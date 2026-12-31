from errors import BreakSignal, ContinueSignal, KelpRuntimeError, ReturnSignal

# kelpreter

def call_function(call, variables):
    func = variables.lookup(call['name'])
    if not isinstance(func, dict) or func.get('type') != 'FUNCTION':
        raise KelpRuntimeError(f"'{call['name']}' not function")

    if len(call['args']) != len(func['params']):
        raise KelpRuntimeError(
            f"'{call['name']}' expects {len(func['params'])} arguments, "
            f"got {len(call['args'])}"
        )
    arg_values = [get_value(arg, variables) for arg in call['args']]

    function_scope = Scope(parent = variables.root())

    for name, value in zip(func['params'], arg_values):
        function_scope.define(name, value)
    try:
        run_block(func['body'], function_scope)
    except ReturnSignal as signal:
        return signal.value
    return None

def to_text(value):
    return str(format_value(value))

def convert(target, value):
    if value is None:
        raise KelpRuntimeError(f"Cannot convert null to {target}")
    
    if target == 'str':
        return to_text(value)

    if target == 'bool':
        if isinstance(value, bool):
            return value
        if value == 'true':
            return True
        if value == 'false':
            return False

    if isinstance(value, bool):
        raise KelpRuntimeError(f"Cannot convert boolean {type_name(value)} to boolean")

    if isinstance(value, str):
        try:
            number = float(value)
        except ValueError:
            raise KelpRuntimeError(f"Cannot convert '{value}' to '{target}'")

    else:
        number = value

    if target == 'float':
        return float(number)

    return int(number)

def run_block(statements, variables):
    block_scope = Scope(parent=variables)
    for stmt in statements:
        run_statement(stmt, block_scope)

def run_statement(stmt, variables):
    try:
        execute_statement(stmt, variables)
    except KelpRuntimeError as error:
        if getattr(error, 'located', False) or 'pos' not in stmt:
            raise
        line, column = stmt['pos']
        located = KelpRuntimeError(f"at line {line}, column {column}: {error}")
        located.located = True
        raise located from None

def execute_statement(stmt, variables):
    if stmt['type'] ==  'LET':
        variables.define(stmt['name'], get_value(stmt['value'], variables))

    elif stmt['type'] == 'CONST':
        variables.define(stmt['name'], get_value(stmt['value'], variables), True)

    elif stmt['type'] == 'ASSIGN': 
        variables.assign(stmt['name'], get_value(stmt['value'], variables))

    elif stmt['type'] == 'PRINT':
        result = get_value(stmt['value'], variables)
        print(format_value(result))

    elif stmt['type'] == 'EXPRESSION':
        get_value(stmt['value'], variables)

    elif stmt['type'] == 'BREAK':
        raise BreakSignal

    elif stmt['type'] == 'CONTINUE':
        raise ContinueSignal

    elif stmt['type'] == 'IF':
        condition = require_bool(get_value(stmt['condition'], variables), 'if')
        if condition:
            run_block(stmt['then'], variables)
        else:
            run_block(stmt['else'], variables)

    elif stmt['type'] == 'WHILE':
        while True:
            condition = require_bool(get_value(stmt['condition'], variables), 'while')
            if not condition:
                break
            try:
                run_block(stmt['block'], variables)
            except BreakSignal:
                break
            except ContinueSignal:
                pass
            

    elif stmt['type'] == 'FOR':
        loop_scope = Scope(parent=variables)
        run_statement(stmt['init'], loop_scope)
        while True:
            condition = require_bool(get_value(stmt['condition'], loop_scope), 'for')
            if not condition:
                break
            try:
                run_block(stmt['block'], loop_scope)
            except BreakSignal:
                break
            except ContinueSignal:
                pass
            run_statement(stmt['update'], loop_scope)

    elif stmt['type'] == 'FUNCTION':
        variables.define(stmt['name'], stmt)

    elif stmt['type'] == 'RETURN':
        value = None
        if stmt['value'] is not None:
            value = get_value(stmt['value'], variables)
        raise ReturnSignal(value)
            
def type_name(value):
    if value == None:
        return 'null'
    if isinstance(value, bool):
        return 'true/false'
    if isinstance(value, str):
        return 'text'
    return 'number'

def compare(op, left, right):
    left_type = type_name(left)
    right_type = type_name(right)

    if op == '==' or op == '!=':
        equal = (left_type == right_type) and (left == right)
        if op == '==':
            return equal
        return not equal

    if left_type != right_type:
        raise KelpRuntimeError(f"Cannot use '{op}' with '{left_type}' and '{right_type}'")

    if left_type == 'true/false':
        raise KelpRuntimeError(f"Cannot use '{op}' with true/false")

    if left_type == 'null':
        raise KelpRuntimeError(f"Cannot use '{op}' with null")
    
    if op == '>':
        return left > right
    if op == '<':
        return left < right
    if op == '>=':
        return left >= right
    if op == '<=':
        return left <= right

def format_value(value):
    if value == None:
        return 'null'
    if isinstance(value, bool):
        if value:
            return 'true'
        return 'false'
    return value

def require_bool(value, op):
    if not isinstance(value, bool):
        raise KelpRuntimeError(f"'{op}' needs true/false value")
    return value
    
def apply_operater(op, left, right):

    if left == None or right == None:
        raise KelpRuntimeError(f"Cannot use '{op}' with null")

    if isinstance(left, bool) or isinstance(right, bool):
        raise KelpRuntimeError(f"Cannot use Booleans with '{op}'")

    if isinstance(left, str) or isinstance(right, str):
        if op == '+':
            return str(left) + str(right)
        raise KelpRuntimeError(f"Cannot use '{op}' with string")

    if op == '+':
        return left + right   

    if op == '-':
        return left - right

    if op == '*':
        return left * right

    if op == '/':
        if right == 0:
            raise KelpRuntimeError("Divide by Zero")

        result = left / right
        return result

    if op == '%':
        if right == 0:
            raise KelpRuntimeError("Modulo by zero")

        result = left % right
        return result

    if op == '**': 
        if left == 0 and right < 0:
            raise KelpRuntimeError("Cannot raise 0 to negative power")

        if left < 0 and right != int(right):
            raise KelpRuntimeError("Cannot raise a negative number to a fractional power")

        if right > 10000:
            raise KelpRuntimeError("Power too large")

        try: 
            result = left ** right
        except OverflowError:
            raise KelpRuntimeError("Result too large")

        return result
        
def get_value(value, variables):

    kind = value['kind']

    if kind == 'IDENT':
        return variables.lookup(value['value'])

    if kind == 'LOGICAL':
        op = value['op']

        left = require_bool(get_value(value['left'], variables), op)

        if op == 'and' and left is False:
            return False

        if op == 'or' and left is True:
            return True

        return require_bool(get_value(value['right'], variables), op)

    if kind == 'UNARY':
        op = value['op']
        operand = get_value(value['operand'], variables)

        if op == 'not':
            return not require_bool(operand, 'not')

        if op == '-':
            
            if type_name(operand) != 'number':
                raise KelpRuntimeError(f"Cannot negate {type_name(operand)}")
            return -operand
        

    if kind == 'COMPARE':
        left = get_value(value['left'], variables)
        right = get_value(value['right'], variables)
        return compare(value['op'], left, right)
        
    if kind == 'BINARY':
        left = get_value(value['left'], variables)
        right = get_value(value['right'], variables)
        return apply_operater(value['op'], left, right)

    if kind == 'CONVERT':
        operand = get_value(value['operand'], variables)
        return convert(value['target'], operand)

    if kind == 'CALL':
        return call_function(value, variables)

    return value['value']
    
def interpreter(statements):
    global_scope = Scope()

    for stmt in statements:
        if stmt['type'] == 'FUNCTION':
            global_scope.define(stmt['name'], stmt)
        
    try:
        for stmt in statements:
            if stmt['type'] != 'FUNCTION':
                run_statement(stmt, global_scope)
    except (BreakSignal, ContinueSignal):
        raise KelpRuntimeError("'break' and 'continue' can only be used inside loops")
    except ReturnSignal:
        raise KelpRuntimeError("'return' can only be used inside a function")

# Classes

class Scope:
    def __init__(self, parent = None):
        self.values = {}
        self.parent = parent
        self.constants = set()

    def lookup(self, name):
        scope = self
        while scope is not None:
            if name in scope.values:
                return scope.values[name]
            scope = scope.parent
        raise KelpRuntimeError(f"Undefined variable '{name}'")

    def root(self):
        scope = self
        while scope.parent is not None:
            scope = scope.parent
        return scope

    def define(self, name, value, is_const = False):
        self.values[name] = value
        if is_const:
            self.constants.add(name)
        else:
            self.constants.discard(name)

    def assign(self, name, value):
        scope = self
        while scope is not None:
            if name in scope.values:
                if name in scope.constants:
                    raise KelpRuntimeError("Cannot assign constant new values")
                scope.values[name] = value
                return
            scope = scope.parent
        raise KelpRuntimeError(f"Cannot assign to undeclared variable variable '{name}'")
        
            