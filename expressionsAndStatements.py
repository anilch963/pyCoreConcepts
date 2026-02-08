# PYTHON EXPRESSIONS AND STATEMENTS

print("=" * 50)
print("EXPRESSIONS")
print("=" * 50)

# EXPRESSIONS: Code that returns a value

# Arithmetic Expressions
x = 10
y = 3
print(f"Addition: {x + y}")           # 13
print(f"Subtraction: {x - y}")        # 7
print(f"Multiplication: {x * y}")     # 30
print(f"Division: {x / y}")           # 3.333...
print(f"Floor Division: {x // y}")    # 3
print(f"Modulus: {x % y}")            # 1
print(f"Exponentiation: {x ** y}")    # 1000

# String Expressions
str1 = "Hello"
str2 = "World"
print(f"String Concatenation: {str1 + ' ' + str2}")  # Hello World
print(f"String Repetition: {str1 * 3}")              # HelloHelloHello
print(f"String Length: {len(str1)}")                 # 5

# Comparison Expressions (Return Boolean)
print(f"10 > 5: {10 > 5}")                           # True
print(f"10 < 5: {10 < 5}")                           # False
print(f"10 == 10: {10 == 10}")                       # True
print(f"10 != 5: {10 != 5}")                         # True
print(f"10 >= 10: {10 >= 10}")                       # True
print(f"10 <= 5: {10 <= 5}")                         # False

# Logical Expressions
a = True
b = False
print(f"True and False: {a and b}")                  # False
print(f"True or False: {a or b}")                    # True
print(f"not True: {not a}")                          # False

# Membership Expressions
list1 = [1, 2, 3, 4, 5]
print(f"3 in list1: {3 in list1}")                  # True
print(f"10 in list1: {10 in list1}")                # False
print(f"3 not in list1: {3 not in list1}")          # False

# Identity Expressions
x = [1, 2, 3]
y = [1, 2, 3]
z = x
print(f"x == y: {x == y}")                          # True (same value)
print(f"x is y: {x is y}")                          # False (different objects)
print(f"x is z: {x is z}")                          # True (same object)
print(f"x is not y: {x is not y}")                  # True

# Conditional Expression (Ternary Operator)
age = 20
status = "Adult" if age >= 18 else "Minor"
print(f"Age {age}: {status}")                       # Adult

result = "Even" if 10 % 2 == 0 else "Odd"
print(f"10 is {result}")                            # Even

# List/Dictionary/Set Expressions
list_expr = [1, 2, 3, 4, 5]
print(f"List Expression: {list_expr}")

dict_expr = {"name": "Alice", "age": 30}
print(f"Dictionary Expression: {dict_expr}")

set_expr = {1, 2, 3, 3, 2}
print(f"Set Expression: {set_expr}")                # {1, 2, 3}

# List Comprehension (Expression)
squares = [x**2 for x in range(1, 6)]
print(f"List Comprehension: {squares}")             # [1, 4, 9, 16, 25]

# Dictionary Comprehension (Expression)
squared_dict = {x: x**2 for x in range(1, 4)}
print(f"Dictionary Comprehension: {squared_dict}")  # {1: 1, 2: 4, 3: 9}

# Set Comprehension (Expression)
squared_set = {x**2 for x in range(1, 4)}
print(f"Set Comprehension: {squared_set}")          # {1, 4, 9}

# Generator Expression
gen = (x**2 for x in range(1, 6))
print(f"Generator Expression: {list(gen)}")         # [1, 4, 9, 16, 25]

# Lambda Expression
multiply = lambda x, y: x * y
print(f"Lambda Expression: {multiply(3, 4)}")       # 12

# Function Call Expression
def add(a, b):
    return a + b

print(f"Function Call Expression: {add(5, 3)}")     # 8

# Slicing Expression
text = "Python"
print(f"Slicing: {text[0:3]}")                      # Pyt
print(f"Slicing: {text[::2]}")                      # Pto

# Indexing Expression
numbers = [10, 20, 30, 40, 50]
print(f"Indexing: {numbers[0]}")                    # 10
print(f"Negative Indexing: {numbers[-1]}")          # 50

# Attribute Access Expression
class Person:
    def __init__(self, name):
        self.name = name

person = Person("John")
print(f"Attribute Access: {person.name}")           # John

# Method Call Expression
message = "hello"
print(f"Method Call: {message.upper()}")            # HELLO

print("\n" + "=" * 50)
print("STATEMENTS")
print("=" * 50)

# STATEMENTS: Code that performs an action but doesn't return a value

# Assignment Statement
x = 10
y = 20
z = x + y

# Multiple Assignment Statement
a, b, c = 1, 2, 3

# Expression Statement
10 + 5              # Valid but result is discarded
"Hello"             # Valid but result is discarded

# If Statement
age = 18
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# If-Elif-Else Statement
score = 75
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# For Loop Statement
print("\nFor Loop:")
for i in range(1, 4):
    print(f"Iteration {i}")

# For Loop with List
print("\nFor Loop with List:")
colors = ["red", "green", "blue"]
for color in colors:
    print(f"Color: {color}")

# For Loop with enumerate()
print("\nFor Loop with enumerate:")
for index, color in enumerate(colors):
    print(f"Index {index}: {color}")

# For Loop with break
print("\nFor Loop with break:")
for i in range(1, 6):
    if i == 3:
        break
    print(i)  # 1, 2

# For Loop with continue
print("\nFor Loop with continue:")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)  # 1, 2, 4, 5

# For Loop with else
print("\nFor Loop with else:")
for i in range(1, 4):
    print(i)
else:
    print("Loop completed")

# While Loop Statement
print("\nWhile Loop:")
count = 1
while count <= 3:
    print(f"Count: {count}")
    count += 1

# While Loop with break
print("\nWhile with break:")
count = 1
while True:
    if count > 3:
        break
    print(count)
    count += 1

# While Loop with continue
print("\nWhile with continue:")
count = 1
while count <= 5:
    count += 1
    if count == 3:
        continue
    print(count)  # 2, 4, 5, 6

# While Loop with else
print("\nWhile with else:")
count = 1
while count <= 3:
    print(count)
    count += 1
else:
    print("Loop completed")

# Try-Except Statement
print("\nTry-Except:")
try:
    result = 10 / 2
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Cannot divide by zero")

# Try-Except with multiple except
print("\nTry-Except Multiple:")
try:
    num = int("abc")
except ValueError:
    print("Invalid integer")
except TypeError:
    print("Type error")

# Try-Except-Else Statement
print("\nTry-Except-Else:")
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Error occurred")
else:
    print(f"Success: {result}")

# Try-Except-Finally Statement
print("\nTry-Except-Finally:")
try:
    file = open("nonexistent.txt", "r")
except FileNotFoundError:
    print("File not found")
finally:
    print("Cleanup code runs always")

# Function Definition Statement
def greet(name):
    """This is a function statement"""
    return f"Hello, {name}!"

print(greet("Alice"))

# Class Definition Statement
class Animal:
    """This is a class statement"""
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

dog = Animal("Dog")
print(dog.speak())

# Import Statement
import math
print(f"Square root of 16: {math.sqrt(16)}")

# From-Import Statement
from math import pi, sqrt
print(f"Pi: {pi}")
print(f"Square root of 9: {sqrt(9)}")

# Pass Statement (Does nothing)
if True:
    pass  # Placeholder

# Del Statement
x = 10
del x
# print(x)  # Would raise NameError

# Assert Statement
age = 20
assert age >= 18, "Age must be at least 18"
print("Age assertion passed")

# Return Statement (Inside function)
def get_value():
    return 42

print(f"Returned value: {get_value()}")

# Yield Statement (Inside generator)
def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

print("Generator:")
for num in count_up(3):
    print(num)

# Raise Statement
try:
    raise ValueError("This is an error")
except ValueError as e:
    print(f"Caught error: {e}")

# With Statement (Context Manager)
print("\nWith Statement:")
data = "Hello World"
# with open("test.txt", "w") as f:
#     f.write(data)
print("File would be written with context manager")

# Global Statement
global_var = 10

def modify_global():
    global global_var
    global_var = 20

modify_global()
print(f"Modified global: {global_var}")

# Nonlocal Statement
def outer():
    x = 10
    
    def inner():
        nonlocal x
        x = 20
    
    inner()
    print(f"After inner: {x}")

outer()

print("\n" + "=" * 50)
print("KEY DIFFERENCES")
print("=" * 50)
print("""
EXPRESSIONS:
- Return a value
- Can be used on right side of assignment
- Can be used as function arguments
- Examples: 10 + 5, x > y, x if condition else y

STATEMENTS:
- Perform an action
- Don't return a value
- Create control flow
- Examples: if, for, while, def, class, return
""")
