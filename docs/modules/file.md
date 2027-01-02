# file module
The file module reads and writes text files. Load it with 'import file', see modules.md.
```
import file
file.write("notes.txt", "hello")
print(file.read("notes.txt"))
```
### read
'read' gives back everything in a file as text.
```
print(file.read("notes.txt"))
```
### write
'write' puts text in a file. If the file already exists it is replaced, so be careful with the name. It gives back null.
```
file.write("notes.txt", "hello")
```
'write' only takes text, so use str() for numbers.
```
file.write("score.txt", str(42))
```
### append
'append' adds text to the end of a file. If the file does not exist it is made.
```
file.append("notes.txt", " world")
```
### exists
'exists' gives true or false.
```
print(file.exists("notes.txt"))
```
### size
'size' gives the size of a file in bytes.
```
print(file.size("notes.txt"))
```
### delete
'delete' removes a file. It gives an error if the file is not there, and it refuses to delete folders.
```
file.delete("notes.txt")
```
## Notes
* Paths start from the folder you run the command in, not the folder of the script. This is different from import, see modules.md
* Files are read and written as UTF-8 text, so binary files like images give an error
* The size limit is 10 MB for both reading and writing
* Every path must be text and cannot be empty
* There is no undo for write and delete