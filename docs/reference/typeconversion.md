# Types in kelp
Every value in kelp has a type. Kelp has four: number, text, true/false and null. It is strict, so types are never changed behind your back.
### Number
Whole numbers and decimals.
```
let age = 21
let pi = 3.14
```
'/' always gives a decimal, so 10 / 5 gives 2.0.
### Text
Text goes inside double quotes. Use '+' to join text, see operators.md.
```
let name = "Joe"
print("Hello " + name)
```
### true/false
Only two values, true and false. Conditions and logical operators need these, see control_flow.md.
```
let alive = true
let done = false
```
### null
null means no value. A variable declared without a value is null.
```
let nothing = null
let empty
```
null cannot be used in arithmetic or ordered with '<' and '>'.
## Converting types
Use 'int', 'str', 'float' and 'bool' to change one type into another.
```
print(int("42"))
print(float("2.5"))
print(str(3.5))
print(bool("true"))
* 'int' and 'float' turn text or numbers into numbers.
* 'str' turns anything into text
* 'bool' turns the text "true" or "false" into true/false
* null and true/false cannot be turned into numbers
* Text that is not a number gives an error, so int("abc") fails
## Checking a type
The check module tells you what type a value is, see modules.md.
```
import check
print(check.typeof(5))
print(check.isnull(null))
```