# random module
The random module gives random numbers and chances. Load it with 'import random', see modules.md.
```
import random
print(random.int(1, 6))
```
### Numbers
```
print(random.float())
print(random.int(1, 6))
print(random.range(0, 10))
print(random.uniform(1.5, 3.5))
```
* float() gives a decimal from 0 up to, but not including, 1
* int(a, b) gives a whole number from a to b, both included
* range(a, b) gives a whole number from a up to b, but not including b
* uniform(a, b) gives a decimal between a and b
### Chances
These give back true or false.
```
print(random.bool())
```
* bool() is true or false
### Seed
A seed makes the random numbers repeat the same way every run. This is useful for testing.
```
random.seed(42)
print(random.int(1, 100))
print(random.int(1, 100))
```
seed makes the random give same output each run.