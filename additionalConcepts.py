# COMPREHENSIVE PYTHON CONCEPTS
# Covering: Docstrings, User Input, Modules, Polymorphism, Operator Overloading, etc.

print("=" * 60)
print("ADDITIONAL PYTHON CONCEPTS")
print("=" * 60)

# ========== DOCSTRINGS ==========
print("\n" + "=" * 60)
print("DOCSTRINGS")
print("=" * 60)

def function_with_docstring(x, y):
    """
    Calculate the sum of two numbers.
    
    Args:
        x (int): First number
        y (int): Second number
    
    Returns:
        int: Sum of x and y
    
    Example:
        >>> function_with_docstring(5, 3)
        8
    """
    return x + y

print(f"Result: {function_with_docstring(5, 3)}")
print(f"\nDocstring:\n{function_with_docstring.__doc__}")

class DocumentedClass:
    """
    This is a documented class.
    
    It demonstrates proper documentation practices.
    """
    
    def __init__(self, name):
        """Initialize with a name."""
        self.name = name
    
    def greet(self):
        """Greet the person."""
        return f"Hello, {self.name}!"

obj = DocumentedClass("Alice")
print(f"\nClass docstring:\n{DocumentedClass.__doc__}")
print(f"Method docstring:\n{DocumentedClass.greet.__doc__}")

# ========== USER INPUT ==========
print("\n" + "=" * 60)
print("USER INPUT")
print("=" * 60)

# Example of input() - commented to prevent blocking
# name = input("What is your name? ")
# print(f"Nice to meet you, {name}!")

# age_str = input("How old are you? ")
# age = int(age_str)
# print(f"You are {age} years old")

print("(User input examples are commented to prevent blocking)")

# ========== POLYMORPHISM ==========
print("\n" + "=" * 60)
print("POLYMORPHISM")
print("=" * 60)

class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Woof!"

class Cat(Animal):
    def sound(self):
        return "Meow!"

class Bird(Animal):
    def sound(self):
        return "Tweet!"

# Polymorphic behavior
animals = [Dog(), Cat(), Bird()]
print("Animals and their sounds:")
for animal in animals:
    print(f"  {animal.__class__.__name__}: {animal.sound()}")

# ========== OPERATOR OVERLOADING ==========
print("\n" + "=" * 60)
print("OPERATOR OVERLOADING")
print("=" * 60)

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        """Overload + operator"""
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        """Overload - operator"""
        return Vector(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar):
        """Overload * operator"""
        return Vector(self.x * scalar, self.y * scalar)
    
    def __str__(self):
        return f"({self.x}, {self.y})"
    
    def __eq__(self, other):
        """Overload == operator"""
        return self.x == other.x and self.y == other.y
    
    def __lt__(self, other):
        """Overload < operator"""
        return self.x ** 2 + self.y ** 2 < other.x ** 2 + other.y ** 2

v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1: {v1}")
print(f"v2: {v2}")
print(f"v1 + v2: {v1 + v2}")
print(f"v1 - v2: {v1 - v2}")
print(f"v1 * 2: {v1 * 2}")
print(f"v1 == v1: {v1 == v1}")
print(f"v2 < v1: {v2 < v1}")

# ========== ENUMERATE AND LOOPS ==========
print("\n" + "=" * 60)
print("ENUMERATE AND LOOPS")
print("=" * 60)

items = ['apple', 'banana', 'cherry']
print("Using enumerate:")
for index, item in enumerate(items):
    print(f"  {index}: {item}")

print("\nWith custom start:")
for index, item in enumerate(items, start=1):
    print(f"  {index}: {item}")

# ========== NESTED FUNCTIONS ==========
print("\n" + "=" * 60)
print("NESTED FUNCTIONS AND CLOSURES")
print("=" * 60)

def outer(x):
    def inner(y):
        return x + y
    return inner

add_5 = outer(5)
print(f"add_5(3) = {add_5(3)}")
print(f"add_5(10) = {add_5(10)}")

# Closure with mutable state
def counter_maker():
    count = 0
    
    def increment():
        nonlocal count
        count += 1
        return count
    
    def decrement():
        nonlocal count
        count -= 1
        return count
    
    return increment, decrement

increment, decrement = counter_maker()
print(f"\nCounter: {increment()}")
print(f"Counter: {increment()}")
print(f"Counter: {decrement()}")

# ========== WITH STATEMENT (CONTEXT MANAGER) ==========
print("\n" + "=" * 60)
print("WITH STATEMENT (CONTEXT MANAGER)")
print("=" * 60)

class ManagedResource:
    def __init__(self, name):
        self.name = name
    
    def __enter__(self):
        print(f"  Acquiring {self.name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"  Releasing {self.name}")
        if exc_type:
            print(f"  Exception occurred: {exc_type.__name__}")
        return False

print("Using context manager:")
with ManagedResource("Database Connection") as resource:
    print(f"  Using {resource.name}")

# ========== VARIABLE SCOPE ==========
print("\n" + "=" * 60)
print("VARIABLE SCOPE")
print("=" * 60)

global_var = "global"

def scope_demo():
    local_var = "local"
    print(f"  global_var: {global_var}")
    print(f"  local_var: {local_var}")

scope_demo()

# ========== BUILT-IN FUNCTIONS EXTENDED ==========
print("\n" + "=" * 60)
print("MORE BUILT-IN FUNCTIONS")
print("=" * 60)

# all() and any()
numbers = [2, 4, 6, 8]
print(f"all([2, 4, 6, 8]) are even: {all(x % 2 == 0 for x in numbers)}")

mixed = [2, 3, 4]
print(f"any([2, 3, 4]) are odd: {any(x % 2 != 0 for x in mixed)}")

# sorted with key
words = ["apple", "pie", "zoo", "a"]
print(f"Sorted by length: {sorted(words, key=len)}")

# reversed
print(f"Reversed: {list(reversed([1, 2, 3, 4, 5]))}")

# ========== BREAK AND CONTINUE ==========
print("\n" + "=" * 60)
print("BREAK AND CONTINUE")
print("=" * 60)

print("Break example:")
for i in range(1, 6):
    if i == 3:
        break
    print(f"  {i}")

print("\nContinue example:")
for i in range(1, 6):
    if i == 3:
        continue
    print(f"  {i}")

# ========== VARIABLE SCOPE IN LOOPS ==========
print("\n" + "=" * 60)
print("VARIABLE SCOPE IN LOOPS")
print("=" * 60)

for i in range(3):
    x = i

print(f"After loop, x = {x}")  # x still exists

# ========== COMMAND LINE ARGUMENTS ==========
print("\n" + "=" * 60)
print("COMMAND LINE ARGUMENTS")
print("=" * 60)

import sys
print(f"Script name: {sys.argv[0]}")
print(f"Number of arguments: {len(sys.argv) - 1}")
# print(f"Arguments: {sys.argv[1:]}")

# ========== MODULES AND IMPORTS ==========
print("\n" + "=" * 60)
print("MODULES AND IMPORTS")
print("=" * 60)

import math
print(f"math.pi: {math.pi}")
print(f"math.sqrt(16): {math.sqrt(16)}")

from datetime import datetime, timedelta
print(f"Current time: {datetime.now()}")
tomorrow = datetime.now() + timedelta(days=1)
print(f"Tomorrow: {tomorrow.strftime('%Y-%m-%d')}")

# ========== PACKAGE MANAGEMENT (pip) ==========
print("\n" + "=" * 60)
print("PACKAGE MANAGEMENT (pip)")
print("=" * 60)

print("""
Common pip commands:
- pip install package_name          Install package
- pip install package_name==1.0.0   Install specific version
- pip list                           List installed packages
- pip uninstall package_name         Remove package
- pip freeze > requirements.txt      Save dependencies
- pip install -r requirements.txt    Install from requirements

Example requirements.txt:
requests==2.28.0
numpy==1.23.0
pandas==1.5.0
""")

# ========== SORTING ADVANCED ==========
print("\n" + "=" * 60)
print("ADVANCED SORTING")
print("=" * 60)

students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78},
    {"name": "David", "score": 92}
]

# Sort by score, then by name
sorted_students = sorted(students, key=lambda s: (-s["score"], s["name"]))
print("Sorted by score (desc) then name (asc):")
for student in sorted_students:
    print(f"  {student['name']}: {student['score']}")

# ========== SLICING ADVANCED ==========
print("\n" + "=" * 60)
print("ADVANCED SLICING")
print("=" * 60)

text = "Python"
print(f"text[::-1]: {text[::-1]}")  # Reverse
print(f"text[::2]: {text[::2]}")    # Every 2nd character
print(f"text[1::2]: {text[1::2]}")  # Every 2nd, starting from 1

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"numbers[-3:]: {numbers[-3:]}")  # Last 3
print(f"numbers[:-3]: {numbers[:-3]}")  # All except last 3

print("\n" + "=" * 60)
print("PYTHON CONCEPTS COMPLETED!")
print("=" * 60)
