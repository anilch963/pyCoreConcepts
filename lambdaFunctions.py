# LAMBDA FUNCTIONS

print("=" * 60)
print("PYTHON LAMBDA FUNCTIONS")
print("=" * 60)

# Basic lambda
print("\n--- Basic Lambda ---")
square = lambda x: x ** 2
print(f"square(5) = {square(5)}")

add = lambda x, y: x + y
print(f"add(3, 4) = {add(3, 4)}")

# Lambda without assignment
print("\n--- Lambda without Assignment ---")
result = (lambda x: x + 10)(5)
print(f"(lambda x: x + 10)(5) = {result}")

# Lambda with multiple parameters
print("\n--- Multiple Parameters ---")
multiply = lambda x, y, z: x * y * z
print(f"multiply(2, 3, 4) = {multiply(2, 3, 4)}")

# Lambda with default arguments
print("\n--- Default Arguments ---")
greet = lambda name, greeting="Hello": f"{greeting}, {name}!"
print(f"greet('Alice') = {greet('Alice')}")
print(f"greet('Bob', 'Hi') = {greet('Bob', 'Hi')}")

# Lambda with map
print("\n--- Lambda with map() ---")
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"Original: {numbers}")
print(f"Squared: {squared}")

# Lambda with filter
print("\n--- Lambda with filter() ---")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Original: {numbers}")
print(f"Even numbers: {evens}")

# Lambda with sorted
print("\n--- Lambda with sorted() ---")
words = ["python", "java", "cpp", "javascript"]
by_length = sorted(words, key=lambda word: len(word))
print(f"Original: {words}")
print(f"By length: {by_length}")

# Lambda with sorted - reverse
print("\n--- Lambda with sorted() - Reverse ---")
people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]
by_age = sorted(people, key=lambda p: p["age"])
print(f"By age (ascending):")
for person in by_age:
    print(f"  {person}")

by_age_desc = sorted(people, key=lambda p: p["age"], reverse=True)
print(f"By age (descending):")
for person in by_age_desc:
    print(f"  {person}")

# Lambda with reduce
print("\n--- Lambda with reduce() ---")
from functools import reduce

numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(f"Product of {numbers} = {product}")

total = reduce(lambda x, y: x + y, numbers)
print(f"Sum of {numbers} = {total}")

# Lambda vs regular function
print("\n--- Lambda vs Regular Function ---")

# Lambda version
factorial_lambda = lambda n: 1 if n <= 1 else n * factorial_lambda(n - 1)
print(f"Lambda factorial(5) = {factorial_lambda(5)}")

# Regular function for comparison
def factorial_func(n):
    if n <= 1:
        return 1
    return n * factorial_func(n - 1)

print(f"Function factorial(5) = {factorial_func(5)}")

# Lambda in list
print("\n--- Lambda in List ---")
operations = [
    lambda x: x + 1,
    lambda x: x * 2,
    lambda x: x ** 2
]

value = 5
print(f"Starting value: {value}")
for i, op in enumerate(operations):
    value = op(value)
    print(f"After operation {i + 1}: {value}")

# Lambda with conditional
print("\n--- Lambda with Conditional ---")
absolute = lambda x: x if x >= 0 else -x
print(f"absolute(-5) = {absolute(-5)}")
print(f"absolute(5) = {absolute(5)}")

# Lambda in dictionary
print("\n--- Lambda in Dictionary ---")
operations_dict = {
    "add": lambda x, y: x + y,
    "subtract": lambda x, y: x - y,
    "multiply": lambda x, y: x * y,
    "divide": lambda x, y: x / y
}

x, y = 10, 3
print(f"Operations on {x} and {y}:")
for op, func in operations_dict.items():
    print(f"  {op}: {func(x, y)}")

# Lambda with string operations
print("\n--- Lambda with Strings ---")
to_upper = lambda s: s.upper()
reverse = lambda s: s[::-1]
length = lambda s: len(s)

text = "python"
print(f"Original: {text}")
print(f"Upper: {to_upper(text)}")
print(f"Reversed: {reverse(text)}")
print(f"Length: {length(text)}")

# Lambda for type conversion
print("\n--- Type Conversion with Lambda ---")
string_numbers = ["1", "2", "3", "4", "5"]
integers = list(map(lambda x: int(x), string_numbers))
print(f"String numbers: {string_numbers}")
print(f"Converted to int: {integers}")

# Lambda with complex logic
print("\n--- Complex Logic ---")
classify = lambda x: "even" if x % 2 == 0 else "odd"
print(f"5 is {classify(5)}")
print(f"10 is {classify(10)}")

# Lambda with any/all
print("\n--- Lambda with any/all ---")
numbers = [2, 4, 6, 8, 9]
all_even = all(map(lambda x: x % 2 == 0, numbers))
any_even = any(map(lambda x: x % 2 == 0, numbers))

print(f"Numbers: {numbers}")
print(f"All even: {all_even}")
print(f"Any even: {any_even}")

# Nested lambda
print("\n--- Nested Lambda ---")
nested = lambda x: (lambda y: x + y)
add_5 = nested(5)
print(f"add_5(10) = {add_5(10)}")

# Lambda with *args
print("\n--- Lambda with *args ---")
sum_all = lambda *args: sum(args)
print(f"sum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
print(f"sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")

# Practical example: Sorting custom objects
print("\n--- Practical: Sorting Objects ---")
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78}
]

sorted_by_score = sorted(students, key=lambda s: s["score"], reverse=True)
print("Students sorted by score (descending):")
for student in sorted_by_score:
    print(f"  {student['name']}: {student['score']}")

print("\n" + "=" * 60)
print("LAMBDA SUMMARY")
print("=" * 60)
print("""
SYNTAX                          | DESCRIPTION
--------------------------------|----------------------------------
lambda x: expression            | Basic lambda
lambda x, y: expression         | Multiple parameters
lambda x: x if cond else y      | Conditional
map(lambda, iterable)           | Transform each element
filter(lambda, iterable)        | Filter elements
sorted(list, key=lambda)        | Sort with custom key
reduce(lambda, iterable)        | Aggregate elements

WHEN TO USE:
✓ Simple one-liner functions
✓ Use with map, filter, sorted, reduce
✓ Callback functions
✗ Complex logic (use regular functions)
✗ Multiple statements needed
✗ When readability suffers

WHEN TO USE REGULAR FUNCTION:
✓ Complex logic
✓ Multiple statements
✓ Need docstrings
✓ Reusable across project
✓ Better readability
""")
