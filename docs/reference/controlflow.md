# Control flow in kelp
Control flow decides which code runs and how many times. Kelp has 'if', 'while' and 'for'. Conditions must be true/false, see operators.md.
### if
'if' runs a block only when the condition is true. 'else if' and 'else' are optional.
```
let age = 21
if (age < 18) {
    print("minor")
} else if (age < 60) {
    print("adult")
} else {
    print("senior")
}
```
Brackets around the condition and curly braces around the block are always needed.
### while
'while' repeats a block as long as the condition is true.
```
let i = 0
while (i < 3) {
    print(i)
    i++
}
```
If the condition never becomes false the loop runs forever, so always change something inside it.
### for
'for' is a while loop with the setup and update written in one line. It has three parts: a starting value, a condition and an update.
```
for (let i = 0; i < 3; i++) {
    print(i)
}
```
* The first part must be 'let' or an assignment
* The last part must be an assignment, '++' or '--'
* A variable made with 'let' in the for line only exists inside the loop
### break
'break' stops the loop right away.
```
for (let i = 0; i < 10; i++) {
    if (i == 3) {
        break
    }
    print(i)
}
```
### continue
'continue' skips the rest of the block and goes to the next round.
```
for (let i = 0; i < 5; i++) {
    if (i == 2) {
        continue
    }
    print(i)
}
```
In a 'for' loop, 'continue' still runs the update part.
## Features
* Only true/false works as a condition.
* 'break' and 'continue' affect the closest loop.