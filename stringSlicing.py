# STRING SLICING

print("=" * 60)
print("STRING SLICING")
print("=" * 60)

# Basic slicing
text = "Python"
print(f"\nString: '{text}'")
print(f"Indices: 0:'P', 1:'y', 2:'t', 3:'h', 4:'o', 5:'n'")

# Positive indexing
print("\n--- Positive Indexing ---")
print(f"text[0]: '{text[0]}'")      # P
print(f"text[1]: '{text[1]}'")      # y
print(f"text[5]: '{text[5]}'")      # n

# Negative indexing
print("\n--- Negative Indexing ---")
print(f"text[-1]: '{text[-1]}'")    # n (last character)
print(f"text[-2]: '{text[-2]}'")    # o (second to last)
print(f"text[-6]: '{text[-6]}'")    # P (first character)

# Basic slicing: string[start:stop]
print("\n--- Basic Slicing [start:stop] ---")
print(f"text[0:3]: '{text[0:3]}'")  # Pyt (0,1,2)
print(f"text[1:4]: '{text[1:4]}'")  # yth (1,2,3)
print(f"text[2:6]: '{text[2:6]}'")  # thon (2,3,4,5)

# Omitting start
print("\n--- Omitting Start ---")
print(f"text[:3]: '{text[:3]}'")    # Pyt (from beginning)
print(f"text[:4]: '{text[:4]}'")    # Pyth

# Omitting stop
print("\n--- Omitting Stop ---")
print(f"text[2:]: '{text[2:]}'")    # thon (to end)
print(f"text[4:]: '{text[4:]}'")    # on

# Omitting both
print("\n--- Omitting Both ---")
print(f"text[:]: '{text[:]}'")      # Python (entire string)

# Negative slicing
print("\n--- Negative Slicing ---")
print(f"text[-4:]: '{text[-4:]}'")      # thon (last 4 characters)
print(f"text[:-2]: '{text[:-2]}'")      # Pyth (all except last 2)
print(f"text[-5:-2]: '{text[-5:-2]}'")  # yth (from -5 to -2)

# Slicing with step: string[start:stop:step]
print("\n--- Slicing with Step [start:stop:step] ---")
print(f"text[::1]: '{text[::1]}'")      # Python (every 1st character)
print(f"text[::2]: '{text[::2]}'")      # Pto (every 2nd character)
print(f"text[::3]: '{text[::3]}'")      # Phn (every 3rd character)
print(f"text[1::2]: '{text[1::2]}'")    # yho (from index 1, every 2nd)

# Negative step (reverse)
print("\n--- Negative Step (Reverse) ---")
print(f"text[::-1]: '{text[::-1]}'")    # nohtyP (reversed)
print(f"text[::-2]: '{text[::-2]}'")    # noyP (reversed, every 2nd)
print(f"text[5:0:-1]: '{text[5:0:-1]}'") # nohty (from 5 to 1, reversed)

# Slicing with longer step
print("\n--- Longer Step ---")
sentence = "Hello World Python"
print(f"String: '{sentence}'")
print(f"[::1]: '{sentence[::1]}'")
print(f"[::2]: '{sentence[::2]}'")
print(f"[::3]: '{sentence[::3]}'")
print(f"[::4]: '{sentence[::4]}'")

# Complete reverse
print("\n--- Complete Reverse ---")
print(f"Original: '{sentence}'")
print(f"Reversed: '{sentence[::-1]}'")

# Slicing strings to extract parts
print("\n--- Extracting Parts ---")
email = "user@example.com"
print(f"Email: '{email}'")
print(f"Username (before @): '{email[:email.index('@')]}'")
print(f"Domain: '{email[email.index('@')+1:]}'")

# Slicing for common patterns
print("\n--- Common Patterns ---")
phone = "9876543210"
print(f"Phone: '{phone}'")
print(f"Area code: {phone[:3]}")
print(f"Exchange: {phone[3:6]}")
print(f"Line number: {phone[6:]}")

# Date slicing
date = "2024-01-25"
print(f"\nDate: '{date}'")
print(f"Year: {date[:4]}")
print(f"Month: {date[5:7]}")
print(f"Day: {date[8:]}")

# Slicing immutability
print("\n--- Slicing is Immutable ---")
text = "Hello"
print(f"Original: '{text}'")
# text[0] = 'J'  # Would raise TypeError
sliced = 'J' + text[1:]
print(f"Modified: '{sliced}'")

# Performance example
print("\n--- Slicing Performance ---")
long_string = "x" * 1000000
part = long_string[100000:200000]
print(f"Sliced 100000 characters from 1 million char string")
print(f"Length of slice: {len(part)}")

# Empty slices
print("\n--- Empty Slices ---")
print(f"text[3:3]: '{text[3:3]}'")  # Empty
print(f"text[10:20]: '{text[10:20]}'")  # Empty (out of range)

# Slice assignment with lists (not strings, but similar concept)
print("\n--- Slice Operations Summary ---")
print("""
OPERATION              | DESCRIPTION
-----------------------|--------------------------------------------
string[i]             | Single character at index i
string[i:j]           | Characters from i to j (j not included)
string[i:j:k]         | Characters from i to j with step k
string[:i]            | Characters from start to i
string[i:]            | Characters from i to end
string[:]             | Entire string (copy)
string[::-1]          | Reversed string
string[::2]           | Every 2nd character
string[start:end:step]| Full slice syntax
""")
