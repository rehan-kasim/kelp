# Functions in kelp
A function is a block of code with a name that you can run again and again. Functions are declared with the 'function' keyword and run by calling their name with brackets.
### Declaring
```
function greet(name) {
    print("Hello " + name)
}

greet("Joe")
```
A function can take any number of values, called parameters, separated by commas. It can also take none.
```
function hello() {
    print("Hello")
}
```
### return
'return' sends a value back to where the function was called and stops the function.
```
function add(a, b) {
    return a + b
}

let total = add(2, 3)
print(total)
```
A function with no 'return', gives back null.
### Recursion
A function can call itself.
```
function fact(n) {
    if (n <= 1) {
        return 1
    }
    return n * fact(n - 1)
}

print(fact(5))
```
## Scope
Variables made inside a function or a { } block only exist there. This is called block scope.
```
function test() {
    let x = 10
    print(x)
}

test()
print(x)
```
The last line gives an error because 'x' only lives inside 'test'. A function can read variables from the file it was written in, and it can change them too, unless they are 'const'.
```
let count = 0

function bump() {
    count++
}

bump()
print(count)
```
This prints 1.