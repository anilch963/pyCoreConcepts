# LISTS

print("=" * 60)
print("PYTHON LISTS")
print("=" * 60)

# Creating Lists
print("\n--- Creating Lists ---")
list1 = [1, 2, 3, 4, 5]
list2 = ["apple", "banana", "cherry"]
list3 = [1, "hello", 3.14, True]
list4 = []
list5 = list()

print(f"Integer list: {list1}")
print(f"String list: {list2}")
print(f"Mixed list: {list3}")
print(f"Empty list: {list4}")
print(f"Empty list (constructor): {list5}")

# List indexing
print("\n--- List Indexing ---")
print(f"list1[0]: {list1[0]}")
print(f"list1[2]: {list1[2]}")
print(f"list1[-1]: {list1[-1]}")
print(f"list1[-2]: {list1[-2]}")

# List slicing
print("\n--- List Slicing ---")
print(f"list1[1:4]: {list1[1:4]}")
print(f"list1[:3]: {list1[:3]}")
print(f"list1[2:]: {list1[2:]}")
print(f"list1[::2]: {list1[::2]}")
print(f"list1[::-1]: {list1[::-1]}")

# List length
print("\n--- List Length ---")
print(f"len(list1): {len(list1)}")
print(f"len(list2): {len(list2)}")
print(f"len([]): {len([])}")

# List membership
print("\n--- List Membership ---")
print(f"2 in list1: {2 in list1}")
print(f"10 in list1: {10 in list1}")
print(f"'apple' in list2: {'apple' in list2}")
print(f"'grape' not in list2: {'grape' not in list2}")

# Adding elements
print("\n--- Adding Elements ---")
list_add = [1, 2, 3]
print(f"Original: {list_add}")

list_add.append(4)
print(f"After append(4): {list_add}")

list_add.extend([5, 6])
print(f"After extend([5, 6]): {list_add}")

list_add.insert(0, 0)
print(f"After insert(0, 0): {list_add}")

# Removing elements
print("\n--- Removing Elements ---")
list_remove = [1, 2, 3, 4, 5]
print(f"Original: {list_remove}")

removed = list_remove.pop()
print(f"After pop(): {list_remove}, removed: {removed}")

list_remove.pop(1)
print(f"After pop(1): {list_remove}")

list_remove.remove(3)
print(f"After remove(3): {list_remove}")

list_clear = [1, 2, 3]
list_clear.clear()
print(f"After clear(): {list_clear}")

# List operations
print("\n--- List Operations ---")
list_a = [1, 2, 3]
list_b = [4, 5, 6]
print(f"[1,2,3] + [4,5,6]: {list_a + list_b}")
print(f"[1,2] * 3: {[1, 2] * 3}")

# Finding elements
print("\n--- Finding Elements ---")
list_find = [1, 2, 3, 2, 4, 2, 5]
print(f"List: {list_find}")
print(f"list.count(2): {list_find.count(2)}")
print(f"list.index(3): {list_find.index(3)}")

try:
    list_find.index(10)
except ValueError:
    print(f"list.index(10): ValueError - 10 not in list")

# Sorting and reversing
print("\n--- Sorting and Reversing ---")
list_sort = [3, 1, 4, 1, 5, 9]
print(f"Original: {list_sort}")

list_sort.sort()
print(f"After sort(): {list_sort}")

list_sort.sort(reverse=True)
print(f"After sort(reverse=True): {list_sort}")

list_reverse = [1, 2, 3, 4, 5]
list_reverse.reverse()
print(f"After reverse(): {list_reverse}")

# Copying lists
print("\n--- Copying Lists ---")
original = [1, 2, 3]
shallow_copy = original.copy()
list_copy = list(original)
slice_copy = original[:]

print(f"Original: {original}")
print(f"Shallow copy: {shallow_copy}")
print(f"List copy: {list_copy}")
print(f"Slice copy: {slice_copy}")

# Modifying copy doesn't affect original
shallow_copy.append(4)
print(f"After modifying copy, original: {original}, copy: {shallow_copy}")

# List comprehension
print("\n--- List Comprehension ---")
squares = [x ** 2 for x in range(1, 6)]
print(f"Squares: {squares}")

even_squares = [x ** 2 for x in range(1, 11) if x % 2 == 0]
print(f"Even squares: {even_squares}")

# Nested list comprehension
matrix = [[i + j for j in range(3)] for i in range(3)]
print(f"Matrix: {matrix}")

# Iterating with enumerate
print("\n--- Iterating with enumerate ---")
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(f"  {index}: {color}")

# Iterating with zip
print("\n--- Iterating with zip ---")
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"  {name}: {age}")

# List unpacking
print("\n--- List Unpacking ---")
a, b, c = [1, 2, 3]
print(f"a={a}, b={b}, c={c}")

first, *middle, last = [1, 2, 3, 4, 5]
print(f"first={first}, middle={middle}, last={last}")

# Nested lists
print("\n--- Nested Lists ---")
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(f"Matrix: {matrix}")
print(f"matrix[0]: {matrix[0]}")
print(f"matrix[0][1]: {matrix[0][1]}")
print(f"matrix[2][2]: {matrix[2][2]}")

# Flattening lists
print("\n--- Flattening Lists ---")
nested = [[1, 2], [3, 4], [5, 6]]
flattened = [item for sublist in nested for item in sublist]
print(f"Nested: {nested}")
print(f"Flattened: {flattened}")

# List modification
print("\n--- List Modification ---")
list_mod = [1, 2, 3, 4, 5]
print(f"Original: {list_mod}")

list_mod[0] = 10
print(f"After list_mod[0] = 10: {list_mod}")

list_mod[1:3] = [20, 30]
print(f"After list_mod[1:3] = [20, 30]: {list_mod}")

list_mod[2:4] = []
print(f"After list_mod[2:4] = []: {list_mod}")

# Using filter and map
print("\n--- Using filter and map ---")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")

squared = list(map(lambda x: x ** 2, numbers))
print(f"Squared: {squared}")

# List methods summary
print("\n" + "=" * 60)
print("LIST METHODS SUMMARY")
print("=" * 60)
print("""
METHOD            | PURPOSE
------------------|--------------------------------------------
append(x)         | Add element at end
extend(iterable)  | Add all elements from iterable
insert(i, x)      | Insert element at position i
remove(x)         | Remove first occurrence of x
pop([i])          | Remove and return element at index i
clear()           | Remove all elements
index(x)          | Return index of first occurrence
count(x)          | Count occurrences of x
sort([key], [...])| Sort list in place
reverse()         | Reverse list in place
copy()            | Return shallow copy
""")
