import random as pyrandom
import time as pytime
import os as pyos
import math
import datetime
import sys

from errors import KelpRuntimeError


# Math functions
def is_number(value, name):
    if not isinstance(value, (int, float)):
        raise KelpRuntimeError(f"'{name} needs a number")
    return value

def math_sqrt(a):
    is_number(a, 'math.sqrt')
    if a < 0:
        raise KelpRuntimeError("math.sqrt: cannot take square root of a negative number")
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

def math_areacircle(a):
    is_number(a, 'math.areacircle')
    if a < 0:
        raise KelpRuntimeError("math.areacircle: radius of circle cannot negative")
    area = math.pi * math.pow(a, 2)
    return area

def math_circum(a):
    is_number(a, 'math.circum')
    if a < 0:
        raise KelpRuntimeError("math.circum: radius of circle cannot be negative")
    circumference = 2 * math.pi * a
    return circumference

def math_sign(a):
    is_number(a, 'math.sign')
    if a == 0:
        return 0
    elif a > 0:
        return 1
    elif a < 0:
        return -1

def math_log2(a):
    is_number(a, 'math.log2')
    if a <= 0:
        raise KelpRuntimeError("math.log2: number must be bigger than '0'")
    return math.log2(a)

def math_log10(a):
    is_number(a, 'math.log10')
    if a <= 0:
        raise KelpRuntimeError("math.log10: number must be bigger than '0'")
    return math.log10(a)

def math_log(a):
    is_number(a, 'math.log')
    if a <= 0:
        raise KelpRuntimeError("math.log: number must be bigger than '0'")
    return math.log(a)

def math_logb(a, b):
    is_number(a , 'math.logb')
    is_number(b , 'math.logb')
    if a <= 0:
        raise KelpRuntimeError("math.logb: number must be bigger than '0'")
    if b <= 0 or b == 1:
        raise KelpRuntimeError("math.logb: base must be bigger then '0' and not equal to '1'")

def math_hypot(a, b):
    is_number(a, 'math.hypot')
    is_number(a, 'math.hypot')
    if a <= 0:
        raise KelpRuntimeError(f"math.hypot: side {a} cannot be smaller than zero")
    if b <= 0:
        raise KelpRuntimeError(f"math.hypot: side {b} canno be smaller than zero")
    return math.hypot(a, b)

def math_lcm(a, b):
    is_number(a, 'math.lcm')
    is_number(b, 'math.lcm')
    return math.lcm(a, b)

def math_gcd(a ,b):
    is_number(a, 'math.gcd')
    is_number(b, 'math.gcd')
    return math.gcd(a, b)

# random module

rng = pyrandom.Random()
def random_range(a, b):
    is_number(a, 'random.range')
    is_number(b, 'random.range')
    if a > b:
        raise KelpRuntimeError("random.range : First number cannot be greater than the second number")
    return rng.randrange(a, b)

def random_float():
    return rng.random()

def random_int(a, b):
    is_number(a, 'random.int')
    is_number(b, 'random.int')
    if a >= b:
        raise KelpRuntimeError("First number must be smaller than the second number")
    return rng.randint(a, b)

def random_uniform(a, b):
    is_number(a, 'random.uniform')
    is_number(b, 'random.uniform')
    return rng.uniform(a, b)

def random_bool():
    return rng.random() > 0.5
    
def random_seed(n):
    if n != int(n):
        raise KelpRuntimeError("random.seed : seed must be an integer")
    rng.seed(n)

# check
def check_typeof(a):
    if a is None:
        return 'null'
    if isinstance(a, bool):
        return 'true/false'
    if isinstance(a, str):
        return 'text'
    return 'number'

def check_isnull(a):
    return a is None

def check_isnumber(a):
    return isinstance(a, (int, float)) and not isinstance(a, bool)

def check_isint(a):
    return isinstance(a, int) and not isinstance(a, bool)

def check_isfloat(a):
    return isinstance(a, float)

def check_istext(a):
    return isinstance(a, str)

def check_isbool(a):
    return isinstance(a, bool)

# time

def time_now():
    return pytime.time()

def time_clock():
    return pytime.perf_counter()

def time_sleep(s):
    is_number(s, 'time.sleep')
    if s < 0 or s > 60:
        raise KelpRuntimeError("time.sleep: seconds must be between 0 and 60")
    sys.stdout.flush()
    pytime.sleep(s)

def time_today():
    return datetime.date.today().isoformat()

def time_timestr():
    return datetime.datetime.now().strftime("%H:%M:%S")

def time_year():   
    return datetime.datetime.now().year
def time_month():  
    return datetime.datetime.now().month
def time_day():    
    return datetime.datetime.now().day
def time_hour():   
    return datetime.datetime.now().hour
def time_minute(): 
    return datetime.datetime.now().minute
def time_second(): 
    return datetime.datetime.now().second

# os

def is_int(value, name):
    if isinstance(value, bool) or not isinstance(value, int):
        raise KelpRuntimeError(f"'{name}' require a number")

def os_exit(code):
    is_int(code, 'os.exit')
    sys.stdout.flush()
    raise SystemExit(code)

def os_platform():
    if sys.platform.startswith('win'):
        return 'windows'
    if sys.platform.startswith('linux'):
        return 'linux'
    if sys.platform == 'darwin':
        return 'mac'
    return 'other'

def os_getenv(name):
    if not isinstance(name, str):
        raise KelpRuntimeError(f"os.getenc : {name} needs text")
    return pyos.environ.get(name)

def os_cwd():
    return pyos.getcwd()

# file modules

def is_text(value, name):
    if not isinstance(value, str):
        raise KelpRuntimeError(f"'{name}' needs string")
    return value

MAX_FILE_SIZE = 10000000

def check_path(path, name):
    is_text(path, name)
    if path == '':
        raise KelpRuntimeError(f"'{name}' path cannot be empty")
    if '\0' in path:
        raise KelpRuntimeError(f"'{name}' path is not valid")
    return path

def file_read(path):
    check_path(path, 'file.read')
    try:
        if pyos.path.getsize(path) > MAX_FILE_SIZE:
            raise KelpRuntimeError("file.read: File too large")
        with open(path, 'r', encoding='utf-8') as f:
            return f.read
    except FileNotFoundError:
        raise KelpRuntimeError(f"file.read : '{path}' not found")
    except UnicodeDecodeError:
        raise KelpRuntimeError(f"file.read : '{path}' is not a valid UTF-8 text")
    except OSError:
        raise KelpRuntimeError(f"file.read : Cannot read '{path}'")

def file_write(path, text):
    check_path(path, 'file.write')
    is_text(path, 'file.write')
    if len(text) > MAX_FILE_SIZE:
        raise KelpRuntimeError("file.write : File too large")
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
    except OSError:
        raise KelpRuntimeError(f"file.write : cannot write '{path}'")

def file_append(path, text):
    check_path(path, 'file.append')
    is_text(text, 'file.append')
    if len(text) > MAX_FILE_SIZE:
        raise KelpRuntimeError("file.append: text is too large")
    try:
        with open(path, 'a', encoding='utf-8') as f:
            f.write(text)
    except OSError:
        raise KelpRuntimeError(f"file.append: cannot write '{path}'")
    
def file_exists(path):
    check_path(path, 'file.exists')
    return pyos.path.exists(path)

def file_delete(path):
    check_path(path, 'file.delete')
    if not pyos.path.exists(path):
        raise KelpRuntimeError(f"file.delete: '{path}' not found")
    if pyos.path.isdir(path):
        raise KelpRuntimeError(f"file.delete: '{path}' is a folder, not a file")
    try:
        pyos.remove(path)
    except OSError:
        raise KelpRuntimeError(f"file.delete: cannot delete '{path}'")

def file_size(path):
    check_path(path, 'file.size')
    try:
        return pyos.path.getsize(path)
    except FileNotFoundError:
        raise KelpRuntimeError(f"file.size: '{path}' not found")
    except OSError:
        raise KelpRuntimeError(f"file.size: cannot read '{path}'")

# convert module

def convert_tonumber(s):
    is_text(s, 'convert.number')
    s = s.strip()
    if s == "" or "_" in s:
        raise KelpRuntimeError(f"convert.tonumber : '{s}' not a number")
    try:
        return int(s)
    except ValueError:
        pass
    try:
        result = float(s)
    except ValueError:
        raise KelpRuntimeError(f"convert.tonumber : '{s}' is not a number")
    if not math.isfinite(result):
        raise KelpRuntimeError(f"convert.tonumber : '{s}' is not a number")
    return result

def convert_isnumeric(s):
    is_text(s, 'convert.isnumeric')
    try:
        convert_tonumber(s)
        return True
    except KelpRuntimeError:
        return False

def convert_tohex(n):
    is_int(n, 'convert.tohex')
    return format(n, 'x')

def convert_tobinary(n):
    is_int(n, 'convert.tobinary')
    return format(n, 'b')

def convert_tooctal(n):
    is_int(n, 'convert.tooctal')
    return format(n, 'o')

# helper functions of convert
def parse_base(s, base, digits, name):
    is_text(s, name)
    body = s.removeprefix('-')
    if body == '' or any(ch not in digits for ch in body.lower()):
        raise KelpRuntimeError(f"{name}: '{s}' is not valid")
    return int(s, base)
    
def convert_fromhex(s):
    return parse_base(s, 16, '0123456789abcdef', 'convert.fromhex')

def convert_frombinary(s):
    return parse_base(s, 2, '01', 'convert.frombinary')

MODULES = {
    'math': {
        'pi': math.pi,
        'e': math.e,
        'sqrt':       (math_sqrt, 1),
        'abs':        (math_abs, 1),
        'floor':      (math_floor, 1),
        'ceil':       (math_ceil, 1),
        'cbrt':       (math_cbrt, 1),
        'sign':       (math_sign, 1),
        'sin':        (math_sin, 1),
        'cos':        (math_cos, 1),
        'tan':        (math_tan, 1),
        'asin':       (math_asin, 1),
        'acos':       (math_acos, 1),
        'atan':       (math_atan, 1),
        'radians':    (math_radians, 1),
        'degrees':    (math_degrees, 1),
        'log':        (math_log, 1),
        'log2':       (math_log2, 1),
        'log10':      (math_log10, 1),
        'areacircle': (math_areacircle, 1),
        'circum':     (math_circum, 1),
        'min':   (math_min, 2),
        'max':   (math_max, 2),
        'pow':   (math_pow, 2),
        'atan2': (math_atan2, 2),
        'logb':  (math_logb, 2),
        'hypot': (math_hypot, 2),
        'gcd': (math_gcd, 2),
        'lcm': (math_lcm, 2)}
}

MODULES['random'] = {
    'float' : (random_float, 0),
    'bool' : (random_bool, 0),
    'seed' : (random_seed, 1),
    'int' : (random_int, 2),
    'range' : (random_range, 2),
    'uniform': (random_uniform, 2),
}

MODULES['check'] = {
    'typeof':   (check_typeof, 1),
    'isnull':   (check_isnull, 1),
    'isnumber': (check_isnumber, 1),
    'isint':    (check_isint, 1),
    'isfloat':  (check_isfloat, 1),
    'istext':   (check_istext, 1),
    'isbool':   (check_isbool, 1),
}

MODULES['os'] = {
    'exit':     (os_exit, 1),
    'platform': (os_platform, 0),
    'getenv':   (os_getenv, 1),
    'cwd':      (os_cwd, 0),
}

MODULES['file'] = {
    'read':   (file_read, 1),
    'write':  (file_write, 2),
    'append': (file_append, 2),
    'exists': (file_exists, 1),
    'delete': (file_delete, 1),
    'size':   (file_size, 1),
}

MODULES['convert'] = {
    'tonumber':   (convert_tonumber, 1),
    'isnumeric':  (convert_isnumeric, 1),
    'tohex':      (convert_tohex, 1),
    'tobinary':   (convert_tobinary, 1),
    'tooctal':    (convert_tooctal, 1),
    'fromhex':    (convert_fromhex, 1),
    'frombinary': (convert_frombinary, 1),
}