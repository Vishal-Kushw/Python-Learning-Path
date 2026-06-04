"""

Python data type are actully classes, and the defiend variable are their instance or object. Since python is dynamically typed, 
the data type of variable is determine at the runtime based on the assigned value.

Types of Data Types in Python

* Numeric Data Types
    * int 
    * flot
    * complex

* String Data Types

* Sequence Data Types
    * list
    * tuple
    * range

* Binary Data Types
    * bytes
    * bytearray
    * memoryview

* Dictionary Data Type

* Set Data Type
    * set
    * frozenset

* Boolean Data Type
* None Type

"""

# 1. Python Numric Datatype
var1 = 1       # int (signed integers)
var2 = True    # bool data type
var3 = 10.023  # float  (floating point real values)
var4 = 10+3j   # complex (complex numbers)




# 2. Python String Data Type
"""Now as the other language string for the pyton is the same s a sequence of one or more Unicode characters, 
enclosed in single, double or triple quotation marks (also called inverted commas). 
Python strings are immutable which means when you perform an operation on strings, 
you always produce a new string object of the same type, rather than mutating an existing string."""

str = 'Hello World!'

print (str)          # Prints complete string
print (str[0])       # Prints first character of the string
print (str[2:5])     # Prints characters starting from 3rd to 5th
print (str[2:])      # Prints string starting from 3rd character
print (str * 2)      # Prints string two times
print (str + "TEST") # Prints concatenated string


#3. Python Sequence Data Types
"""Sequence is the collection datatype. It is an ordered collection of items. Items in the sequence have a position index starting with 0, 
It conputalltly similar to the another langauge like Java, Kotlin etc..

 There are following three sequence data types defined in Python.

* List Data Type
* Tuple Data Type
* Range Data Type

"""
# (a) Python List Data Type
list = [ 'abcd', 786 , 2.23, 'john', 70.2 ]
tinylist = [123, 'john']

# (b) Python Tuple Data Type
tuple = ( 'abcd', 786 , 2.23, 'john', 70.2  )
tinytuple = (123, 'john')

# (c) Python Range Data Type
for i in range(5):
  print(i)





