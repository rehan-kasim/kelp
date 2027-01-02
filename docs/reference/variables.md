# Variables in kelp
There are to ways two declare variables in kelp. 'let' and 'const', Variables declared inside { } is only for the function itself this happens becuase of block scope. You will more about this in functions.md.
### let
'let' is a keyword used to declare mutable variables in kelp. Which means variables declared using 'let' can be changed.
```
let name = "Joe"
let age = 21
let alive = true
```
### const
'const' is a keyword used to declare im-mutable variables in kelp. Which means variables declared using 'const' cannot be changed.
```
const name = "Joe"
```
See in the above code if we reasign name then it will give an error. So we only use const with those values that dont need to be changed in future
## Features
* A varibles declared without any value results in null assigned to it. ```const value``` ```let value```
## Assignment forms
* a = 10 (a is equal to 10)
* a += 10 (a = a + 10)
* a -= 10 (a = a - 10)
* a *= 10 (a = a * 10)
* a /= 10 (a = a / 10)
* a %= 10 (a = a % 10)
* a++ (a = a + 1)
* a-- (a = a - 1)
