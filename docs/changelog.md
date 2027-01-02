# Kelp v0.0.1 alpha
## What is new
It is the first release so everything is new.
### Language
* Variables with let and const
* Assignment like a += 1, a++ and a--
* Numbers, text, true/false and null
* Normal operators and and, or, not
* if, else if, else
* while and for loops with break and continue
* Functions with return, recursion works too
* int(), str(), float() and bool() to change types
* Comments with # and #* *#
* input() to read from the user
* Errors tell you the line and column
### Modules
* import works for built in modules and your own .kelp files
* Circular imports work, it took me a while to fix that
* math, random, string, check, convert, time, os and file
### Other
* tests/test.kelp checks every feature in one go
* tests/run_tests.py runs the error cases
* Docs are in the docs folder
## How to run
* Download kelp.exe below and run ```kelp.exe yourfile.kelp```
* Or clone the repo and run ```python src/main.py yourfile.kelp```
* Needs Python 3.10 or newer, 3.11 if you want math.cbrt
* Files must end in .kelp
## Not there yet
* No lists, it would have taken too long
* No try / catch
* No word[0], use string.charat and string.slice
* No optional arguments in functions
* Functions cannot be stored in variables
* bool(5) gives 5 instead of true, yes i know
* You can only import files from the same folder
## Help
* If something breaks open an issue with your code and the error
* Or ask Chatgpt, i would do the same