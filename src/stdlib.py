import math

from errors import KelpRuntimeError


def is_number(value, name):
    if not isinstance(value, (int, float)):
        raise KelpRuntimeError(f"'{name} needs a number")
    return value

def math_sqrt(a):
    is_number(a, 'math.sqrt')
    if a < 0:
        raise KelpRuntimeError("Cannot take square root of a negative number")
    return math.sqrt(a)

def math_min(a, b):
    is_number(a, 'math.min')
    is_number(b, 'math.min')
    return min(a, b)

def math_max(a, b):
    is_number(a, 'math.max')
    is_number(b, 'math.max')
    return max(a, b)

def math_abs(a):
    is_number(a, 'math.abs')
    return abs(a)

def math_pow(a, b):
    is_number(a, 'math.pow')
    is_number(b, 'math.pow')
    return math.pow(a, b)

def math_floor(a):
    is_number(a, 'math.floor')
    return math.floor(a)

def math_ceil(a):
    is_number(a, 'math.ceil')
    return math.ceil(a)

MODULES = {
    'math': {
        'pi': math.pi,
        'e': math.e,
        'sqrt': (math_sqrt, 1),
        'min': (math_min, 2),
        'max': (math_max, 2)
    }
}