# BUILT-IN FUNCTIONS

print("=" * 60)
print("PYTHON BUILT-IN FUNCTIONS")
print("=" * 60)

# I/O Functions
print("\n--- I/O Functions ---")
print("Hello World")  # print()
value = input("Enter something: ")  # input() - commented to prevent hanging

# Type Functions
print("\n--- Type Functions ---")
print(f"type(42): {type(42)}")
print(f"type(3.14): {type(3.14)}")
print(f"type('hello'): {type('hello')}")
print(f"type([1,2,3]): {type([1, 2, 3])}")

# Conversion Functions
print("\n--- Conversion Functions ---")
print(f"int('42'): {int('42')}")
print(f"float('3.14'): {float('3.14')}")
print(f"str(42): {str(42)}")
print(f"bool(1): {bool(1)}")
print(f"list('abc'): {list('abc')}")
print(f"tuple([1,2,3]): {tuple([1, 2, 3])}")
print(f"set([1,2,2,3]): {set([1, 2, 2, 3])}")
print(f"dict([('a', 1), ('b', 2)]): {dict([('a', 1), ('b', 2)])}")

# Math Functions
print("\n--- Math Functions ---")
print(f"abs(-10): {abs(-10)}")
print(f"abs(3.14): {abs(3.14)}")
print(f"round(3.14159, 2): {round(3.14159, 2)}")
print(f"pow(2, 3): {pow(2, 3)}")
print(f"pow(2, 3, 5): {pow(2, 3, 5)}")  # (2^3) % 5
print(f"max(10, 5, 20): {max(10, 5, 20)}")
print(f"min(10, 5, 20): {min(10, 5, 20)}")
print(f"sum([1,2,3,4,5]): {sum([1, 2, 3, 4, 5])}")
print(f"sum([1,2,3], 10): {sum([1, 2, 3], 10)}")  # With initial value

# Sequence Functions
print("\n--- Sequence Functions ---")
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"len([3,1,4,1,5,9,2,6]): {len(numbers)}")
print(f"max(numbers): {max(numbers)}")
print(f"min(numbers): {min(numbers)}")
print(f"sum(numbers): {sum(numbers)}")

text = "Hello"
print(f"len('Hello'): {len(text)}")

# Sorting Functions
print("\n--- Sorting Functions ---")
numbers = [3, 1, 4, 1, 5, 9]
print(f"sorted(numbers): {sorted(numbers)}")
print(f"sorted(numbers, reverse=True): {sorted(numbers, reverse=True)}")

words = ["python", "java", "c"]
print(f"sorted(words): {sorted(words)}")

# Range
print("\n--- Range ---")
print(f"list(range(5)): {list(range(5))}")
print(f"list(range(2, 8)): {list(range(2, 8))}")
print(f"list(range(0, 10, 2)): {list(range(0, 10, 2))}")

# Enumerate
print("\n--- Enumerate ---")
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(f"  {index}: {color}")

# Zip
print("\n--- Zip ---")
names = ["Alice", "Bob", "Charlie"]
ages = [30, 25, 35]
for name, age in zip(names, ages):
    print(f"  {name}: {age}")

# Map
print("\n--- Map ---")
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"Squared: {squared}")

# Filter
print("\n--- Filter ---")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")

# All and Any
print("\n--- All and Any ---")
print(f"all([True, True, True]): {all([True, True, True])}")
print(f"all([True, False, True]): {all([True, False, True])}")
print(f"any([False, False, True]): {any([False, False, True])}")
print(f"any([False, False, False]): {any([False, False, False])}")

# Reversed
print("\n--- Reversed ---")
numbers = [1, 2, 3, 4, 5]
print(f"reversed([1,2,3,4,5]): {list(reversed(numbers))}")

# ord and chr
print("\n--- ord and chr ---")
print(f"ord('A'): {ord('A')}")
print(f"ord('a'): {ord('a')}")
print(f"chr(65): {chr(65)}")
print(f"chr(97): {chr(97)}")

# bin, oct, hex
print("\n--- Number Format Conversions ---")
num = 10
print(f"bin(10): {bin(num)}")
print(f"oct(10): {oct(num)}")
print(f"hex(10): {hex(num)}")

# Format and repr
print("\n--- Format and repr ---")
text = "Hello"
print(f"format(42, '05d'): {format(42, '05d')}")
print(f"repr('Hello'): {repr(text)}")
print(f"repr([1, 2, 3]): {repr([1, 2, 3])}")

# isinstance
print("\n--- isinstance ---")
print(f"isinstance(42, int): {isinstance(42, int)}")
print(f"isinstance(42, (int, float)): {isinstance(42, (int, float))}")
print(f"isinstance('hello', str): {isinstance('hello', str)}")

# hasattr and getattr
print("\n--- hasattr and getattr ---")
class Person:
    name = "Alice"
    age = 30

person = Person()
print(f"hasattr(person, 'name'): {hasattr(person, 'name')}")
print(f"hasattr(person, 'email'): {hasattr(person, 'email')}")
print(f"getattr(person, 'name'): {getattr(person, 'name')}")
print(f"getattr(person, 'email', 'N/A'): {getattr(person, 'email', 'N/A')}")

# dir
print("\n--- dir ---")
numbers = [1, 2, 3]
print(f"dir(numbers)[:5]: {dir(numbers)[:5]}")

# help
print("\n--- help (returns None but prints documentation) ---")
# help(print)  # Uncomment to see help

# id
print("\n--- id ---")
x = [1, 2, 3]
print(f"id(x): {id(x)}")

# len
print("\n--- len ---")
print(f"len('Python'): {len('Python')}")
print(f"len([1,2,3]): {len([1, 2, 3])}")
print(f"len({{'a': 1, 'b': 2}}): {len({'a': 1, 'b': 2})}")

# abs
print("\n--- abs ---")
print(f"abs(-42): {abs(-42)}")
print(f"abs(-3.14): {abs(-3.14)}")

# isinstance and type
print("\n--- isinstance vs type ---")
print(f"type(True) == bool: {type(True) == bool}")
print(f"isinstance(True, bool): {isinstance(True, bool)}")
print(f"isinstance(True, int): {isinstance(True, int)}")  # bool is subclass of int

# callable
print("\n--- callable ---")
def my_function():
    pass

print(f"callable(my_function): {callable(my_function)}")
print(f"callable(lambda x: x): {callable(lambda x: x)}")
print(f"callable(42): {callable(42)}")
print(f"callable(print): {callable(print)}")

# vars and locals
print("\n--- vars (returns local variables) ---")
print(f"len(vars()): {len(vars())}")

# open
print("\n--- open (for file handling) ---")
# File operations would go here

print("\n" + "=" * 60)
print("BUILT-IN FUNCTIONS SUMMARY")
print("=" * 60)
print("""
CATEGORY          | FUNCTIONS
------------------|----------------------------------------------
Type/Conversion   | int, float, str, bool, list, tuple, dict, set
I/O              | print, input
Math             | abs, round, pow, max, min, sum
Sequence         | len, sorted, reversed, enumerate, zip, range
Boolean          | all, any
Class/Object     | isinstance, hasattr, getattr, setattr, delattr
Functional       | map, filter, reduce, lambda
Object Info      | type, dir, id, callable, vars, help
Number Format    | bin, oct, hex, ord, chr, format, repr
Other            | open, eval, exec, compile, globals, locals
""")
