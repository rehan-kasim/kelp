# check module
The check module tells you what type a value is. Load it with 'import check', see modules.md.
```
import check
print(check.typeof(5))
```
### typeof
'typeof' gives the type as text.
```
print(check.typeof(5))
print(check.typeof("hi"))
print(check.typeof(true))
print(check.typeof(null))
```
The answers are number, text, true/false and null. Whole numbers and decimals are both number, see types.md.
### is functions
These give back true or false.
```
print(check.isnull(null))
print(check.isnumber(5))
print(check.isint(5))
print(check.isfloat(5.5))
print(check.istext("hi"))
print(check.isbool(true))
```
* isnull(x) is true if x is null
* isnumber(x) is true for whole numbers and decimals
* isint(x) is true only for whole numbers
* isfloat(x) is true only for decimals
* istext(x) is true for text
* isbool(x) is true for true and false