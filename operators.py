# PYTHON OPERATORS

print("=" * 60)
print("PYTHON OPERATORS")
print("=" * 60)

# 1. ARITHMETIC OPERATORS

print("\n" + "=" * 60)
print("1. ARITHMETIC OPERATORS")
print("=" * 60)

a = 10
b = 3

print(f"\nAddition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus (Remainder): {a} % {b} = {a % b}")
print(f"Exponentiation: {a} ** {b} = {a ** b}")

# Negative numbers
print(f"\nUnary Plus: +{a} = {+a}")
print(f"Unary Minus: -{a} = {-a}")

# 2. COMPARISON OPERATORS

print("\n" + "=" * 60)
print("2. COMPARISON OPERATORS")
print("=" * 60)

x = 10
y = 5

print(f"\nEqual to: {x} == {y} = {x == y}")
print(f"Not equal to: {x} != {y} = {x != y}")
print(f"Greater than: {x} > {y} = {x > y}")
print(f"Less than: {x} < {y} = {x < y}")
print(f"Greater than or equal: {x} >= {y} = {x >= y}")
print(f"Less than or equal: {x} <= {y} = {x <= y}")

# Comparison with strings
s1 = "apple"
s2 = "banana"
print(f"\n'{s1}' == '{s2}': {s1 == s2}")
print(f"'{s1}' < '{s2}': {s1 < s2}")

# Comparison chaining
print(f"\n5 < 10 < 15: {5 < 10 < 15}")
print(f"5 < 10 < 8: {5 < 10 < 8}")

# 3. LOGICAL OPERATORS

print("\n" + "=" * 60)
print("3. LOGICAL OPERATORS")
print("=" * 60)

a = True
b = False

print(f"\nTrue and False: {a and b}")
print(f"True or False: {a or b}")
print(f"not True: {not a}")
print(f"not False: {not b}")

# Logical operators with numbers (truthy/falsy)
print(f"\n10 and 20: {10 and 20}")      # Returns 20
print(f"0 and 20: {0 and 20}")         # Returns 0
print(f"10 or 20: {10 or 20}")         # Returns 10
print(f"0 or 20: {0 or 20}")           # Returns 20
print(f"not 10: {not 10}")             # False
print(f"not 0: {not 0}")               # True

# Short-circuit evaluation
print(f"\nFalse and print('Not printed'): ", end="")
result = False and print("Not printed")
print(f"{result}")

# 4. ASSIGNMENT OPERATORS

print("\n" + "=" * 60)
print("4. ASSIGNMENT OPERATORS")
print("=" * 60)

# Simple assignment
x = 10
print(f"\nx = 10: {x}")

# Addition assignment
x += 5
print(f"x += 5: {x}")

# Subtraction assignment
x -= 3
print(f"x -= 3: {x}")

# Multiplication assignment
x *= 2
print(f"x *= 2: {x}")

# Division assignment
x /= 4
print(f"x /= 4: {x}")

# Floor division assignment
x = 20
x //= 3
print(f"x //= 3: {x}")

# Modulus assignment
x = 20
x %= 3
print(f"x %= 3: {x}")

# Exponentiation assignment
x = 2
x **= 3
print(f"x **= 3: {x}")

# Bitwise assignment operators
x = 5
x &= 3
print(f"x &= 3: {x}")

x = 5
x |= 3
print(f"x |= 3: {x}")

x = 5
x ^= 3
print(f"x ^= 3: {x}")

x = 5
x >>= 1
print(f"x >>= 1: {x}")

x = 5
x <<= 1
print(f"x <<= 1: {x}")

# 5. BITWISE OPERATORS

print("\n" + "=" * 60)
print("5. BITWISE OPERATORS")
print("=" * 60)

a = 5      # Binary: 0101
b = 3      # Binary: 0011

print(f"\na = {a} (Binary: {bin(a)})")
print(f"b = {b} (Binary: {bin(b)})")

# AND
print(f"\nBitwise AND: {a} & {b} = {a & b} (Binary: {bin(a & b)})")

# OR
print(f"Bitwise OR: {a} | {b} = {a | b} (Binary: {bin(a | b)})")

# XOR
print(f"Bitwise XOR: {a} ^ {b} = {a ^ b} (Binary: {bin(a ^ b)})")

# NOT
print(f"Bitwise NOT: ~{a} = {~a}")

# Left shift
print(f"Left shift: {a} << 1 = {a << 1} (Binary: {bin(a << 1)})")

# Right shift
print(f"Right shift: {a} >> 1 = {a >> 1} (Binary: {bin(a >> 1)})")

# 6. MEMBERSHIP OPERATORS

print("\n" + "=" * 60)
print("6. MEMBERSHIP OPERATORS")
print("=" * 60)

list1 = [1, 2, 3, 4, 5]
print(f"\nList: {list1}")

print(f"3 in list1: {3 in list1}")
print(f"10 in list1: {10 in list1}")
print(f"3 not in list1: {3 not in list1}")
print(f"10 not in list1: {10 not in list1}")

# String membership
text = "Hello World"
print(f"\nText: '{text}'")
print(f"'Hello' in text: {'Hello' in text}")
print(f"'xyz' in text: {'xyz' in text}")
print(f"'x' not in text: {'x' not in text}")

# Dictionary membership
dict1 = {"name": "Alice", "age": 30}
print(f"\nDictionary: {dict1}")
print(f"'name' in dict1: {'name' in dict1}")
print(f"'Alice' in dict1: {'Alice' in dict1}")
print(f"'city' in dict1: {'city' in dict1}")

# 7. IDENTITY OPERATORS

print("\n" + "=" * 60)
print("7. IDENTITY OPERATORS")
print("=" * 60)

x = [1, 2, 3]
y = [1, 2, 3]
z = x

print(f"\nx = {x}")
print(f"y = {y}")
print(f"z = x")

print(f"\nx == y (same value): {x == y}")
print(f"x is y (same object): {x is y}")
print(f"x is z (same object): {x is z}")
print(f"x is not y: {x is not y}")

# ID comparison
print(f"\nid(x): {id(x)}")
print(f"id(y): {id(y)}")
print(f"id(z): {id(z)}")

# None comparison
a = None
b = None
print(f"\na = None")
print(f"b = None")
print(f"a is None: {a is None}")
print(f"a is b: {a is b}")

# 8. OPERATOR PRECEDENCE

print("\n" + "=" * 60)
print("8. OPERATOR PRECEDENCE (Highest to Lowest)")
print("=" * 60)

print("""
1. ()              - Parentheses
2. **             - Exponentiation
3. +x, -x, ~x     - Unary plus, minus, bitwise NOT
4. *, /, //, %    - Multiplication, division, floor division, modulus
5. +, -           - Addition, subtraction
6. <<, >>         - Bitwise shifts
7. &              - Bitwise AND
8. ^              - Bitwise XOR
9. |              - Bitwise OR
10. <, <=, >, >=, !=, == - Comparisons, identity, membership
11. not           - Logical NOT
12. and           - Logical AND
13. or            - Logical OR
14. :             - Conditional expression (ternary)
""")

# Examples
print(f"\n2 + 3 * 4 = {2 + 3 * 4}")           # 14 (multiplication first)
print(f"(2 + 3) * 4 = {(2 + 3) * 4}")       # 20 (parentheses first)
print(f"10 - 5 - 2 = {10 - 5 - 2}")         # 3 (left to right)
print(f"2 ** 3 ** 2 = {2 ** 3 ** 2}")       # 512 (right to left)
print(f"True or False and False = {True or False and False}")  # True

# 9. CONDITIONAL (TERNARY) OPERATOR

print("\n" + "=" * 60)
print("9. CONDITIONAL (TERNARY) OPERATOR")
print("=" * 60)

age = 20
status = "Adult" if age >= 18 else "Minor"
print(f"\nAge: {age}")
print(f"Status: {status}")

score = 75
grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "F"
print(f"\nScore: {score}")
print(f"Grade: {grade}")

# 10. STRING OPERATORS

print("\n" + "=" * 60)
print("10. STRING OPERATORS")
print("=" * 60)

str1 = "Hello"
str2 = "World"

# Concatenation
print(f"\n'{str1}' + '{str2}' = '{str1 + str2}'")

# Repetition
print(f"'{str1}' * 3 = '{str1 * 3}'")

# Membership
print(f"'ell' in '{str1}': {'ell' in str1}")
print(f"'xyz' not in '{str1}': {'xyz' not in str1}")

# 11. LIST/SET OPERATORS

print("\n" + "=" * 60)
print("11. COLLECTION OPERATORS")
print("=" * 60)

# List concatenation
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print(f"\n{list1} + {list2} = {list1 + list2}")

# List repetition
print(f"{list1} * 2 = {list1 * 2}")

# Set operations
s1 = {1, 2, 3}
s2 = {3, 4, 5}
print(f"\nSet 1: {s1}")
print(f"Set 2: {s2}")
print(f"Union (|): {s1 | s2}")
print(f"Intersection (&): {s1 & s2}")
print(f"Difference (-): {s1 - s2}")
print(f"Symmetric Difference (^): {s1 ^ s2}")

# 12. OPERATOR SUMMARY TABLE

print("\n" + "=" * 60)
print("OPERATOR SUMMARY")
print("=" * 60)
print("""
CATEGORY          | OPERATORS                  | EXAMPLE
------------------|---------------------------|------------------
Arithmetic        | + - * / // % **            | 10 + 5
Comparison        | == != > < >= <=            | x > y
Logical           | and or not                 | x and y
Assignment        | = += -= *= /= //= %= **=  | x += 5
Bitwise           | & | ^ ~ << >>              | x & y
Membership        | in not in                  | x in list
Identity          | is is not                  | x is y
Conditional       | if else (ternary)          | x if cond else y
String            | + *                        | "a" + "b"
""")
