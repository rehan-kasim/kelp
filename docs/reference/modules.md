# Modules in kelp
A module is a collection of ready-made functions and values. Kelp has built-in modules like math and random, and any .kelp file can be a module too.
### import
'import' loads a module. It goes at the top of the file. After that, use the module name, a dot, and the name of what you want.
```
import math

print(math.sqrt(16))
print(math.pi)
```
Values like 'math.pi' have no brackets. Functions like 'math.sqrt' always need them.
### Built-in modules
Kelp comes with these modules, each has its own page in modules/.
* math: roots, rounding, trigonometry, logs, gcd and lcm
* random: random numbers, chances and seeding
* check: find out the type of a value
* time: the clock, the date and sleeping
* os: exit, platform and environment variables
* convert: text to numbers, hex and binary
* file: read, write and delete files
### Your own modules
Any .kelp file can be a module. Put it in the same folder as the file you run, and import it by its name without '.kelp'.

tools.kelp
```
let version = 2

function double(x) {
    return x * 2
}
```
main.kelp
```
import tools

print(tools.double(21))
print(tools.version)
```
Built-in names come first. A file named math.kelp will never be loaded, because 'math' is already a built-in module.