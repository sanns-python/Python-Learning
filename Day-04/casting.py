''' Type Casting in Python 🐍
Type Casting means converting one data type into another data type.

For example:
- Integer → String
- String → Integer
- Float → Integer
- Integer → Float

1. Types of Type Casting
Python has two types of type casting:
1. Implicit Type Casting – Python automatically converts the data type.
2. Explicit Type Casting – We manually convert the data type.

Implicit Type Casting
Python automatically converts a smaller data type into a larger compatible data type.
'''
a = 10
b = 5.5
c = a + b
print(c)
print(type(c))

'''
Here, Python automatically converts int into float.

Explicit Type Casting
We manually convert one data type into another using built-in functions.
Function	Conversion
int()	Converts into integer
float()	Converts into float
str()	Converts into string
bool()	Converts into boolean
list()	Converts into list
tuple()	Converts into tuple
set()	Converts into set

Example 1: Explicit'''
a = "100"
b = int(a)
print(b)
print(type(b))

#float()
a = 10
b = float(a)
print(b)
print(type(b))

#str()
a = 100
b = str(a)
print(b)
print(type(b))

#bool()
a = 1
b = bool(a)
print(b)
print(type(b))

