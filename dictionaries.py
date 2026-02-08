# DICTIONARIES

print("=" * 60)
print("PYTHON DICTIONARIES")
print("=" * 60)

# Creating Dictionaries
print("\n--- Creating Dictionaries ---")
dict1 = {"name": "Alice", "age": 30, "city": "NYC"}
dict2 = {1: "one", 2: "two", 3: "three"}
dict3 = {}  # Empty dictionary
dict4 = dict()  # Empty dictionary (constructor)

print(f"String keys: {dict1}")
print(f"Integer keys: {dict2}")
print(f"Empty dict: {dict3}")
print(f"Empty dict (constructor): {dict4}")

# Accessing values
print("\n--- Accessing Values ---")
print(f"dict1['name']: {dict1['name']}")
print(f"dict1['age']: {dict1['age']}")
print(f"dict1.get('city'): {dict1.get('city')}")
print(f"dict1.get('country', 'Unknown'): {dict1.get('country', 'Unknown')}")

# Adding elements
print("\n--- Adding Elements ---")
person = {}
person['name'] = 'Bob'
person['age'] = 25
print(f"After adding: {person}")

person.update({'city': 'LA', 'job': 'Engineer'})
print(f"After update: {person}")

# Modifying elements
print("\n--- Modifying Elements ---")
person['age'] = 26
print(f"After age update: {person}")

person.update({'age': 27, 'city': 'SF'})
print(f"After multiple updates: {person}")

# Removing elements
print("\n--- Removing Elements ---")
person_delete = {"name": "Charlie", "age": 35, "city": "Boston"}
print(f"Original: {person_delete}")

del person_delete['city']
print(f"After del: {person_delete}")

popped = person_delete.pop('age')
print(f"After pop: {person_delete}, popped: {popped}")

person_delete.clear()
print(f"After clear: {person_delete}")

# Dictionary methods
print("\n--- Dictionary Methods ---")
student = {"name": "David", "age": 20, "grade": "A"}
print(f"Dictionary: {student}")
print(f"keys(): {student.keys()}")
print(f"values(): {student.values()}")
print(f"items(): {student.items()}")

# Iterating through dictionary
print("\n--- Iterating ---")
print("Keys:")
for key in student.keys():
    print(f"  {key}")

print("Values:")
for value in student.values():
    print(f"  {value}")

print("Items:")
for key, value in student.items():
    print(f"  {key}: {value}")

# Dictionary membership
print("\n--- Dictionary Membership ---")
print(f"'name' in student: {'name' in student}")
print(f"'Alice' in student: {'Alice' in student}")
print(f"'age' not in student: {'age' not in student}")

# Dictionary length
print("\n--- Dictionary Length ---")
print(f"len(student): {len(student)}")
print(f"len({{}}): {len({})}")

# Nested dictionaries
print("\n--- Nested Dictionaries ---")
company = {
    "name": "TechCorp",
    "employees": {
        "alice": {"age": 30, "department": "IT"},
        "bob": {"age": 25, "department": "HR"}
    }
}
print(f"Company: {company}")
print(f"Employee alice: {company['employees']['alice']}")
print(f"Alice's age: {company['employees']['alice']['age']}")

# Dictionary comprehension
print("\n--- Dictionary Comprehension ---")
squares_dict = {x: x**2 for x in range(1, 6)}
print(f"Squares: {squares_dict}")

even_squares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Even squares: {even_squares}")

# Combining dictionaries
print("\n--- Combining Dictionaries ---")
dict_a = {"a": 1, "b": 2}
dict_b = {"c": 3, "d": 4}

merged = {**dict_a, **dict_b}
print(f"Merged: {merged}")

# Python 3.9+
merged2 = dict_a | dict_b
print(f"Using |: {merged2}")

# Setdefault
print("\n--- setdefault ---")
settings = {"theme": "dark"}
print(f"Original: {settings}")

theme = settings.setdefault("theme", "light")
print(f"Existing key 'theme': {theme}")

language = settings.setdefault("language", "English")
print(f"New key 'language': {language}")
print(f"After setdefault: {settings}")

# Default dict behavior
print("\n--- Get with default ---")
user = {"username": "john"}
print(f"get('username'): {user.get('username')}")
print(f"get('email'): {user.get('email')}")
print(f"get('email', 'N/A'): {user.get('email', 'N/A')}")

# Fromkeys
print("\n--- fromkeys ---")
keys = ['a', 'b', 'c']
new_dict = dict.fromkeys(keys, 0)
print(f"fromkeys result: {new_dict}")

# Converting to dictionary
print("\n--- Converting to Dictionary ---")
pairs = [('a', 1), ('b', 2), ('c', 3)]
from_pairs = dict(pairs)
print(f"From pairs: {from_pairs}")

lists = ['name', 'age']
from_lists = dict.fromkeys(lists, "unknown")
print(f"From lists: {from_lists}")

# Copying dictionaries
print("\n--- Copying Dictionaries ---")
original = {"x": 1, "y": 2}
shallow = original.copy()
reference = original

print(f"Original: {original}")
print(f"Shallow copy: {shallow}")

original['x'] = 100
print(f"After modifying original:")
print(f"  Original: {original}")
print(f"  Shallow copy: {shallow}")
print(f"  Reference: {reference}")

# Dictionary with different types as keys
print("\n--- Different Key Types ---")
mixed_dict = {
    1: "integer",
    "key": "string",
    (1, 2): "tuple",
    3.14: "float"
}
print(f"Mixed keys dict: {mixed_dict}")

# Sorting dictionaries
print("\n--- Sorting Dictionaries ---")
scores = {"alice": 85, "bob": 92, "charlie": 78}
print(f"Original: {scores}")

by_key = dict(sorted(scores.items()))
print(f"Sorted by key: {by_key}")

by_value = dict(sorted(scores.items(), key=lambda x: x[1]))
print(f"Sorted by value: {by_value}")

by_value_desc = dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))
print(f"Sorted by value (desc): {by_value_desc}")

# Using Counter from collections
print("\n--- Counter ---")
from collections import Counter

words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
word_count = Counter(words)
print(f"Word count: {word_count}")
print(f"Most common 2: {word_count.most_common(2)}")

# defaultdict
print("\n--- defaultdict ---")
from collections import defaultdict

default_dict = defaultdict(list)
default_dict['group1'].append('item1')
default_dict['group1'].append('item2')
default_dict['group2'].append('item3')
print(f"defaultdict: {dict(default_dict)}")

print("\n" + "=" * 60)
print("DICTIONARY SUMMARY")
print("=" * 60)
print("""
METHOD            | PURPOSE
------------------|--------------------------------------------
keys()            | Return all keys
values()          | Return all values
items()           | Return key-value pairs
get(key, default) | Get value with default
pop(key, default) | Remove and return value
update(dict)      | Update with another dictionary
clear()           | Remove all items
copy()            | Shallow copy
setdefault(k, v)  | Get value or set default
fromkeys(keys, v) | Create dict from keys

OPERATIONS:
len(dict)         | Number of items
key in dict       | Check key membership
dict[key]         | Access value
dict[key] = value | Set value
del dict[key]     | Delete key
""")
