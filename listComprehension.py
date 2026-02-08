# LIST COMPREHENSION

print("=" * 60)
print("PYTHON LIST COMPREHENSION")
print("=" * 60)

# Basic list comprehension
print("\n--- Basic List Comprehension ---")
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# Without list comprehension (traditional way)
print("\n--- Without List Comprehension ---")
squares_traditional = []
for x in range(1, 6):
    squares_traditional.append(x**2)
print(f"Squares: {squares_traditional}")

# List comprehension with condition
print("\n--- With Condition ---")
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"Even squares: {even_squares}")

odd_numbers = [x for x in range(1, 11) if x % 2 != 0]
print(f"Odd numbers: {odd_numbers}")

# Multiple conditions
print("\n--- Multiple Conditions ---")
result = [x for x in range(1, 21) if x % 2 == 0 if x % 3 == 0]
print(f"Divisible by 2 and 3: {result}")

# List comprehension with strings
print("\n--- With Strings ---")
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
print(f"Uppercase: {upper_words}")

word_lengths = [len(word) for word in words]
print(f"Lengths: {word_lengths}")

# Nested list comprehension
print("\n--- Nested List Comprehension ---")
matrix = [[i+j for j in range(3)] for i in range(3)]
print(f"Matrix:")
for row in matrix:
    print(f"  {row}")

# Nested list comprehension - flattening
print("\n--- Flattening ---")
nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in nested_list for num in row]
print(f"Nested: {nested_list}")
print(f"Flattened: {flattened}")

# List comprehension with if-else
print("\n--- With If-Else ---")
numbers = range(1, 6)
result = ["even" if x % 2 == 0 else "odd" for x in numbers]
print(f"Even/Odd: {result}")

# List comprehension with tuple
print("\n--- With Tuples ---")
pairs = [(x, x**2) for x in range(1, 4)]
print(f"Pairs: {pairs}")

# List comprehension with set
print("\n--- With Set Operations ---")
numbers = [1, 2, 2, 3, 3, 3]
unique_squared = [x**2 for x in set(numbers)]
print(f"Unique squared: {sorted(unique_squared)}")

# Dictionary comprehension
print("\n--- Dictionary Comprehension ---")
squares_dict = {x: x**2 for x in range(1, 6)}
print(f"Squares dict: {squares_dict}")

even_squared_dict = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Even squared dict: {even_squared_dict}")

# Dictionary comprehension from list
print("\n--- Dictionary from List ---")
words = ["apple", "banana", "cherry"]
word_dict = {word: len(word) for word in words}
print(f"Word lengths: {word_dict}")

# Set comprehension
print("\n--- Set Comprehension ---")
squares_set = {x**2 for x in range(1, 6)}
print(f"Squares set: {squares_set}")

unique_set = {x % 3 for x in range(10)}
print(f"Remainders when divided by 3: {sorted(unique_set)}")

# Generator expression
print("\n--- Generator Expression ---")
gen = (x**2 for x in range(1, 6))
print(f"Generator: {gen}")
print(f"As list: {list(gen)}")

# Comparison: comprehension vs loop
print("\n--- Performance Comparison ---")
import time

# Using list comprehension
start = time.time()
result1 = [x**2 for x in range(1000)]
comp_time = time.time() - start

# Using loop
start = time.time()
result2 = []
for x in range(1000):
    result2.append(x**2)
loop_time = time.time() - start

print(f"List comprehension: {comp_time:.6f} seconds")
print(f"Traditional loop: {loop_time:.6f} seconds")
print(f"Comprehension is faster: {loop_time > comp_time}")

# Complex list comprehension
print("\n--- Complex Example ---")
data = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
result = [x for row in data for x in row if x % 2 == 0]
print(f"Even numbers from nested list: {result}")

# List comprehension with function
print("\n--- With Function ---")
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

primes = [x for x in range(1, 20) if is_prime(x)]
print(f"Primes up to 20: {primes}")

# List comprehension with method
print("\n--- With String Methods ---")
words = ["Python", "JAVA", "JavaScript"]
lowercase = [word.lower() for word in words]
print(f"Lowercase: {lowercase}")

# Multiple list comprehension
print("\n--- Multiple Variables ---")
pairs = [(x, y) for x in range(1, 3) for y in range(1, 3)]
print(f"All pairs: {pairs}")

# Conditional nested comprehension
print("\n--- Conditional Nested ---")
result = [[y for y in range(1, 4) if (x + y) % 2 == 0] for x in range(1, 3)]
print(f"Nested with condition: {result}")

# List comprehension with enumerate
print("\n--- With Enumerate ---")
words = ["apple", "banana", "cherry"]
indexed = [(i, word) for i, word in enumerate(words)]
print(f"Indexed words: {indexed}")

# List comprehension with zip
print("\n--- With Zip ---")
x_list = [1, 2, 3]
y_list = [4, 5, 6]
combined = [x + y for x, y in zip(x_list, y_list)]
print(f"Combined: {combined}")

print("\n" + "=" * 60)
print("LIST COMPREHENSION SUMMARY")
print("=" * 60)
print("""
SYNTAX                              | DESCRIPTION
------------------------------------|----------------------------------
[expr for item in list]            | Basic comprehension
[expr for item in list if cond]    | With condition
[expr for row in list for item...] | Nested/flattened
{expr for item in list}            | Set comprehension
{key: val for item in list}        | Dictionary comprehension
(expr for item in list)            | Generator expression

BENEFITS:
1. More concise and readable
2. Usually faster than loops
3. Creates new list (doesn't modify original)
4. Can be nested
5. Supports conditions

WHEN TO USE:
✓ Simple transformations
✓ Filtering
✓ Creating derived lists
✗ Complex logic (use loops instead)
""")
