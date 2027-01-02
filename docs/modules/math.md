# math module
The math module has numbers and functions for maths. Load it with 'import math', see modules.md.
```
import math
print(math.sqrt(16))
print(math.pi)
```
### Constants
These have no brackets.
* math.pi is 3.14159...
* math.e is 2.71828...
### Basics
```
print(math.abs(-5))
print(math.min(3, 9))
print(math.max(3, 9))
print(math.sign(-4))
```
* abs(x) removes the minus sign
* min(a, b) gives the smaller one
* max(a, b) gives the bigger one
* sign(x) gives -1, 0 or 1
### Rounding
```
print(math.floor(2.7))
print(math.ceil(2.1))
```
* floor(x) rounds down, so 2.7 gives 2
* ceil(x) rounds up, so 2.1 gives 3
Both give whole numbers.
### Powers and roots
```
print(math.sqrt(16))
print(math.cbrt(27))
print(math.pow(2, 10))
```
* sqrt(x) is the square root and it always gives a decimal, so sqrt(16) is 4.0
* cbrt(x) is the cube root (needs Python 3.11 or newer)
* pow(a, b) is a to the power b, the same as a ** b
### Logs
```
print(math.log(1))
print(math.log2(8))
print(math.log10(1000))
print(math.logb(8, 2))
```
* log(x) is the natural log
* log2(x) is log base 2
* log10(x) is log base 10
* logb(x, base) is log with any base
### Trigonometry
Angles are in radians, not degrees.
```
print(math.sin(math.pi / 2))
print(math.degrees(math.pi))
print(math.radians(180))
```
* sin(x), cos(x), tan(x)
* asin(x), acos(x), atan(x)
* atan2(y, x) gives the angle of the point (x, y)
* radians(x) changes degrees to radians
* degrees(x) changes radians to degrees

asin and acos only accept numbers from -1 to 1.
### Geometry
```
print(math.areacircle(5))
print(math.circum(5))
print(math.hypot(3, 4))
```
* areacircle(r) is the area of a circle with radius r
* circum(r) is the distance around a circle with radius r
* hypot(a, b) is the long side of a right triangle, so hypot(3, 4) is 5.0

Radius and sides cannot be negative.
### Whole number functions
These only take whole numbers. 2.5 or true gives an error.
```
print(math.gcd(12, 18))
print(math.lcm(4, 6))
```
* gcd(a, b) is the biggest number that divides both
* lcm(a, b) is the smallest number both divide into