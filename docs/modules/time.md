# time module
The time module gives the clock, the date and a way to wait. Load it with 'import time', see modules.md.
```
import time
print(time.today())
```
### Date and time as text
```
print(time.today())
print(time.timestr())
```
* today() gives the date like 2027-01-02
* timestr() gives the time like 14:30:05
### Parts of the date
These give whole numbers and take no values.
```
print(time.year())
print(time.month())
print(time.day())
print(time.hour())
print(time.minute())
print(time.second())
```
### Timing your code
```
let start = time.clock()
time.sleep(1)
print(time.clock() - start)
```
* clock() is a timer for measuring how long something takes. Subtract two readings to get the seconds between them
* now() gives the seconds since 1970, and is for the actual date and time

Use clock() to time code and now() for the real time. Do not mix them up.
### sleep
'sleep' pauses the program for a number of seconds, and gives back null.
```
print("wait")
time.sleep(2)
print("done")
```
sleep takes a number from 0 to 60, decimals like 0.5 work.