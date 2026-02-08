# STRING METHODS IN PYTHON

# Case Methods
s = "Hello World"
print(s.upper())                    # HELLO WORLD
print(s.lower())                    # hello world
print(s.capitalize())               # Hello world
print(s.title())                    # Hello World
print(s.swapcase())                 # hELLO wORLD
print("hello".islower())            # True
print("HELLO".isupper())            # True

# Searching & Replacing
s = "Hello World Hello"
print(s.find("World"))              # 6
print(s.rfind("Hello"))             # 12
print(s.index("World"))             # 6
print(s.count("Hello"))             # 2
print(s.startswith("Hello"))        # True
print(s.endswith("Hello"))          # True
print(s.replace("Hello", "Hi"))     # Hi World Hi

# Stripping & Padding
s = "  Hello World  "
print(s.strip())                    # "Hello World"
print(s.lstrip())                   # "Hello World  "
print(s.rstrip())                   # "  Hello World"
print("5".zfill(3))                 # "005"
print("Hello".ljust(10))            # "Hello     "
print("Hello".rjust(10))            # "     Hello"
print("Hello".center(10))           # "  Hello   "

# Splitting & Joining
s = "Hello,World,Python"
print(s.split(","))                 # ['Hello', 'World', 'Python']
print(s.rsplit(",", 1))             # ['Hello,World', 'Python']
print("Hello World".split())        # ['Hello', 'World']
print("-".join(['a', 'b', 'c']))   # "a-b-c"
print("Hello\nWorld".splitlines())  # ['Hello', 'World']

# Character Checking
s = "Hello123"
print(s.isalpha())                  # False
print("Hello".isalpha())            # True
print("123".isdigit())              # True
print("abc123".isalnum())           # True
print("  ".isspace())               # True
print("Hello".isidentifier())       # True
print("hello".islower())            # True
print("HELLO".isupper())            # True
print("Hello World".istitle())      # True

# Encoding & Formatting
s = "Hello"
print(s.encode())                   # b'Hello'
print(s.encode('utf-8'))            # b'Hello'
print(b'Hello'.decode())            # "Hello"

# Formatting Methods
print("{} {}".format("Hello", "World"))     # "Hello World"
print("Hello {name}".format(name="Alice"))  # "Hello Alice"
print(f"{'text':>10}")              # "      text"

# Tab Expansion
s = "Hello\tWorld"
print(s.expandtabs(4))              # "Hello   World"

# String Partition
s = "Hello-World-Python"
print(s.partition("-"))             # ('Hello', '-', 'World-Python')
print(s.rpartition("-"))            # ('Hello-World', '-', 'Python')

# Translation
trans = str.maketrans("aeiou", "12345")
print("hello".translate(trans))     # "h2ll4"

# Case Checking (Decimal)
print("123".isdecimal())            # True
print("12.3".isdecimal())           # False
print("½".isnumeric())              # True
print("12".isnumeric())             # True

# Prefix & Suffix Removal (Python 3.9+)
print("Hello".removeprefix("He"))   # "llo"
print("Hello".removesuffix("lo"))   # "Hel"

# Summary of ALL String Methods:
string_methods = [
    'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith',
    'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum',
    'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier',
    'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle',
    'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans',
    'partition', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition',
    'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip',
    'swapcase', 'title', 'translate', 'upper', 'zfill'
]

print(f"Total string methods: {len(string_methods)}")