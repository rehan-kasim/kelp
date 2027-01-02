# Input and output in kelp
Kelp can show values with 'print' and read text from the user with 'input'.
### print
'print' shows a value and moves to the next line. true/false shows as true and false, and null shows as null.
```
print("Hello")
print(21)
print(true)
print(null)
```
'print' takes exactly one value. To show more, join them with '+', see operators.md.
```
let name = "Joe"
let age = 21
print("Name: " + name + ", age: " + age)
```
### input
'input' waits for the user to type something and press enter. It gives back what they typed.
```
let name = input("Your name: ")
print("Hi " + name)
```
'input' always gives back text, Use 'int' or 'float' to change it, see types.md.
```
let age = int(input("Age: "))
print(age + 1)
```
If the user types something that is not a number, 'int' gives an error.
### No prompt
```
let line = input()
```
The prompt must be text. input(5) gives an error, so write input("5") or use str().