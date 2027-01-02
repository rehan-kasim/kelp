# os module
The os module talks to your computer: stopping the program, finding your system and reading settings. Load it with 'import os', see modules.md.
```
import os
print(os.platform())
```
### exit
'exit' stops the program right away. It takes a whole number called the exit code. 0 means everything went fine, anything else means something went wrong.
```
print("before")
os.exit(0)
print("never shown")
```
Nothing after 'exit' runs.
### platform
'platform' tells you which system the program runs on.
```
print(os.platform())
```
The answers are windows, linux, mac and other.
### getenv
'getenv' reads an environment variable, a setting your computer keeps outside your program. It takes the name as text.
```
print(os.getenv("USERNAME"))
print(os.getenv("NOPE"))
```
If the variable is not set, you get null. The names depend on your system, USERNAME is a Windows one and USER is the usual one on Linux and mac.
### cwd
'cwd' gives the folder the program was run from, as text.
```
print(os.cwd())
```
This is where relative file paths start, see file.md.