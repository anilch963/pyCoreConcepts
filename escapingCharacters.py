# ESCAPING CHARACTERS

print("=" * 60)
print("ESCAPING CHARACTERS")
print("=" * 60)

# Single quote
print("\n--- Single Quote ---")
text1 = "It's a beautiful day"
print(text1)

text2 = 'It\'s a beautiful day'
print(text2)

# Double quote
print("\n--- Double Quote ---")
text3 = 'He said "Hello"'
print(text3)

text4 = "He said \"Hello\""
print(text4)

# Backslash
print("\n--- Backslash ---")
path = "C:\\Users\\Documents\\file.txt"
print(f"Windows path: {path}")

path_raw = r"C:\Users\Documents\file.txt"
print(f"Raw string path: {path_raw}")

# Newline
print("\n--- Newline (\\n) ---")
text = "Line 1\nLine 2\nLine 3"
print(text)

# Tab
print("\n--- Tab (\\t) ---")
text = "Name\tAge\tCity"
print(text)

# Carriage return
print("\n--- Carriage Return (\\r) ---")
text = "Hello\rWorld"
print(f"Result: {text}")  # World (overwrites Hello)

# Backspace
print("\n--- Backspace (\\b) ---")
text = "Hello\bWorld"
print(f"Result: {text}")

# Form feed
print("\n--- Form Feed (\\f) ---")
text = "Page1\fPage2"
print(repr(text))  # Shows the actual escape sequence

# Vertical tab
print("\n--- Vertical Tab (\\v) ---")
text = "Line1\vLine2"
print(repr(text))

# Null character
print("\n--- Null Character (\\0) ---")
text = "Hello\0World"
print(repr(text))

# Hexadecimal escape
print("\n--- Hexadecimal Escape (\\x) ---")
text = "\x41\x42\x43"  # ABC in hex
print(f"Hex escape: {text}")

# Unicode escape
print("\n--- Unicode Escape (\\u and \\U) ---")
text1 = "\u0041\u0042\u0043"  # ABC in unicode
print(f"Unicode (4 digits): {text1}")

text2 = "\U0001F600"  # Grinning face emoji
print(f"Unicode (8 digits): {text2}")

# Named unicode
print("\n--- Named Unicode Escape (\\N) ---")
text = "\N{GREEK CAPITAL LETTER ALPHA}"
print(f"Named unicode: {text}")

# Raw strings
print("\n--- Raw Strings (r prefix) ---")
raw_text = r"C:\new\folder"
print(f"Raw string: {raw_text}")

normal_text = "C:\\new\\folder"
print(f"Normal string: {normal_text}")

# Raw strings with newline
raw_multi = r"Line1\nLine2"
print(f"Raw multi-line: {raw_multi}")

# Octal escape
print("\n--- Octal Escape (\\ooo) ---")
text = "\101\102\103"  # ABC in octal
print(f"Octal escape: {text}")

# Summary table
print("\n" + "=" * 60)
print("ESCAPE SEQUENCES SUMMARY")
print("=" * 60)
print("""
ESCAPE SEQ | NAME                | EXAMPLE
-----------|---------------------|------------------
\\'         | Single quote        | 'It\\'s'
\\"         | Double quote        | "He said \\"Hi\\""
\\\\         | Backslash          | C:\\\\folder
\\n         | Newline            | Line1\\nLine2
\\r         | Carriage return    | Text\\rOverwrite
\\t         | Tab                | Col1\\tCol2
\\b         | Backspace          | Hello\\bWorld
\\f         | Form feed          | Page1\\fPage2
\\v         | Vertical tab       | Line1\\vLine2
\\0         | Null character     | Null\\0Char
\\xhh       | Hex (2 digits)     | \\x41 = 'A'
\\uhhhh     | Unicode (4 digits) | \\u0041 = 'A'
\\Uhhhhhhhh | Unicode (8 digits) | \\U0001F600 = '😀'
\\N{name}   | Named unicode      | \\N{GREEK CAPITAL LETTER ALPHA}
\\ooo       | Octal (3 digits)   | \\101 = 'A'
r'...'      | Raw string         | r'C:\\folder'
""")

# Practical examples
print("\n" + "=" * 60)
print("PRACTICAL EXAMPLES")
print("=" * 60)

# File paths
print("\n--- File Paths ---")
windows_path = "C:\\Users\\Documents\\file.txt"
print(f"Windows: {windows_path}")

# Regular expressions
print("\n--- Regular Expressions ---")
regex = r"\d{3}-\d{3}-\d{4}"  # Phone number pattern
print(f"Regex pattern: {regex}")

# Multiline strings
print("\n--- Multiline Strings ---")
multiline = """First line
Second line
Third line"""
print(multiline)

# Escaped quotes in quotes
print("\n--- Complex Escaping ---")
text = "He said, \"It's working!\""
print(text)

text2 = 'She replied, "That\'s great!"'
print(text2)
