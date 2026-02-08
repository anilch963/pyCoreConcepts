# RECURSION

print("=" * 60)
print("PYTHON RECURSION")
print("=" * 60)

# Basic recursion
print("\n--- Basic Recursion: Countdown ---")
def countdown(n):
    if n == 0:
        print("Blastoff!")
        return
    print(n)
    countdown(n - 1)

countdown(3)

# Factorial
print("\n--- Factorial ---")
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"factorial(5) = {factorial(5)}")
print(f"factorial(0) = {factorial(0)}")
print(f"factorial(1) = {factorial(1)}")

# Fibonacci
print("\n--- Fibonacci ---")
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("First 10 Fibonacci numbers:")
for i in range(10):
    print(f"  fibonacci({i}) = {fibonacci(i)}")

# Sum of numbers
print("\n--- Sum of Numbers ---")
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)

print(f"Sum of 1 to 5 = {sum_numbers(5)}")
print(f"Sum of 1 to 10 = {sum_numbers(10)}")

# Power function
print("\n--- Power Function ---")
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)

print(f"power(2, 5) = {power(2, 5)}")
print(f"power(3, 4) = {power(3, 4)}")

# Sum of list
print("\n--- Sum of List Elements ---")
def sum_list(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + sum_list(lst[1:])

numbers = [1, 2, 3, 4, 5]
print(f"List: {numbers}")
print(f"Sum: {sum_list(numbers)}")

# Find maximum
print("\n--- Find Maximum ---")
def find_max(lst):
    if len(lst) == 1:
        return lst[0]
    return max(lst[0], find_max(lst[1:]))

numbers = [3, 7, 2, 9, 1]
print(f"List: {numbers}")
print(f"Maximum: {find_max(numbers)}")

# Linear search
print("\n--- Linear Search ---")
def linear_search(lst, target, index=0):
    if index >= len(lst):
        return -1
    if lst[index] == target:
        return index
    return linear_search(lst, target, index + 1)

numbers = [10, 20, 30, 40, 50]
print(f"List: {numbers}")
print(f"Index of 30: {linear_search(numbers, 30)}")
print(f"Index of 25: {linear_search(numbers, 25)}")

# Binary search
print("\n--- Binary Search ---")
def binary_search(lst, target, left=0, right=None):
    if right is None:
        right = len(lst) - 1
    
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if lst[mid] == target:
        return mid
    elif lst[mid] < target:
        return binary_search(lst, target, mid + 1, right)
    else:
        return binary_search(lst, target, left, mid - 1)

sorted_numbers = [10, 20, 30, 40, 50, 60, 70]
print(f"Sorted list: {sorted_numbers}")
print(f"Index of 30: {binary_search(sorted_numbers, 30)}")
print(f"Index of 25: {binary_search(sorted_numbers, 25)}")

# Tree traversal (nested structure)
print("\n--- Tree Traversal ---")
def traverse_tree(tree):
    if isinstance(tree, dict):
        for key, value in tree.items():
            print(f"  {key}")
            traverse_tree(value)
    elif isinstance(tree, list):
        for item in tree:
            traverse_tree(item)
    else:
        print(f"    {tree}")

tree = {
    "root": {
        "child1": "leaf1",
        "child2": ["leaf2", "leaf3"]
    }
}
print("Tree structure:")
traverse_tree(tree)

# String reversal
print("\n--- String Reversal ---")
def reverse_string(s):
    if len(s) == 0:
        return s
    return s[-1] + reverse_string(s[:-1])

text = "hello"
print(f"Original: {text}")
print(f"Reversed: {reverse_string(text)}")

# Palindrome check
print("\n--- Palindrome Check ---")
def is_palindrome(s, left=0, right=None):
    if right is None:
        right = len(s) - 1
    
    if left >= right:
        return True
    
    if s[left] != s[right]:
        return False
    
    return is_palindrome(s, left + 1, right - 1)

words = ["racecar", "hello", "noon", "python"]
for word in words:
    print(f"  '{word}' is palindrome: {is_palindrome(word)}")

# Recursive list flattening
print("\n--- Flatten Nested List ---")
def flatten(nested_list):
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

nested = [1, [2, 3, [4, 5]], 6, [7, [8, 9]]]
print(f"Nested: {nested}")
print(f"Flattened: {flatten(nested)}")

# Recursion with memoization
print("\n--- Memoization (Optimization) ---")
memo = {}

def fibonacci_memo(n):
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memo(n - 1) + fibonacci_memo(n - 2)
    return memo[n]

print(f"fibonacci_memo(30) = {fibonacci_memo(30)}")

# Tail recursion
print("\n--- Tail Recursion ---")
def factorial_tail(n, accumulator=1):
    if n <= 1:
        return accumulator
    return factorial_tail(n - 1, n * accumulator)

print(f"factorial_tail(5) = {factorial_tail(5)}")

# Directory tree (file system like)
print("\n--- Directory Tree ---")
def print_tree(data, prefix=""):
    for key, value in data.items():
        print(f"{prefix}{key}/")
        if isinstance(value, dict):
            print_tree(value, prefix + "  ")
        else:
            print(f"{prefix}  {value}")

directory = {
    "src": {
        "main.py": "file",
        "utils": {
            "helper.py": "file"
        }
    },
    "tests": {
        "test.py": "file"
    }
}
print("Directory structure:")
print_tree(directory)

# Recursion limits
print("\n--- Recursion Depth Limit ---")
import sys
print(f"Default recursion limit: {sys.getrecursionlimit()}")

# Setting higher limit (for testing)
# sys.setrecursionlimit(5000)

print("\n" + "=" * 60)
print("RECURSION SUMMARY")
print("=" * 60)
print("""
KEY COMPONENTS:
1. Base case: When to stop recursing
2. Recursive case: How to call recursively
3. Progress: Move toward base case

RECURSION TYPES:
Linear         | Single recursive call (factorial)
Binary         | Two recursive calls (fibonacci)
Tail           | Last operation is recursive call
Multiple       | Multiple recursive calls

ADVANTAGES:
✓ Elegant for tree/graph problems
✓ Natural for divide-and-conquer
✓ Cleaner code for certain problems

DISADVANTAGES:
✗ Stack overflow risk
✗ Slower than iteration
✗ Hard to debug
✗ Memory intensive

OPTIMIZATION:
- Memoization: Cache results
- Tail recursion: Optimize recursive calls
- Convert to iteration: Better performance
""")
