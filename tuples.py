# TUPLES

print("=" * 60)
print("PYTHON TUPLES")
print("=" * 60)

# Creating Tuples
print("\n--- Creating Tuples ---")
tuple1 = (1, 2, 3, 4, 5)
tuple2 = ("apple", "banana", "cherry")
tuple3 = (1, "hello", 3.14, True)
tuple4 = ()  # Empty tuple
single = (1,)  # Single element tuple
tuple_unpack = 1, 2, 3  # Parentheses optional

print(f"Integer tuple: {tuple1}")
print(f"String tuple: {tuple2}")
print(f"Mixed tuple: {tuple3}")
print(f"Empty tuple: {tuple4}")
print(f"Single element: {single}")
print(f"Without parentheses: {tuple_unpack}")

# Creating from other iterables
print("\n--- Creating from Iterables ---")
from_list = tuple([1, 2, 3])
from_string = tuple("ABC")
from_range = tuple(range(5))

print(f"From list: {from_list}")
print(f"From string: {from_string}")
print(f"From range: {from_range}")

# Tuple indexing
print("\n--- Tuple Indexing ---")
print(f"tuple1[0]: {tuple1[0]}")
print(f"tuple1[2]: {tuple1[2]}")
print(f"tuple1[-1]: {tuple1[-1]}")
print(f"tuple1[-2]: {tuple1[-2]}")

# Tuple slicing
print("\n--- Tuple Slicing ---")
print(f"tuple1[1:4]: {tuple1[1:4]}")
print(f"tuple1[:3]: {tuple1[:3]}")
print(f"tuple1[2:]: {tuple1[2:]}")
print(f"tuple1[::2]: {tuple1[::2]}")
print(f"tuple1[::-1]: {tuple1[::-1]}")

# Tuple length
print("\n--- Tuple Length ---")
print(f"len(tuple1): {len(tuple1)}")
print(f"len(()): {len(())}")

# Tuple membership
print("\n--- Tuple Membership ---")
print(f"2 in tuple1: {2 in tuple1}")
print(f"10 in tuple1: {10 in tuple1}")
print(f"'apple' in tuple2: {'apple' in tuple2}")
print(f"'grape' not in tuple2: {'grape' not in tuple2}")

# Tuple concatenation
print("\n--- Tuple Concatenation ---")
t1 = (1, 2, 3)
t2 = (4, 5, 6)
print(f"(1,2,3) + (4,5,6): {t1 + t2}")

# Tuple repetition
print("\n--- Tuple Repetition ---")
print(f"(1, 2) * 3: {(1, 2) * 3}")
print(f"('a',) * 4: {('a',) * 4}")

# Tuple unpacking
print("\n--- Tuple Unpacking ---")
a, b, c = (1, 2, 3)
print(f"a={a}, b={b}, c={c}")

x, *middle, y = (1, 2, 3, 4, 5)
print(f"x={x}, middle={middle}, y={y}")

# Swapping values using tuples
print("\n--- Swapping with Tuples ---")
x, y = 5, 10
print(f"Before: x={x}, y={y}")
x, y = y, x
print(f"After: x={x}, y={y}")

# Tuple methods
print("\n--- Tuple Methods ---")
numbers = (1, 2, 3, 2, 4, 2, 5)
print(f"Tuple: {numbers}")
print(f"count(2): {numbers.count(2)}")
print(f"index(3): {numbers.index(3)}")

try:
    print(f"index(10): {numbers.index(10)}")
except ValueError:
    print("index(10): ValueError - 10 not in tuple")

# Nested tuples
print("\n--- Nested Tuples ---")
nested = ((1, 2), (3, 4), (5, 6))
print(f"Nested tuple: {nested}")
print(f"nested[0]: {nested[0]}")
print(f"nested[0][1]: {nested[0][1]}")
print(f"nested[2][0]: {nested[2][0]}")

# Iterating through tuples
print("\n--- Iterating Through Tuples ---")
for item in (1, 2, 3):
    print(f"  {item}")

# Tuple with enumerate
print("\n--- Enumerate ---")
colors = ("red", "green", "blue")
for index, color in enumerate(colors):
    print(f"  {index}: {color}")

# Tuple with zip
print("\n--- Zip ---")
names = ("Alice", "Bob", "Charlie")
ages = (25, 30, 35)
for name, age in zip(names, ages):
    print(f"  {name}: {age}")

# Tuple comprehension (generates generator)
print("\n--- Tuple Comprehension ---")
squares_gen = (x ** 2 for x in range(1, 6))
print(f"Generator: {squares_gen}")
print(f"As tuple: {tuple(x ** 2 for x in range(1, 6))}")

# Immutability
print("\n--- Immutability ---")
t = (1, 2, 3)
print(f"Original tuple: {t}")
try:
    t[0] = 10
except TypeError as e:
    print(f"Cannot modify: {e}")

try:
    t.append(4)
except AttributeError:
    print("Tuples have no append method")

# Immutable but mutable elements
print("\n--- Mutable Elements in Tuple ---")
mixed = (1, [2, 3], 4)
print(f"Original: {mixed}")
mixed[1].append(5)
print(f"After modifying list: {mixed}")

# Tuple as dictionary key
print("\n--- Tuple as Dictionary Key ---")
locations = {
    (0, 0): "origin",
    (1, 1): "diagonal",
    (1, 0): "x-axis"
}
print(f"Locations: {locations}")
print(f"locations[(0,0)]: {locations[(0, 0)]}")
print(f"locations[(1,1)]: {locations[(1, 1)]}")

# Multiple return values
print("\n--- Multiple Return Values ---")
def get_coordinates():
    return (10, 20)

x, y = get_coordinates()
print(f"Coordinates: x={x}, y={y}")

# Tuple unpacking in function arguments
print("\n--- Tuple Unpacking in Arguments ---")
def add(a, b):
    return a + b

numbers_tuple = (5, 3)
print(f"add(5, 3): {add(*numbers_tuple)}")

# Named tuples
print("\n--- Named Tuples ---")
from collections import namedtuple

Point = namedtuple('Point', ['x', 'y'])
p1 = Point(10, 20)
print(f"Point: {p1}")
print(f"p1.x: {p1.x}")
print(f"p1.y: {p1.y}")

Person = namedtuple('Person', ['name', 'age', 'city'])
person = Person('Alice', 30, 'NYC')
print(f"Person: {person}")
print(f"Name: {person.name}, Age: {person.age}, City: {person.city}")

# Performance
print("\n--- Performance ---")
print("Tuples are faster and use less memory than lists")
print("Tuples are immutable - cannot be modified")
print("Tuples can be used as dictionary keys")
print("Tuples can be used in sets")

# Unpacking with defaults (requires list)
print("\n--- Practical Examples ---")

# Coordinate unpacking
coords = (10, 20, 30)
x, y, z = coords
print(f"3D Coordinates: x={x}, y={y}, z={z}")

# Return multiple values
def analyze_scores(scores):
    return (min(scores), max(scores), sum(scores) / len(scores))

stats = analyze_scores([85, 90, 78, 92])
min_score, max_score, avg_score = stats
print(f"Stats - Min: {min_score}, Max: {max_score}, Avg: {avg_score:.2f}")

print("\n" + "=" * 60)
print("TUPLE SUMMARY")
print("=" * 60)
print("""
CHARACTERISTIC    | DESCRIPTION
------------------|--------------------------------------------
Immutable         | Cannot be modified after creation
Ordered           | Elements have specific position
Indexable         | Can access by index
Iterable          | Can loop through elements
Hashable          | Can be used as dict key or set element
Methods           | count(), index()
Operations        | +, *, in, len(), slicing
Common Use        | Multiple return values, dict keys, sets
""")
