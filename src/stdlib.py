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

def math_cbrt(a):
    is_number(a, 'math.cbrt')
    return math.cbrt(a)

def math_sin(a):
    is_number(a, 'math.sin')
    return math.sin(a)

def math_cos(a):
    is_number(a, 'math.cos')
    return math.cos(a)

def math_tan(a):
    is_number(a, 'math.tan')
    return math.tan(a)

def math_asin(a):
    is_number(a, 'math.asin')
    return math.asin(a)

def math_acos(a):
    is_number(a, 'math.acos')
    return math.acos(a)

def math_atan(a):
    is_number(a, 'math.atan')
    return math.atan(a)

def math_atan2(a, b):
    is_number(a, 'math.atan2')
    is_number(b, 'math.atan2')
    return math.atan2(a, b)

def math_radians(a):
    is_number(a, 'math.radians')
    return math.radians(a)

def math_degrees(a):
    is_number(a, 'math.degrees')
    return math.degrees(a)

def math_areaofcircle(a):
    is_number(a, 'math.areaofcircle')
    if a < 0:
        raise KelpRuntimeError("Radius of circle cannot negative")
    area = math.pi * math.pow(a, 2)
    return area

def math_circumference(a):
    is_number(a, 'math.circumference')
    if a < 0:
        raise KelpRuntimeError("Radius of circle cannot be negative")
    circumference = 2 * math.pi * a
    return circumference

MODULES = {
    'math': {
        'pi': math.pi,
        'e': math.e,
        'sqrt': (math_sqrt, 1),
        'min': (math_min, 2),
        'max': (math_max, 2)
    }
}