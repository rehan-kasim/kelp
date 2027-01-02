# Comments in kelp
Comments are notes for people reading the code. Kelp ignores them when the program runs. There are two kinds, one for a single line and one for many lines.
### Single line
'#' starts a comment. Everything after it on that line is ignored.
```
# this is a comment
let age = 21  # this is also a comment
print(age)
```
### Multi line
#* starts a comment and *# ends it. Everything in between is ignored.
```
#* this comment
   goes over
   many lines *#
print("hello")
```
It can also sit in the middle of a line.
```
let a = 1 #* not used *# + 2
```