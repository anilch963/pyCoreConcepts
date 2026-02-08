# SETS

print("=" * 60)
print("PYTHON SETS")
print("=" * 60)

# Creating Sets
print("\n--- Creating Sets ---")
set1 = {1, 2, 3, 4, 5}
set2 = {'apple', 'banana', 'cherry'}
set3 = {1, 2, 2, 3, 3, 3}  # Duplicates removed
set4 = set()  # Empty set

print(f"Integer set: {set1}")
print(f"String set: {set2}")
print(f"With duplicates: {set3}")
print(f"Empty set: {set4}")

# Creating from other iterables
print("\n--- Creating from Iterables ---")
from_list = set([1, 2, 3, 3, 2])
from_string = set("HELLO")
from_range = set(range(1, 6))

print(f"From list: {from_list}")
print(f"From string: {from_string}")
print(f"From range: {from_range}")

# Set membership
print("\n--- Set Membership ---")
fruits = {'apple', 'banana', 'cherry'}
print(f"Set: {fruits}")
print(f"'apple' in fruits: {'apple' in fruits}")
print(f"'grape' in fruits: {'grape' in fruits}")
print(f"'banana' not in fruits: {'banana' not in fruits}")

# Adding elements
print("\n--- Adding Elements ---")
colors = {'red', 'green'}
print(f"Original: {colors}")

colors.add('blue')
print(f"After add('blue'): {colors}")

colors.update({'yellow', 'purple'})
print(f"After update: {colors}")

# Removing elements
print("\n--- Removing Elements ---")
numbers = {1, 2, 3, 4, 5}
print(f"Original: {numbers}")

numbers.remove(3)
print(f"After remove(3): {numbers}")

numbers.discard(10)  # No error if not present
print(f"After discard(10): {numbers}")

popped = numbers.pop()
print(f"After pop(): {numbers}, popped: {popped}")

numbers_clear = {1, 2, 3}
numbers_clear.clear()
print(f"After clear(): {numbers_clear}")

# Set operations - Union
print("\n--- Set Union ---")
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print(f"Set A: {set_a}")
print(f"Set B: {set_b}")
print(f"A | B (union): {set_a | set_b}")
print(f"A.union(B): {set_a.union(set_b)}")

# Set operations - Intersection
print("\n--- Set Intersection ---")
print(f"A & B (intersection): {set_a & set_b}")
print(f"A.intersection(B): {set_a.intersection(set_b)}")

# Set operations - Difference
print("\n--- Set Difference ---")
print(f"A - B (difference): {set_a - set_b}")
print(f"A.difference(B): {set_a.difference(set_b)}")

# Set operations - Symmetric Difference
print("\n--- Set Symmetric Difference ---")
print(f"A ^ B (symmetric difference): {set_a ^ set_b}")
print(f"A.symmetric_difference(B): {set_a.symmetric_difference(set_b)}")

# Set length
print("\n--- Set Length ---")
print(f"len({set_a}): {len(set_a)}")
print(f"len(set()): {len(set())}")

# Subset and Superset
print("\n--- Subset and Superset ---")
set_x = {1, 2, 3}
set_y = {1, 2, 3, 4, 5}
set_z = {1, 2, 3}

print(f"X: {set_x}")
print(f"Y: {set_y}")
print(f"Z: {set_z}")

print(f"X <= Y (X is subset of Y): {set_x <= set_y}")
print(f"X < Y (X is proper subset): {set_x < set_y}")
print(f"Y >= X (Y is superset of X): {set_y >= set_x}")
print(f"Y > X (Y is proper superset): {set_y > set_x}")
print(f"X == Z (X equals Z): {set_x == set_z}")

# Disjoint
print("\n--- Disjoint Sets ---")
set_p = {1, 2, 3}
set_q = {4, 5, 6}
set_r = {3, 4, 5}

print(f"P: {set_p}, Q: {set_q}, R: {set_r}")
print(f"P.isdisjoint(Q): {set_p.isdisjoint(set_q)}")
print(f"P.isdisjoint(R): {set_p.isdisjoint(set_r)}")

# Iterating through set
print("\n--- Iterating Through Set ---")
colors = {'red', 'green', 'blue'}
for color in colors:
    print(f"  {color}")

# Set comprehension
print("\n--- Set Comprehension ---")
squares = {x**2 for x in range(1, 6)}
print(f"Squares: {squares}")

even_squares = {x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Even squares: {even_squares}")

# Frozenset (immutable set)
print("\n--- Frozenset (Immutable) ---")
fs = frozenset([1, 2, 3, 4])
print(f"Frozenset: {fs}")
print(f"Type: {type(fs)}")

# Can use frozenset as dict key or in set
set_of_sets = {frozenset([1, 2]), frozenset([3, 4])}
print(f"Set of frozensets: {set_of_sets}")

# Can't modify frozenset
try:
    fs.add(5)
except AttributeError:
    print("Cannot modify frozenset")

# Duplicate removal
print("\n--- Duplicate Removal ---")
numbers_with_duplicates = [1, 2, 2, 3, 3, 3, 4, 4, 5]
unique_numbers = set(numbers_with_duplicates)
print(f"With duplicates: {numbers_with_duplicates}")
print(f"Without duplicates: {sorted(unique_numbers)}")

# Finding common elements
print("\n--- Finding Common Elements ---")
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common = set(list1) & set(list2)
print(f"List 1: {list1}")
print(f"List 2: {list2}")
print(f"Common: {sorted(common)}")

# Set in conditional
print("\n--- Set in Conditional ---")
required_skills = {'Python', 'Java', 'SQL'}
candidate_skills = {'Python', 'Java', 'JavaScript'}

if required_skills <= candidate_skills:
    print("Candidate has all required skills")
else:
    missing = required_skills - candidate_skills
    print(f"Missing skills: {missing}")

# Multiple set operations
print("\n--- Multiple Operations ---")
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
c = {4, 5, 6, 7}

print(f"A: {a}, B: {b}, C: {c}")
print(f"A & B & C: {a & b & c}")
print(f"A | B | C: {a | b | c}")
print(f"(A | B) - C: {(a | b) - c}")

# Update operations
print("\n--- Update Operations ---")
set_update = {1, 2, 3}
print(f"Original: {set_update}")

set_update |= {4, 5}
print(f"After |=: {set_update}")

set_update &= {2, 3, 4}
print(f"After &=: {set_update}")

set_update -= {2}
print(f"After -=: {set_update}")

print("\n" + "=" * 60)
print("SET SUMMARY")
print("=" * 60)
print("""
METHOD            | PURPOSE
------------------|--------------------------------------------
add(x)            | Add element
remove(x)         | Remove element (error if not found)
discard(x)        | Remove element (no error)
pop()             | Remove and return arbitrary element
clear()           | Remove all elements
union(set)        | Return union (|)
intersection(set) | Return intersection (&)
difference(set)   | Return difference (-)
symmetric_diff(s) | Return symmetric difference (^)
issubset(set)     | Check if subset (<=)
issuperset(set)   | Check if superset (>=)
isdisjoint(set)   | Check if no common elements
copy()            | Shallow copy

KEY CHARACTERISTICS:
Unordered         | No specific order
Unique elements   | No duplicates
Mutable           | Can be modified (set)
Immutable option  | frozenset
Hashable elements | Must be hashable
Fast membership   | O(1) average case
""")
