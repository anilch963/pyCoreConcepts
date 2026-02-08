# ENUMS (Enumeration)

from enum import Enum, IntEnum, auto, Flag, IntFlag

print("=" * 60)
print("PYTHON ENUMS")
print("=" * 60)

# Basic Enum
print("\n--- Basic Enum ---")
class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

print(f"Color.RED: {Color.RED}")
print(f"Color.RED.name: {Color.RED.name}")
print(f"Color.RED.value: {Color.RED.value}")

# Accessing enum members
print(f"\nColor['RED']: {Color['RED']}")
print(f"Color(1): {Color(1)}")

# Iterating through enum
print("\n--- Iterating through Enum ---")
print("All colors:")
for color in Color:
    print(f"  {color.name}: {color.value}")

# String Enum
print("\n--- String Enum ---")
class Size(Enum):
    SMALL = "S"
    MEDIUM = "M"
    LARGE = "L"
    EXTRA_LARGE = "XL"

print(f"Size.LARGE: {Size.LARGE}")
print(f"Size.LARGE.value: {Size.LARGE.value}")

for size in Size:
    print(f"  {size.name}: {size.value}")

# IntEnum (for integer enums)
print("\n--- IntEnum ---")
class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4

print(f"Priority.HIGH: {Priority.HIGH}")
print(f"Priority.HIGH == 3: {Priority.HIGH == 3}")
print(f"Priority.HIGH > Priority.LOW: {Priority.HIGH > Priority.LOW}")
print(f"Priority.HIGH + 1: {Priority.HIGH + 1}")

# auto() for automatic values
print("\n--- auto() Function ---")
class Status(Enum):
    PENDING = auto()
    APPROVED = auto()
    REJECTED = auto()
    COMPLETED = auto()

for status in Status:
    print(f"  {status.name}: {status.value}")

# Functional API
print("\n--- Functional API ---")
Animal = Enum('Animal', ['CAT', 'DOG', 'BIRD', 'FISH'])

print(f"Animal.CAT: {Animal.CAT}")
print(f"Animal.CAT.value: {Animal.CAT.value}")

for animal in Animal:
    print(f"  {animal.name}: {animal.value}")

# Functional API with values
print("\n--- Functional API with Values ---")
Fruit = Enum('Fruit', {'APPLE': 'red', 'BANANA': 'yellow', 'GRAPE': 'purple'})

for fruit in Fruit:
    print(f"  {fruit.name}: {fruit.value}")

# Flag (for bit flags)
print("\n--- Flag (Bit Flags) ---")
class Permission(Flag):
    READ = 4      # 100 in binary
    WRITE = 2     # 010 in binary
    EXECUTE = 1   # 001 in binary

user_permissions = Permission.READ | Permission.WRITE
print(f"User permissions: {user_permissions}")
print(f"Can read: {Permission.READ in user_permissions}")
print(f"Can write: {Permission.WRITE in user_permissions}")
print(f"Can execute: {Permission.EXECUTE in user_permissions}")

# IntFlag (integer flag)
print("\n--- IntFlag ---")
class FilePermission(IntFlag):
    READ = 4
    WRITE = 2
    EXECUTE = 1

perms = FilePermission.READ | FilePermission.EXECUTE
print(f"Permissions: {perms}")
print(f"Value: {perms.value}")
print(f"Has read: {bool(perms & FilePermission.READ)}")
print(f"Has write: {bool(perms & FilePermission.WRITE)}")

# Enum with methods
print("\n--- Enum with Methods ---")
class TrafficLight(Enum):
    RED = 1
    YELLOW = 2
    GREEN = 3
    
    def get_action(self):
        if self == TrafficLight.RED:
            return "Stop"
        elif self == TrafficLight.YELLOW:
            return "Wait"
        elif self == TrafficLight.GREEN:
            return "Go"

print(f"{TrafficLight.RED.name}: {TrafficLight.RED.get_action()}")
print(f"{TrafficLight.YELLOW.name}: {TrafficLight.YELLOW.get_action()}")
print(f"{TrafficLight.GREEN.name}: {TrafficLight.GREEN.get_action()}")

# Enum comparison
print("\n--- Enum Comparison ---")
print(f"Color.RED == Color.RED: {Color.RED == Color.RED}")
print(f"Color.RED == Color.BLUE: {Color.RED == Color.BLUE}")
print(f"Color.RED is Color.RED: {Color.RED is Color.RED}")

# Enum in function
print("\n--- Enum in Function ---")
def process_color(color):
    if color == Color.RED:
        return "Processing red"
    elif color == Color.GREEN:
        return "Processing green"
    elif color == Color.BLUE:
        return "Processing blue"
    else:
        return "Unknown color"

print(process_color(Color.RED))
print(process_color(Color.BLUE))

# Try-except with enum
print("\n--- Error Handling with Enum ---")
try:
    invalid_color = Color(999)
except ValueError as e:
    print(f"Error: {e}")

try:
    valid_color = Color(1)
    print(f"Found color: {valid_color.name}")
except ValueError as e:
    print(f"Error: {e}")

# Getting enum by name
print("\n--- Getting Enum by Name ---")
color_name = "RED"
try:
    color = Color[color_name]
    print(f"Color: {color}")
except KeyError:
    print(f"Color {color_name} not found")

# Enum as dictionary key
print("\n--- Enum as Dictionary Key ---")
color_meanings = {
    Color.RED: "Stop",
    Color.GREEN: "Go",
    Color.BLUE: "Consider"
}

for color, meaning in color_meanings.items():
    print(f"  {color.name}: {meaning}")

# Enum with enum alias
print("\n--- Enum Alias ---")
class Status2(Enum):
    ACTIVE = 1
    RUNNING = 1  # Alias for ACTIVE

print(f"Status2.ACTIVE: {Status2.ACTIVE}")
print(f"Status2.RUNNING: {Status2.RUNNING}")
print(f"Status2.ACTIVE == Status2.RUNNING: {Status2.ACTIVE == Status2.RUNNING}")
print(f"Status2.ACTIVE is Status2.RUNNING: {Status2.ACTIVE is Status2.RUNNING}")

# List of all values
print("\n--- All Enum Values ---")
all_colors = [c.value for c in Color]
all_names = [c.name for c in Color]
print(f"All values: {all_colors}")
print(f"All names: {all_names}")

# Unique enum members only
print("\n--- Unique Members ---")
unique_statuses = [s for s in Status2 if s.value == s.value]
print(f"Unique members: {[m.name for m in unique_statuses]}")

# Case sensitivity
print("\n--- Name Lookup ---")
try:
    color_upper = Color['RED']
    print(f"Found: {color_upper}")
except KeyError:
    print("Not found with uppercase")

try:
    color_lower = Color['red']
    print(f"Found: {color_lower}")
except KeyError:
    print("Enum lookup is case-sensitive")

print("\n" + "=" * 60)
print("ENUM SUMMARY")
print("=" * 60)
print("""
TYPE              | DESCRIPTION
------------------|----------------------------------------------
Enum              | Basic enumeration
IntEnum           | Integer-based enumeration with comparisons
auto()            | Automatic value assignment
Flag              | Bit flag enumeration
IntFlag           | Integer bit flag enumeration

ATTRIBUTES:
.name             | Name of the enum member
.value            | Value of the enum member

OPERATIONS:
Comparison        | Check equality of enum members
Iteration         | Loop through all members
Subscript         | Access by name: MyEnum['NAME']
Call              | Access by value: MyEnum(value)
Membership        | Use 'in' operator with flags
""")
