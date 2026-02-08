# SORTING LISTS

print("=" * 60)
print("SORTING LISTS")
print("=" * 60)

# Basic sort
print("\n--- Basic sort() ---")
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Original: {numbers}")

numbers_sorted = sorted(numbers)
print(f"sorted(): {numbers_sorted}")

numbers.sort()
print(f"After .sort(): {numbers}")

# Reverse sort
print("\n--- Reverse Sort ---")
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Original: {numbers}")

reverse_sorted = sorted(numbers, reverse=True)
print(f"sorted(reverse=True): {reverse_sorted}")

# Sort strings
print("\n--- Sorting Strings ---")
words = ["python", "java", "cpp", "javascript"]
print(f"Original: {words}")
print(f"Sorted: {sorted(words)}")
print(f"Reverse: {sorted(words, reverse=True)}")

# Case-insensitive sort
print("\n--- Case-Insensitive Sort ---")
words_mixed = ["Python", "java", "C++", "JavaScript"]
print(f"Original: {words_mixed}")
print(f"Default sort: {sorted(words_mixed)}")
print(f"Case-insensitive: {sorted(words_mixed, key=str.lower)}")

# Sort with key parameter
print("\n--- Sort with key Parameter ---")
words = ["apple", "pie", "zoo", "a"]
print(f"Original: {words}")
print(f"By length: {sorted(words, key=len)}")
print(f"By length (reverse): {sorted(words, key=len, reverse=True)}")

# Sorting numbers with absolute value
print("\n--- Sorting by Absolute Value ---")
numbers = [3, -1, -2, 5, -4]
print(f"Original: {numbers}")
print(f"By value: {sorted(numbers)}")
print(f"By absolute value: {sorted(numbers, key=abs)}")

# Sorting tuples
print("\n--- Sorting Tuples ---")
pairs = [(2, 'b'), (1, 'c'), (1, 'a')]
print(f"Original: {pairs}")
print(f"Default sort: {sorted(pairs)}")
print(f"By second element: {sorted(pairs, key=lambda x: x[1])}")
print(f"By sum: {sorted(pairs, key=lambda x: x[0] + ord(x[1]))}")

# Sorting dictionaries
print("\n--- Sorting Dictionaries ---")
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78}
]
print(f"Original: {students}")

by_name = sorted(students, key=lambda x: x['name'])
print(f"By name: {by_name}")

by_score = sorted(students, key=lambda x: x['score'])
print(f"By score: {by_score}")

by_score_desc = sorted(students, key=lambda x: x['score'], reverse=True)
print(f"By score (desc): {by_score_desc}")

# Multiple sort keys
print("\n--- Multiple Sort Keys ---")
data = [
    ("Alice", 85),
    ("Bob", 78),
    ("Charlie", 85),
    ("David", 92)
]
print(f"Original: {data}")

# Sort by score, then by name
by_score_name = sorted(data, key=lambda x: (x[1], x[0]))
print(f"By score then name: {by_score_name}")

# Sort by score descending, then by name ascending
by_score_name_mixed = sorted(data, key=lambda x: (-x[1], x[0]))
print(f"By score desc then name asc: {by_score_name_mixed}")

# Using sort() vs sorted()
print("\n--- sort() vs sorted() ---")
list1 = [3, 1, 4, 1, 5]
list2 = [3, 1, 4, 1, 5]

result1 = sorted(list1)
print(f"sorted() returns: {result1}")
print(f"Original list1: {list1}")

list2.sort()
print(f"sort() returns: None")
print(f"Modified list2: {list2}")

# Stability of sort
print("\n--- Stability of Sort ---")
data_stable = [
    (1, 'a'),
    (2, 'b'),
    (1, 'c'),
    (2, 'd'),
    (1, 'e')
]
print(f"Original: {data_stable}")
sorted_stable = sorted(data_stable, key=lambda x: x[0])
print(f"Sorted by first element: {sorted_stable}")
print("Note: Items with same key maintain relative order")

# Custom comparison function using key
print("\n--- Custom Key Function ---")
def custom_sort_key(item):
    if isinstance(item, str):
        return (0, item)  # Strings first
    else:
        return (1, item)  # Numbers second

mixed = [3, 'apple', 1, 'zebra', 2]
print(f"Original: {mixed}")
# print(f"Custom sort: {sorted(mixed, key=custom_sort_key)}")

# Sorting objects
print("\n--- Sorting Custom Objects ---")
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score
    
    def __repr__(self):
        return f"Student({self.name}, {self.score})"

students_obj = [
    Student("Alice", 85),
    Student("Bob", 92),
    Student("Charlie", 78)
]
print(f"Original: {students_obj}")

by_score_obj = sorted(students_obj, key=lambda x: x.score)
print(f"By score: {by_score_obj}")

by_name_obj = sorted(students_obj, key=lambda x: x.name)
print(f"By name: {by_name_obj}")

# Sorting with custom objects using __lt__
print("\n--- Using __lt__ for Sorting ---")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __lt__(self, other):
        return self.age < other.age
    
    def __repr__(self):
        return f"Person({self.name}, {self.age})"

people = [Person("Alice", 30), Person("Bob", 25), Person("Charlie", 35)]
print(f"Original: {people}")
sorted_people = sorted(people)
print(f"Sorted by age: {sorted_people}")

# Performance considerations
print("\n--- Performance ---")
print("sorted() creates new list - O(n log n)")
print("list.sort() sorts in place - O(n log n)")
print("Both use Timsort algorithm")

# Sorting with None values
print("\n--- Handling None Values ---")
data_with_none = [3, None, 1, None, 2]
print(f"Original: {data_with_none}")

# Method 1: Filter out None
without_none = sorted([x for x in data_with_none if x is not None])
print(f"Without None: {without_none}")

# Method 2: Put None at end
with_none_end = sorted(data_with_none, key=lambda x: (x is None, x))
print(f"With None at end: {with_none_end}")

print("\n" + "=" * 60)
print("SORTING SUMMARY")
print("=" * 60)
print("""
FUNCTION          | DESCRIPTION
------------------|--------------------------------------------
sorted(iterable)  | Returns new sorted list
list.sort()       | Sorts list in place
key=function      | Custom sort function
reverse=True      | Descending order
reverse=False     | Ascending order (default)

COMPLEXITY:
Time:             | O(n log n)
Space:            | O(n) for sorted(), O(1) for sort()

USE:
sorted()          | Need original list unchanged
list.sort()       | Want to modify list in place
key=lambda        | Custom sort criteria
""")
