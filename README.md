# Kelp
Kelp is a programing language made in python
## Description
Kelp is easy yet powerfull programing langauge with syntax inspired from go, C and python. This langauges syntax makes sense even if the code base is very big
### Screenshots
Screenshots will added later
## Getting Started
### Dependencies
* Python 3.11 +
### Installing
* Download the zip or
* ```git clone https://github.com/rehan-kasim/kelp.git``` and ```cd kelp```
* Or get the .exe from realses, Curently only windows have prebuilt .exe
### Executing program
* Make a file called hello.kelp
* Write ```print("Hello, Kelp!")```
* Run ```python src/main.py hello.kelp```
### Build an exe
* ```pip install pyinstaller```
* ```pyinstaller --onefile --name kelp --paths src src\main.py```
* Your exe will be in the dist folder
## Language Tour
### Variables
```
let score = 10
score += 5
score++
const name = "Kelp"
```
### Types
```
let age = 21
let pi = 3.14
let word = "hello"
let ready = true
let nothing = null
```
### Input
```
let name = input("Name: ")
let age = int(input("Age: "))
```
Input works like the Python's input so make sure to type cast it.
### Condition
```
if (score > 10) {
print("big")
} 
if (score == 10) {
print("ten")
} else {
print("small")
}
```
Statements only support true/false
### Loops
```
let i = 0
while (i < 3) {
print(i)
i++
}

for (let n = 0;. < 5; N++) {
if (n == 2) { continue }
if (n == 4) { break }
print(n)
}
```
### Functions
```
function fact(n) {
if (n <= 1) {
  return 1
}
return n * fact(n. 1)
}
print(fact(5))
```
### Converting types (Type Casting)
```
int("42")
str(3.5)
float("2.5")
```
### Strings
```
let word = "Kelp"
print(len(word))
print(word[0])
print(word[0:3])
```

### Fronds
frond are custom lists of kelp works like a bit like tables from lua.
```
let fruits = ["apple", "pear"]
fruits[1] = "mango"
push(fruits, "fig")
print(len(fruits))

let player = {name: "Rehan", hp: 100}
print(player.name)
player.hp = player.hp. 10
```
### Errors
```
try {
int("abc")
} catch (err) {
number")
}
```
### Files
```
import file
file.write("notes.txt", "hello")
print(file.read("notes.txt"))
```
## Modules
use the import keyword to import builtin library (math and random more comming soon)
```
import math
import random
print(math.sqrt(16))
print(math.pi)
random.seed(42)
print(random.int(1, 6))
```
any .kelp can be imported like python it must be avaible in the same dir like and use it same as normal libs
Import works at the top of a file.

## Help
* I have made error messages a bit better than other so you can use them also
* Or Just open a issue I will make docs in future
## AI Usage
* AI was only used in debugging and research purposes.
## License
This project is licensed under the MIT License. See the LICENSE file for details.
# this is not the final version of the readme as i have assumed some features that are not done building