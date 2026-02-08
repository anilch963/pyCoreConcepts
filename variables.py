# PYTHON VARIABLES

# Variable Assignment
x = 10
y = 20
z = x + y
print(f"x = {x}, y = {y}, z = {z}")

# Multiple Assignment
a, b, c = 5, 10, 15
print(f"a = {a}, b = {b}, c = {c}")

# Multiple Assignment with Same Value
x = y = z = 0
print(f"x = {x}, y = {y}, z = {z}")

# Unpacking
colors = ["red", "green", "blue"]
r, g, b = colors
print(f"Colors: {r}, {g}, {b}")

# Unpacking with *
first, *middle, last = [1, 2, 3, 4, 5]
print(f"first = {first}, middle = {middle}, last = {last}")

# Data Types
integer_var = 42                    # int
float_var = 3.14                    # float
string_var = "Hello"                # str
bool_var = True                     # bool
list_var = [1, 2, 3]               # list
tuple_var = (1, 2, 3)              # tuple
dict_var = {"key": "value"}         # dict
set_var = {1, 2, 3}                # set
none_var = None                     # NoneType

# Type Checking
print(type(integer_var))            # <class 'int'>
print(type(float_var))              # <class 'float'>
print(type(string_var))             # <class 'str'>
print(isinstance(integer_var, int)) # True
print(isinstance(float_var, (int, float))) # True

# Variable Naming Conventions
my_variable = 10              # snake_case (recommended for variables)
MyVariable = 20               # PascalCase (for classes)
MY_CONSTANT = 30              # UPPER_CASE (for constants)
_private_var = 40             # underscore prefix (convention for private)
__dunder_var__ = 50           # dunder (double underscore, special)

# Valid Variable Names
_var = 1
var123 = 2
_123var = 3
VAR = 4

# Invalid Variable Names (commented out - would cause errors)
# 123var = 1           # Cannot start with number
# var-name = 1         # Cannot use hyphen
# var name = 1         # Cannot have space
# var@name = 1         # Cannot use special characters

# Variable Scope

# Global Scope
global_var = "I'm global"

def function_scope():
    # Local Scope
    local_var = "I'm local"
    print(global_var)  # Can access global
    print(local_var)   # Can access local
    
    def nested_scope():
        # Nested Scope
        nested_var = "I'm nested"
        print(global_var)
        print(local_var)
        print(nested_var)
    
    nested_scope()

function_scope()

# Modifying Global Variable in Function
counter = 0

def increment():
    global counter
    counter += 1
    return counter

print(f"Counter: {increment()}")  # 1
print(f"Counter: {increment()}")  # 2

# Modifying Nonlocal Variable in Nested Function
def outer():
    value = 5
    
    def inner():
        nonlocal value
        value += 1
        return value
    
    print(f"Inner: {inner()}")  # 6
    print(f"Outer: {value}")    # 6

outer()

# Dynamic Typing
var = 10
print(f"var = {var}, type = {type(var)}")
var = "Hello"
print(f"var = {var}, type = {type(var)}")
var = [1, 2, 3]
print(f"var = {var}, type = {type(var)}")

# Type Conversion
str_to_int = int("42")
print(f"String to Int: {str_to_int}")

str_to_float = float("3.14")
print(f"String to Float: {str_to_float}")

int_to_str = str(123)
print(f"Int to String: {int_to_str}")

int_to_bool = bool(1)
print(f"Int to Bool: {int_to_bool}")

# Constants (Convention)
PI = 3.14159
GRAVITY = 9.8
MAX_SIZE = 100

# Checking Variable Existence
if 'x' in locals():
    print("Variable 'x' exists in local scope")

if 'global_var' in globals():
    print("Variable 'global_var' exists in global scope")

# Deleting Variables
temp_var = "temporary"
print(f"Before delete: {temp_var}")
del temp_var
# print(temp_var)  # Would raise NameError

# Variable Memory Address
x = 10
print(f"Memory address of x: {id(x)}")

y = 10
print(f"Memory address of y: {id(y)}")
print(f"x and y point to same object: {x is y}")  # True (for small integers)

# Lists (different for mutable objects)
list1 = [1, 2, 3]
list2 = [1, 2, 3]
print(f"list1 is list2: {list1 is list2}")  # False (different objects)
print(f"list1 == list2: {list1 == list2}")  # True (same content)

# Variable Annotations (Type Hints) - Python 3.5+
from typing import List, Dict, Tuple

name: str = "Alice"
age: int = 30
height: float = 5.6
is_student: bool = False
grades: List[int] = [85, 90, 78]
person: Dict[str, str] = {"name": "Bob", "city": "NYC"}
coordinates: Tuple[int, int] = (10, 20)

# Class Variables vs Instance Variables
class Dog:
    species = "Canis familiaris"  # Class variable (shared by all instances)
    
    def __init__(self, name):
        self.name = name          # Instance variable (unique to each instance)

dog1 = Dog("Buddy")
dog2 = Dog("Max")

print(f"Dog1 name: {dog1.name}, species: {dog1.species}")
print(f"Dog2 name: {dog2.name}, species: {dog2.species}")

# Frozen Variables (using dataclass)
from dataclasses import dataclass

@dataclass(frozen=True)
class ImmutablePoint:
    x: int
    y: int

point = ImmutablePoint(10, 20)
print(f"Point: ({point.x}, {point.y})")
# point.x = 30  # Would raise FrozenInstanceError

# Lambda Variables
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# Dictionary Comprehension Variables
squared_dict = {x: x**2 for x in range(1, 6)}
print(f"Squared dict: {squared_dict}")

# List Comprehension Variables
squared_list = [x**2 for x in range(1, 6)]
print(f"Squared list: {squared_list}")

# Variable Shadowing
x = "global"
def test_shadowing():
    x = "local"  # Shadows global x
    print(x)     # Prints "local"

test_shadowing()
print(x)         # Prints "global"

print("\n--- Variable Summary ---")
print("1. Variables are dynamically typed")
print("2. Follow naming conventions (snake_case)")
print("3. Use meaningful names")
print("4. Understand scope (global, local, nonlocal)")
print("5. Use type hints for clarity")
print("6. Constants are written in UPPER_CASE")
