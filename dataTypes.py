# PYTHON DATA TYPES

print("=" * 60)
print("PYTHON DATA TYPES")
print("=" * 60)

# 1. NUMERIC TYPES

print("\n" + "=" * 60)
print("1. NUMERIC TYPES")
print("=" * 60)

# Integer (int)
print("\n--- Integer (int) ---")
x = 10
y = -5
z = 0
print(f"Positive: {x}, type: {type(x)}")
print(f"Negative: {y}, type: {type(y)}")
print(f"Zero: {z}, type: {type(z)}")

# Large integers
large_num = 12345678901234567890
print(f"Large integer: {large_num}")

# Binary, Octal, Hexadecimal
binary = 0b1010          # 10 in decimal
octal = 0o12             # 10 in decimal
hexadecimal = 0xA        # 10 in decimal
print(f"Binary 0b1010: {binary}")
print(f"Octal 0o12: {octal}")
print(f"Hexadecimal 0xA: {hexadecimal}")

# Float
print("\n--- Float (float) ---")
a = 3.14
b = -2.5
c = 0.0
print(f"Positive: {a}, type: {type(a)}")
print(f"Negative: {b}, type: {type(b)}")
print(f"Zero: {c}, type: {type(c)}")

# Scientific notation
sci_num = 1.5e3          # 1500.0
print(f"Scientific notation 1.5e3: {sci_num}")

# Infinity and NaN
infinity = float('inf')
neg_infinity = float('-inf')
nan = float('nan')
print(f"Infinity: {infinity}")
print(f"Negative Infinity: {neg_infinity}")
print(f"NaN (Not a Number): {nan}")

# Complex Numbers
print("\n--- Complex (complex) ---")
c1 = 3 + 4j
c2 = complex(2, 3)
print(f"Complex 3+4j: {c1}, type: {type(c1)}")
print(f"Complex (2, 3): {c2}")
print(f"Real part: {c1.real}, Imaginary part: {c1.imag}")
print(f"Conjugate: {c1.conjugate()}")

# Arithmetic operations
print("\n--- Numeric Operations ---")
print(f"10 + 3 = {10 + 3}")
print(f"10 - 3 = {10 - 3}")
print(f"10 * 3 = {10 * 3}")
print(f"10 / 3 = {10 / 3}")
print(f"10 // 3 = {10 // 3}")
print(f"10 % 3 = {10 % 3}")
print(f"10 ** 3 = {10 ** 3}")

# 2. BOOLEAN TYPE

print("\n" + "=" * 60)
print("2. BOOLEAN TYPE")
print("=" * 60)

print("\n--- Boolean (bool) ---")
t = True
f = False
print(f"True: {t}, type: {type(t)}")
print(f"False: {f}, type: {type(f)}")

# Boolean operations
print(f"True and False: {True and False}")
print(f"True or False: {True or False}")
print(f"not True: {not True}")

# Truthy and Falsy values
print("\n--- Truthy and Falsy Values ---")
print(f"bool(1): {bool(1)}")           # True
print(f"bool(0): {bool(0)}")           # False
print(f"bool('text'): {bool('text')}")   # True
print(f"bool(''): {bool('')}")         # False (empty string)
print(f"bool([1,2]): {bool([1, 2])}")    # True
print(f"bool([]): {bool([])}")         # False (empty list)
print(f"bool(None): {bool(None)}")     # False

# 3. STRING TYPE

print("\n" + "=" * 60)
print("3. STRING TYPE")
print("=" * 60)

print("\n--- String (str) ---")
s1 = "Hello World"
s2 = 'Single quotes'
s3 = """Multi-line
string"""
print(f"Double quotes: {s1}")
print(f"Single quotes: {s2}")
print(f"Multi-line: {s3}")

# String escape sequences
escape_str = "Line1\nLine2\tTabbed"
print(f"Escape sequences: {escape_str}")

# String concatenation and repetition
print(f"Concatenation: {'Hello' + ' ' + 'World'}")
print(f"Repetition: {'Ha' * 3}")

# String indexing
text = "Python"
print(f"Index 0: {text[0]}")
print(f"Index -1: {text[-1]}")

# String slicing
print(f"Slice [0:3]: {text[0:3]}")
print(f"Slice [::2]: {text[::2]}")

# String length
print(f"Length: {len(text)}")

# String formatting
print("\n--- String Formatting ---")
name = "Alice"
age = 30
print(f"f-string: {name} is {age} years old")
print("format(): {} is {} years old".format(name, age))
#print("% operator: %s is %d years old" % (name, age))

# 4. SEQUENCE TYPES

print("\n" + "=" * 60)
print("4. SEQUENCE TYPES")
print("=" * 60)

# List
print("\n--- List (list) ---")
list1 = [1, 2, 3, 4, 5]
list2 = ["a", "b", "c"]
list3 = [1, "mixed", 3.14, True]
print(f"Integer list: {list1}")
print(f"String list: {list2}")
print(f"Mixed list: {list3}")

# List indexing and slicing
print(f"First element: {list1[0]}")
print(f"Last element: {list1[-1]}")
print(f"Slice [1:4]: {list1[1:4]}")

# List operations
list1.append(6)
print(f"After append(6): {list1}")
list1.extend([7, 8])
print(f"After extend([7, 8]): {list1}")
list1.insert(0, 0)
print(f"After insert(0, 0): {list1}")

removed = list1.pop()
print(f"After pop(): {list1}, removed: {removed}")

list1.remove(2)
print(f"After remove(2): {list1}")

print(f"Count of 3: {list1.count(3)}")
print(f"Index of 4: {list1.index(4)}")

list_copy = list1.copy()
print(f"Copy: {list_copy}")

list1.sort()
print(f"After sort(): {list1}")

# Tuple
print("\n--- Tuple (tuple) ---")
tuple1 = (1, 2, 3, 4, 5)
tuple2 = ("a", "b", "c")
tuple3 = (1,)  # Single element tuple needs comma
print(f"Integer tuple: {tuple1}")
print(f"String tuple: {tuple2}")
print(f"Single element tuple: {tuple3}")

# Tuple is immutable
print(f"Index 0: {tuple1[0]}")
print(f"Slice [1:4]: {tuple1[1:4]}")
print(f"Length: {len(tuple1)}")
print(f"Count of 2: {tuple1.count(2)}")
print(f"Index of 3: {tuple1.index(3)}")

# Unpacking
a, b, c = tuple2
print(f"Unpacking: a={a}, b={b}, c={c}")

# Range
print("\n--- Range (range) ---")
r1 = range(5)
r2 = range(2, 8)
r3 = range(0, 10, 2)
print(f"range(5): {list(r1)}")
print(f"range(2, 8): {list(r2)}")
print(f"range(0, 10, 2): {list(r3)}")

# 5. MAPPING TYPE

print("\n" + "=" * 60)
print("5. MAPPING TYPE")
print("=" * 60)

# Dictionary
print("\n--- Dictionary (dict) ---")
dict1 = {"name": "Alice", "age": 30, "city": "NYC"}
dict2 = {1: "one", 2: "two", 3: "three"}
print(f"String keys: {dict1}")
print(f"Integer keys: {dict2}")

# Dictionary access
print(f"dict1['name']: {dict1['name']}")
print(f"dict1.get('age'): {dict1.get('age')}")
print(f"dict1.get('country', 'Unknown'): {dict1.get('country', 'Unknown')}")

# Dictionary modification
dict1['country'] = "USA"
print(f"After adding country: {dict1}")

dict1.update({"age": 31, "state": "NY"})
print(f"After update: {dict1}")

# Dictionary operations
print(f"Keys: {dict1.keys()}")
print(f"Values: {dict1.values()}")
print(f"Items: {dict1.items()}")

for key, value in dict1.items():
    print(f"  {key}: {value}")

# Dictionary deletion
del dict1["country"]
print(f"After delete 'country': {dict1}")

popped = dict1.pop("state", None)
print(f"After pop 'state': {dict1}, popped: {popped}")

# Dictionary comprehension
squared_dict = {x: x**2 for x in range(1, 4)}
print(f"Dictionary comprehension: {squared_dict}")

# 6. SET TYPE

print("\n" + "=" * 60)
print("6. SET TYPE")
print("=" * 60)

# Set
print("\n--- Set (set) ---")
set1 = {1, 2, 3, 4, 5}
set2 = {"a", "b", "c"}
set3 = set()  # Empty set
print(f"Integer set: {set1}")
print(f"String set: {set2}")
print(f"Empty set: {set3}")

# Set operations
set1.add(6)
print(f"After add(6): {set1}")

set1.update([7, 8])
print(f"After update([7, 8]): {set1}")

set1.discard(2)
print(f"After discard(2): {set1}")

# Set mathematical operations
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}

print(f"\ns1: {s1}")
print(f"s2: {s2}")
print(f"Union (s1 | s2): {s1 | s2}")
print(f"Intersection (s1 & s2): {s1 & s2}")
print(f"Difference (s1 - s2): {s1 - s2}")
print(f"Symmetric Difference (s1 ^ s2): {s1 ^ s2}")

# Set membership
print(f"3 in s1: {3 in s1}")
print(f"10 in s1: {10 in s1}")

# Frozen Set (immutable set)
print("\n--- Frozen Set (frozenset) ---")
fs = frozenset([1, 2, 3, 4])
print(f"Frozen set: {fs}")
print(f"Type: {type(fs)}")

# 7. SPECIAL TYPE

print("\n" + "=" * 60)
print("7. SPECIAL TYPE")
print("=" * 60)

# None
print("\n--- None (NoneType) ---")
x = None
print(f"None: {x}, type: {type(x)}")
print(f"None == None: {None == None}")
print(f"None is None: {None is None}")

# 8. TYPE CONVERSION

print("\n" + "=" * 60)
print("8. TYPE CONVERSION")
print("=" * 60)

# Convert to int
print(f"int('10'): {int('10')}")
print(f"int(3.14): {int(3.14)}")
print(f"int('1010', 2): {int('1010', 2)}")

# Convert to float
print(f"float('3.14'): {float('3.14')}")
print(f"float(10): {float(10)}")

# Convert to string
print(f"str(42): {str(42)}")
print(f"str(3.14): {str(3.14)}")

# Convert to boolean
print(f"bool(1): {bool(1)}")
print(f"bool(0): {bool(0)}")
print(f"bool('text'): {bool('text')}")
print(f"bool(''): {bool('')}")

# Convert to list
print(f"list('abc'): {list('abc')}")
print(f"list((1,2,3)): {list((1, 2, 3))}")
print(f"list({{1,2,3}}): {list({1, 2, 3})}")

# Convert to tuple
print(f"tuple([1,2,3]): {tuple([1, 2, 3])}")
print(f"tuple('abc'): {tuple('abc')}")

# Convert to set
print(f"set([1,2,2,3]): {set([1, 2, 2, 3])}")
print(f"set('aaa'): {set('aaa')}")

# Convert to dict
print(f"dict([('a', 1), ('b', 2)]): {dict([('a', 1), ('b', 2)])}")

# 9. CHECKING DATA TYPES

print("\n" + "=" * 60)
print("9. CHECKING DATA TYPES")
print("=" * 60)

print(f"type(10): {type(10)}")
print(f"type(3.14): {type(3.14)}")
print(f"type('hello'): {type('hello')}")
print(f"type([1,2,3]): {type([1, 2, 3])}")
print(f"type((1,2,3)): {type((1, 2, 3))}")
print(f"type({{1,2,3}}): {type({1, 2, 3})}")
print(f"type({{'a':1}}): {type({'a': 1})}")

print(f"\nisinstance(10, int): {isinstance(10, int)}")
print(f"isinstance(10, (int, float)): {isinstance(10, (int, float))}")
print(f"isinstance('hello', str): {isinstance('hello', str)}")

# 10. SUMMARY TABLE

print("\n" + "=" * 60)
print("DATA TYPES SUMMARY")
print("=" * 60)
print("""
TYPE          | MUTABLE | EXAMPLE           | DESCRIPTION
--------------|---------|-------------------|------------------------
int           | No      | 42                | Whole numbers
float         | No      | 3.14              | Decimal numbers
complex       | No      | 3+4j              | Complex numbers
bool          | No      | True              | Boolean values
str           | No      | "Hello"           | Text strings
list          | Yes     | [1, 2, 3]         | Ordered, indexed collection
tuple         | No      | (1, 2, 3)         | Immutable ordered collection
range         | No      | range(5)          | Sequence of numbers
dict          | Yes     | {'a': 1}          | Key-value pairs
set           | Yes     | {1, 2, 3}         | Unique unordered values
frozenset     | No      | frozenset([1,2])  | Immutable set
None          | No      | None              | Null/empty value
""")
