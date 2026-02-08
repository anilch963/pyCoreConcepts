# MAP, FILTER, AND REDUCE

print("=" * 60)
print("MAP, FILTER, AND REDUCE")
print("=" * 60)

# MAP
print("\n" + "=" * 60)
print("MAP")
print("=" * 60)

# Basic map
print("\n--- Basic map() ---")
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(f"Original: {numbers}")
print(f"Doubled: {doubled}")

# Map with function
print("\n--- map() with Function ---")
def square(x):
    return x ** 2

squared = list(map(square, [1, 2, 3, 4, 5]))
print(f"Squared: {squared}")

# Map with multiple iterables
print("\n--- map() with Multiple Iterables ---")
a = [1, 2, 3, 4]
b = [10, 20, 30, 40]
sums = list(map(lambda x, y: x + y, a, b))
print(f"a: {a}")
print(f"b: {b}")
print(f"Sums: {sums}")

# Map with strings
print("\n--- map() with Strings ---")
words = ["hello", "world", "python"]
uppercase = list(map(str.upper, words))
print(f"Original: {words}")
print(f"Uppercase: {uppercase}")

# Map with int conversion
print("\n--- map() for Type Conversion ---")
string_numbers = ["1", "2", "3", "4", "5"]
integers = list(map(int, string_numbers))
print(f"Strings: {string_numbers}")
print(f"Integers: {integers}")

# FILTER
print("\n" + "=" * 60)
print("FILTER")
print("=" * 60)

# Basic filter
print("\n--- Basic filter() ---")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Original: {numbers}")
print(f"Even numbers: {evens}")

# Filter with function
print("\n--- filter() with Function ---")
def is_positive(x):
    return x > 0

numbers = [-5, -2, 0, 3, 8, -1, 10]
positive = list(filter(is_positive, numbers))
print(f"Original: {numbers}")
print(f"Positive numbers: {positive}")

# Filter with None
print("\n--- filter() with None ---")
mixed = [0, 1, False, 2, "", "hello", None, 3]
truthy = list(filter(None, mixed))
print(f"Original: {mixed}")
print(f"Truthy values: {truthy}")

# Filter strings
print("\n--- filter() with Strings ---")
words = ["python", "a", "java", "c", "javascript"]
long_words = list(filter(lambda w: len(w) > 3, words))
print(f"Original: {words}")
print(f"Words with length > 3: {long_words}")

# REDUCE
print("\n" + "=" * 60)
print("REDUCE")
print("=" * 60)

from functools import reduce

# Basic reduce
print("\n--- Basic reduce() ---")
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(f"Numbers: {numbers}")
print(f"Product: {product}")

# Reduce with sum
print("\n--- reduce() for Sum ---")
numbers = [10, 20, 30, 40]
total = reduce(lambda x, y: x + y, numbers)
print(f"Numbers: {numbers}")
print(f"Total: {total}")

# Reduce with initial value
print("\n--- reduce() with Initial Value ---")
numbers = [1, 2, 3, 4]
product = reduce(lambda x, y: x * y, numbers, 10)
print(f"Numbers: {numbers}")
print(f"Product (starting from 10): {product}")

# Reduce with strings
print("\n--- reduce() with Strings ---")
words = ["hello", "world", "python"]
concatenated = reduce(lambda x, y: x + " " + y, words)
print(f"Words: {words}")
print(f"Concatenated: {concatenated}")

# COMBINATIONS
print("\n" + "=" * 60)
print("COMBINING MAP, FILTER, REDUCE")
print("=" * 60)

# Filter then map
print("\n--- Filter then Map ---")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers)))
print(f"Numbers: {numbers}")
print(f"Even numbers squared: {result}")

# Map then reduce
print("\n--- Map then Reduce ---")
numbers = [1, 2, 3, 4, 5]
doubled_sum = reduce(lambda x, y: x + y, map(lambda x: x * 2, numbers))
print(f"Numbers: {numbers}")
print(f"Doubled then summed: {doubled_sum}")

# Filter, map, reduce
print("\n--- Filter, Map, Reduce ---")
numbers = range(1, 11)
result = reduce(
    lambda x, y: x + y,
    map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers))
)
print(f"Numbers: {list(numbers)}")
print(f"Even numbers squared then summed: {result}")

# Real-world example
print("\n" + "=" * 60)
print("REAL-WORLD EXAMPLES")
print("=" * 60)

# Process student data
print("\n--- Process Student Data ---")
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78},
    {"name": "David", "score": 88}
]

# Get only passing students
passing = list(filter(lambda s: s["score"] >= 80, students))
print(f"Passing students (score >= 80):")
for student in passing:
    print(f"  {student['name']}: {student['score']}")

# Get names of high scorers
high_scorers = list(map(lambda s: s["name"], filter(lambda s: s["score"] >= 85, students)))
print(f"High scorers (>= 85): {high_scorers}")

# Calculate average of passing students
avg_score = reduce(
    lambda x, y: x + y,
    map(lambda s: s["score"], filter(lambda s: s["score"] >= 80, students))
) / len(list(filter(lambda s: s["score"] >= 80, students)))
print(f"Average score of passing students: {avg_score:.1f}")

# Data transformation
print("\n--- Data Transformation ---")
data = [
    {"name": "Apple", "price": 1.20},
    {"name": "Banana", "price": 0.50},
    {"name": "Orange", "price": 0.80},
    {"name": "Grape", "price": 2.00}
]

# Get prices of items > $1
expensive = list(map(lambda x: x["price"], filter(lambda x: x["price"] > 1, data)))
print(f"Items > $1: {expensive}")

# Calculate total for expensive items
total = reduce(lambda x, y: x + y, expensive, 0)
print(f"Total for expensive items: ${total:.2f}")

print("\n" + "=" * 60)
print("COMPARISON WITH LIST COMPREHENSION")
print("=" * 60)

print("\n--- Map vs List Comprehension ---")
numbers = [1, 2, 3, 4, 5]

# Using map
mapped = list(map(lambda x: x ** 2, numbers))
print(f"Using map: {mapped}")

# Using list comprehension
comprehension = [x ** 2 for x in numbers]
print(f"Using comprehension: {comprehension}")

print("\n--- Filter vs List Comprehension ---")
numbers = range(1, 11)

# Using filter
filtered = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Using filter: {filtered}")

# Using list comprehension
comprehension = [x for x in numbers if x % 2 == 0]
print(f"Using comprehension: {comprehension}")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print("""
FUNCTION  | PURPOSE                        | RETURNS
----------|--------------------------------|------------------
map()     | Transform each element         | Map object
filter()  | Keep elements matching condition | Filter object
reduce()  | Aggregate to single value      | Single value

SYNTAX:
map(function, iterable, ...)
filter(function, iterable)
reduce(function, iterable, [initializer])

WHEN TO USE:
✓ Functional programming style
✓ One-liners with simple operations
✓ Chaining operations
✓ Works well with lambda

WHEN TO AVOID:
✓ Use list comprehension instead (more Pythonic)
✓ Better readability in most cases
✓ Easier to debug
""")
