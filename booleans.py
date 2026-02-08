# BOOLEANS

print("=" * 60)
print("BOOLEANS")
print("=" * 60)

# Boolean values
print("\n--- Boolean Values ---")
is_true = True
is_false = False
print(f"True: {is_true}, type: {type(is_true)}")
print(f"False: {is_false}, type: {type(is_false)}")

# Boolean from expressions
print("\n--- Boolean from Expressions ---")
result1 = 10 > 5
print(f"10 > 5 = {result1}")

result2 = 5 == 5
print(f"5 == 5 = {result2}")

result3 = 3 != 3
print(f"3 != 3 = {result3}")

# Logical AND
print("\n--- Logical AND ---")
print(f"True and True: {True and True}")
print(f"True and False: {True and False}")
print(f"False and True: {False and True}")
print(f"False and False: {False and False}")

# Logical OR
print("\n--- Logical OR ---")
print(f"True or True: {True or True}")
print(f"True or False: {True or False}")
print(f"False or True: {False or True}")
print(f"False or False: {False or False}")

# Logical NOT
print("\n--- Logical NOT ---")
print(f"not True: {not True}")
print(f"not False: {not False}")

# Combining logical operators
print("\n--- Combining Logical Operators ---")
a = 10
b = 20
c = 30

print(f"a=10, b=20, c=30")
print(f"(a < b) and (b < c): {(a < b) and (b < c)}")
print(f"(a > b) or (b < c): {(a > b) or (b < c)}")
print(f"not (a == b): {not (a == b)}")

# Truthy and Falsy
print("\n--- Truthy Values ---")
print(f"bool(1): {bool(1)}")
print(f"bool(10): {bool(10)}")
print(f"bool(-5): {bool(-5)}")
print(f"bool(0.1): {bool(0.1)}")
print(f"bool('text'): {bool('text')}")
print(f"bool([1,2,3]): {bool([1, 2, 3])}")
print(f"bool((1,2)): {bool((1, 2))}")
print(f"bool({{'a': 1}}): {bool({'a': 1})}")

print("\n--- Falsy Values ---")
print(f"bool(0): {bool(0)}")
print(f"bool(0.0): {bool(0.0)}")
print(f"bool(''): {bool('')}")
print(f"bool([]): {bool([])}")
print(f"bool(()): {bool(())}")
print(f"bool({{}}): {bool({})}")
print(f"bool(None): {bool(None)}")

# Using booleans in conditionals
print("\n--- Using Booleans in Conditionals ---")
is_student = True
if is_student:
    print("You are a student")

is_employed = False
if not is_employed:
    print("You are not employed")

# Boolean with numbers
print("\n--- Boolean with Numbers ---")
value1 = 10
value2 = 0

if value1:
    print(f"{value1} is truthy")

if not value2:
    print(f"{value2} is falsy")

# Short-circuit evaluation
print("\n--- Short-circuit Evaluation ---")
print(f"True or print('Not printed'): ", end="")
result = True or print("Not printed")
print(f"Result: {result}")

print(f"False and print('Not printed'): ", end="")
result = False and print("Not printed")
print(f"Result: {result}")

# Boolean as integers
print("\n--- Boolean as Integers ---")
print(f"int(True): {int(True)}")
print(f"int(False): {int(False)}")
print(f"True + True: {True + True}")
print(f"True + False: {True + False}")
print(f"True * 5: {True * 5}")
print(f"False * 5: {False * 5}")

# Comparison chains with booleans
print("\n--- Comparison Chains ---")
x = 5
print(f"1 < x < 10: {1 < x < 10}")
print(f"1 < x and x < 10: {1 < x and x < 10}")
print(f"1 < x < 3: {1 < x < 3}")

# Converting to boolean
print("\n--- Converting to Boolean ---")
print(f"bool('True'): {bool('True')}")     # True (non-empty string)
print(f"bool('False'): {bool('False')}")   # True (non-empty string)
print(f"bool('0'): {bool('0')}")           # True (non-empty string)

# Boolean functions
print("\n--- Boolean Functions ---")
def is_even(n):
    return n % 2 == 0

def is_positive(n):
    return n > 0

def is_valid_age(age):
    return 0 < age < 150

print(f"is_even(4): {is_even(4)}")
print(f"is_even(7): {is_even(7)}")
print(f"is_positive(-5): {is_positive(-5)}")
print(f"is_valid_age(25): {is_valid_age(25)}")
print(f"is_valid_age(200): {is_valid_age(200)}")

# Boolean operations in lists
print("\n--- Boolean with Collections ---")
numbers = [1, 2, 3, 4, 5]
print(f"3 in numbers: {3 in numbers}")
print(f"10 in numbers: {10 in numbers}")
print(f"10 not in numbers: {10 not in numbers}")

# All and Any
print("\n--- all() and any() ---")
list1 = [True, True, True]
list2 = [True, False, True]
list3 = [False, False, False]

print(f"all([True, True, True]): {all(list1)}")
print(f"all([True, False, True]): {all(list2)}")
print(f"all([False, False, False]): {all(list3)}")

print(f"any([True, True, True]): {any(list1)}")
print(f"any([True, False, True]): {any(list2)}")
print(f"any([False, False, False]): {any(list3)}")

# Ternary operator with booleans
print("\n--- Ternary Operator ---")
age = 25
message = "Adult" if age >= 18 else "Minor"
print(f"Age {age}: {message}")

# Boolean in dictionary
print("\n--- Booleans in Dictionary ---")
settings = {
    "dark_mode": True,
    "notifications": False,
    "auto_save": True
}
print(f"Settings: {settings}")
for key, value in settings.items():
    print(f"  {key}: {value}")

print("\n" + "=" * 60)
print("BOOLEAN TRUTH TABLE")
print("=" * 60)
print("""
AND TRUTH TABLE
A     | B     | A and B
------|-------|----------
True  | True  | True
True  | False | False
False | True  | False
False | False | False

OR TRUTH TABLE
A     | B     | A or B
------|-------|----------
True  | True  | True
True  | False | True
False | True  | True
False | False | False

NOT TRUTH TABLE
A     | not A
------|--------
True  | False
False | True
""")
