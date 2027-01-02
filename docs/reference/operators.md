# Operators in kelp
Operators are symbols that do something with values. Kelp has arithmetic, comparison and logical operators. Kelp is strict about types, so most operators only work on the types they make sense for.
### Arithmetic
These work on numbers.
```
print(10 + 5)
print(10 - 5)
print(10 * 5)
print(10 / 4)
print(10 % 3)
print(2 ** 3)
print(-5)
```
* '+' adds
* '-' subtracts
* '*' multiplies
* '/' divides (the result is always a decimal)
* '%' gives the remainder
* '**' power
* '-' minus
### Text with +
'+' is the only operator that works on text. It joins text with text, or text with a number.
```
print("Hello " + "Joe")
print("Age: " + 21)
```
Every other operator on text gives an error. true/false and null cannot be used with '+' at all, not even with text.
### Comparison
Comparison operators give back true or false.
```
print(5 == 5)
print(5 != 3)
print(5 > 3)
print(5 < 3)
print(5 >= 5)
print(5 <= 3)
```
* '==' equal to
* '!=' not equal to
* '>' greater than
* '<' less than
* '>=' greater than or equal to
* '<=' less than or equal to
### Logical
Logical operators combine true/false values.
```
let age = 21
print(age > 18 and age < 30)
print(age < 18 or age > 60)
print(not alive)
```
* 'and' is true only if both sides are true
* 'or' is true if at least one side is true
* 'not' flips the boolean
### Assignment
Assignment operators change a variable. See variables.md for the full list.
```
score += 5
score++
```
'++' and '--' are statements, you cannot use them inside another expression like `print(a++)`.
## Order of operations
Operators that bind tighter go first. From lowest to highest:
1. 'or'
2. 'and'
3. 'not'
4. '==' '!=' '<' '>' '<=' '>='
5. '+' '-'
6. '*' '/' '%'
7. '-' (negative)
8. '**'
Use brackets if you are not sure.
```
print(2 + 3 * 4)
print((2 + 3) * 4)
```
The first prints 14 and the second prints 20.
## Features
* kelp goes from right to left to solve something and also uses BODMAS