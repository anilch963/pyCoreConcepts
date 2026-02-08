# LOOPS

print("=" * 60)
print("PYTHON LOOPS")
print("=" * 60)

# For loop with range
print("\n--- For Loop with range() ---")
print("range(5):")
for i in range(5):
    print(f"  {i}")

print("\nrange(2, 8):")
for i in range(2, 8):
    print(f"  {i}")

print("\nrange(0, 10, 2):")
for i in range(0, 10, 2):
    print(f"  {i}")

# For loop with list
print("\n--- For Loop with List ---")
colors = ['red', 'green', 'blue']
for color in colors:
    print(f"  {color}")

# For loop with string
print("\n--- For Loop with String ---")
for char in "Hello":
    print(f"  {char}")

# For loop with tuple
print("\n--- For Loop with Tuple ---")
person = ("Alice", 30, "Engineer")
for item in person:
    print(f"  {item}")

# For loop with dictionary
print("\n--- For Loop with Dictionary ---")
person = {"name": "Bob", "age": 25, "city": "NYC"}

print("Looping through keys:")
for key in person:
    print(f"  {key}")

print("Looping through values:")
for value in person.values():
    print(f"  {value}")

print("Looping through key-value pairs:")
for key, value in person.items():
    print(f"  {key}: {value}")

# For loop with set
print("\n--- For Loop with Set ---")
numbers = {3, 1, 4, 1, 5}
for num in sorted(numbers):
    print(f"  {num}")

# Enumerate
print("\n--- Enumerate ---")
fruits = ['apple', 'banana', 'cherry']
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

print("\nWith start parameter:")
for index, fruit in enumerate(fruits, start=1):
    print(f"  {index}: {fruit}")

# Zip
print("\n--- Zip ---")
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
cities = ['NYC', 'LA', 'Chicago']

for name, age, city in zip(names, ages, cities):
    print(f"  {name}: {age}, {city}")

# While loop
print("\n--- While Loop ---")
count = 1
while count <= 3:
    print(f"  Count: {count}")
    count += 1

# While with condition
print("\n--- While with Condition ---")
num = 10
while num > 0:
    if num % 2 == 0:
        print(f"  {num} is even")
    num -= 2

# Break statement
print("\n--- Break Statement ---")
for i in range(1, 6):
    if i == 3:
        print(f"  Breaking at {i}")
        break
    print(f"  {i}")

# Continue statement
print("\n--- Continue Statement ---")
for i in range(1, 6):
    if i == 3:
        print(f"  Skipping {i}")
        continue
    print(f"  {i}")

# For-else
print("\n--- For-Else (No Break) ---")
for i in range(1, 4):
    print(f"  {i}")
else:
    print("  Loop completed successfully")

print("\n--- For-Else (With Break) ---")
for i in range(1, 6):
    if i == 3:
        print(f"  Breaking at {i}")
        break
    print(f"  {i}")
else:
    print("  This won't print")

# While-else
print("\n--- While-Else (No Break) ---")
count = 1
while count <= 3:
    print(f"  Count: {count}")
    count += 1
else:
    print("  While completed successfully")

# Nested loops
print("\n--- Nested Loops ---")
print("Multiplication table:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"    {i} x {j} = {i * j}")

# Nested loops with lists
print("\n--- Nested Lists with Loops ---")
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    for item in row:
        print(f"  {item}", end=" ")
    print()

# Pass statement
print("\n--- Pass Statement ---")
for i in range(3):
    if i == 1:
        pass  # Placeholder
    else:
        print(f"  {i}")

# Loop with else and break
print("\n--- Searching with Break-Else ---")
search_value = 5
numbers = [1, 2, 3, 4, 5, 6, 7]

for num in numbers:
    if num == search_value:
        print(f"  Found {search_value}")
        break
else:
    print(f"  {search_value} not found")

# Loop with complex condition
print("\n--- Complex Conditions in Loop ---")
print("Numbers divisible by 2 or 3:")
for i in range(1, 11):
    if i % 2 == 0 or i % 3 == 0:
        print(f"  {i}")

# Range with step
print("\n--- Range with Step ---")
print("Every 2nd number from 0 to 10:")
for i in range(0, 11, 2):
    print(f"  {i}")

print("\nBackward from 10 to 1:")
for i in range(10, 0, -1):
    print(f"  {i}")

# Loop with multiple variables
print("\n--- Multiple Variables in Loop ---")
coordinates = [(1, 2), (3, 4), (5, 6)]
for x, y in coordinates:
    print(f"  Point: ({x}, {y})")

# Infinite loop (controlled with break)
print("\n--- Controlled Infinite Loop ---")
count = 0
while True:
    print(f"  Count: {count}")
    count += 1
    if count >= 3:
        break

# Loop with assignment
print("\n--- Loop with Assignment ---")
data = [2, 4, 6, 8]
doubled = []
for num in data:
    doubled.append(num * 2)
print(f"  Doubled: {doubled}")

# List comprehension (more elegant looping)
print("\n--- List Comprehension ---")
squared = [x**2 for x in range(1, 6)]
print(f"  Squared: {squared}")

evens = [x for x in range(1, 11) if x % 2 == 0]
print(f"  Evens: {evens}")

print("\n" + "=" * 60)
print("LOOP SUMMARY")
print("=" * 60)
print("""
CONCEPT           | DESCRIPTION
------------------|--------------------------------------------
for               | Loop through sequence
while             | Loop while condition true
range()           | Generate sequence of numbers
break             | Exit loop immediately
continue          | Skip to next iteration
else              | Execute after loop if no break
enumerate()       | Get index and value
zip()             | Loop through multiple iterables
nested loops      | Loop within loop
infinite loop     | while True (with break to exit)
pass              | Placeholder in loop
""")
