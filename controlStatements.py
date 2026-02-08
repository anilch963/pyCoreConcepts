# CONTROL STATEMENTS

print("=" * 60)
print("PYTHON CONTROL STATEMENTS")
print("=" * 60)

# 1. IF STATEMENT

print("\n" + "=" * 60)
print("1. IF STATEMENT")
print("=" * 60)

age = 18
if age >= 18:
    print(f"Age {age}: You are an adult")

# 2. IF-ELSE STATEMENT

print("\n" + "=" * 60)
print("2. IF-ELSE STATEMENT")
print("=" * 60)

score = 75
if score >= 80:
    print("Grade: A")
else:
    print("Grade: Not A")

# 3. IF-ELIF-ELSE STATEMENT

print("\n" + "=" * 60)
print("3. IF-ELIF-ELSE STATEMENT")
print("=" * 60)

temperature = 15
if temperature > 30:
    print("It's hot")
elif temperature > 20:
    print("It's warm")
elif temperature > 10:
    print("It's cool")
else:
    print("It's cold")

# 4. NESTED IF

print("\n" + "=" * 60)
print("4. NESTED IF")
print("=" * 60)

username = "admin"
password = "12345"

if username == "admin":
    if password == "12345":
        print("Login successful")
    else:
        print("Wrong password")
else:
    print("Username not found")

# 5. FOR LOOP

print("\n" + "=" * 60)
print("5. FOR LOOP")
print("=" * 60)

print("\nLooping through range:")
for i in range(1, 4):
    print(f"  i = {i}")

print("\nLooping through list:")
colors = ["red", "green", "blue"]
for color in colors:
    print(f"  Color: {color}")

print("\nLooping through string:")
for char in "Hello":
    print(f"  {char}")

# 6. FOR LOOP WITH ENUMERATE

print("\n" + "=" * 60)
print("6. FOR LOOP WITH ENUMERATE")
print("=" * 60)

fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# 7. FOR LOOP WITH ZIP

print("\n" + "=" * 60)
print("7. FOR LOOP WITH ZIP")
print("=" * 60)

names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"  {name}: {age}")

# 8. WHILE LOOP

print("\n" + "=" * 60)
print("8. WHILE LOOP")
print("=" * 60)

count = 1
while count <= 3:
    print(f"  Count: {count}")
    count += 1

# 9. BREAK STATEMENT

print("\n" + "=" * 60)
print("9. BREAK STATEMENT")
print("=" * 60)

print("\nBreaking out of loop:")
for i in range(1, 6):
    if i == 3:
        print(f"  Breaking at {i}")
        break
    print(f"  i = {i}")

# 10. CONTINUE STATEMENT

print("\n" + "=" * 60)
print("10. CONTINUE STATEMENT")
print("=" * 60)

print("\nSkipping iteration:")
for i in range(1, 6):
    if i == 3:
        print(f"  Skipping {i}")
        continue
    print(f"  i = {i}")

# 11. FOR-ELSE

print("\n" + "=" * 60)
print("11. FOR-ELSE")
print("=" * 60)

print("\nFor-else (no break):")
for i in range(1, 4):
    print(f"  i = {i}")
else:
    print("  Loop completed without break")

print("\nFor-else (with break):")
for i in range(1, 6):
    if i == 3:
        print(f"  Breaking at {i}")
        break
    print(f"  i = {i}")
else:
    print("  This won't print (break was used)")

# 12. WHILE-ELSE

print("\n" + "=" * 60)
print("12. WHILE-ELSE")
print("=" * 60)

print("\nWhile-else (no break):")
count = 1
while count <= 3:
    print(f"  Count: {count}")
    count += 1
else:
    print("  While completed without break")

# 13. PASS STATEMENT

print("\n" + "=" * 60)
print("13. PASS STATEMENT")
print("=" * 60)

for i in range(1, 4):
    if i == 2:
        pass  # Do nothing
    else:
        print(f"  i = {i}")

# 14. CONDITIONAL EXPRESSION (TERNARY)

print("\n" + "=" * 60)
print("14. CONDITIONAL EXPRESSION (TERNARY)")
print("=" * 60)

age = 20
status = "Adult" if age >= 18 else "Minor"
print(f"Age {age}: {status}")

# Nested ternary
score = 85
grade = "A" if score >= 90 else "B" if score >= 80 else "C"
print(f"Score {score}: {grade}")

# 15. MULTIPLE CONDITIONS

print("\n" + "=" * 60)
print("15. MULTIPLE CONDITIONS")
print("=" * 60)

x = 10
y = 5
z = 15

if x > 0 and y > 0 and z > 0:
    print("All positive")

if x == 10 or y == 10 or z == 10:
    print("At least one is 10")

if not (x < 0):
    print("x is not negative")

# 16. IN OPERATOR

print("\n" + "=" * 60)
print("16. IN OPERATOR")
print("=" * 60)

fruits = ["apple", "banana", "cherry"]
if "apple" in fruits:
    print("Apple is in the list")

if "grape" not in fruits:
    print("Grape is not in the list")

# 17. SWITCH-LIKE BEHAVIOR (Dictionary)

print("\n" + "=" * 60)
print("17. SWITCH-LIKE BEHAVIOR")
print("=" * 60)

def get_day_name(day):
    days = {
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }
    return days.get(day, "Invalid day")

print(f"Day 1: {get_day_name(1)}")
print(f"Day 5: {get_day_name(5)}")
print(f"Day 8: {get_day_name(8)}")

# 18. CONTROL FLOW IN FUNCTIONS

print("\n" + "=" * 60)
print("18. CONTROL FLOW IN FUNCTIONS")
print("=" * 60)

def check_number(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "Zero"

print(f"check_number(10): {check_number(10)}")
print(f"check_number(-5): {check_number(-5)}")
print(f"check_number(0): {check_number(0)}")

# 19. LOOP CONTROL EXAMPLES

print("\n" + "=" * 60)
print("19. LOOP CONTROL EXAMPLES")
print("=" * 60)

print("\nFind first even number:")
for i in range(1, 10):
    if i % 2 == 0:
        print(f"  Found: {i}")
        break

print("\nSum of numbers except multiples of 3:")
total = 0
for i in range(1, 11):
    if i % 3 == 0:
        continue
    total += i
print(f"  Sum: {total}")

# 20. NESTED LOOPS

print("\n" + "=" * 60)
print("20. NESTED LOOPS")
print("=" * 60)

print("\nMultiplication table:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"  {i} x {j} = {i * j}")

print("\n" + "=" * 60)
print("CONTROL STATEMENTS SUMMARY")
print("=" * 60)
print("""
STATEMENT        | PURPOSE
-----------------|------------------------------------------
if               | Execute code if condition is true
elif             | Check another condition if first is false
else             | Execute if all conditions are false
for              | Loop through sequences
while            | Loop while condition is true
break            | Exit loop immediately
continue         | Skip to next iteration
pass             | Do nothing (placeholder)
for-else         | Execute after loop if no break
while-else       | Execute after while if no break
if-else (ternary)| Single-line conditional
return           | Exit function with value
yield            | Make generator function
raise            | Raise exception
try-except       | Handle exceptions
try-finally      | Ensure cleanup code runs
""")
