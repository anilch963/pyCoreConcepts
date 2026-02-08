# TYPE ANNOTATIONS

print("=" * 60)
print("PYTHON TYPE ANNOTATIONS")
print("=" * 60)

# Basic type annotations
print("\n--- Basic Type Annotations ---")
def greet(name: str) -> str:
    return f"Hello, {name}!"

print(greet("Alice"))

# Multiple parameters
print("\n--- Multiple Parameters ---")
def add(a: int, b: int) -> int:
    return a + b

print(f"add(5, 3) = {add(5, 3)}")

# Different return types
print("\n--- Different Return Types ---")
def get_age() -> int:
    return 25

def get_name() -> str:
    return "Alice"

def is_valid() -> bool:
    return True

def get_nothing() -> None:
    print("This function returns nothing")

get_nothing()

# Optional type
print("\n--- Optional Type ---")
from typing import Optional

def find_user(user_id: int) -> Optional[str]:
    if user_id == 1:
        return "Alice"
    return None

print(find_user(1))
print(find_user(999))

# List type
print("\n--- List Type ---")
from typing import List

def process_numbers(numbers: List[int]) -> int:
    return sum(numbers)

result = process_numbers([1, 2, 3, 4, 5])
print(f"Sum: {result}")

# Tuple type
print("\n--- Tuple Type ---")
from typing import Tuple

def get_coordinates() -> Tuple[int, int]:
    return (10, 20)

x, y = get_coordinates()
print(f"Coordinates: ({x}, {y})")

# Dictionary type
print("\n--- Dictionary Type ---")
from typing import Dict

def create_user(data: Dict[str, str]) -> Dict[str, str]:
    return {"id": "1", **data}

user = create_user({"name": "Alice", "email": "alice@example.com"})
print(f"User: {user}")

# Set type
print("\n--- Set Type ---")
from typing import Set

def get_unique_numbers(numbers: List[int]) -> Set[int]:
    return set(numbers)

unique = get_unique_numbers([1, 2, 2, 3, 3, 3])
print(f"Unique: {unique}")

# Union type
print("\n--- Union Type ---")
from typing import Union

def process_value(value: Union[int, str]) -> str:
    return str(value).upper() if isinstance(value, str) else str(value)

print(process_value("hello"))
print(process_value(42))

# Any type
print("\n--- Any Type ---")
from typing import Any

def flexible_function(value: Any) -> Any:
    return value

print(flexible_function("anything"))
print(flexible_function(42))

# Callable type
print("\n--- Callable Type ---")
from typing import Callable

def apply_operation(x: int, y: int, operation: Callable[[int, int], int]) -> int:
    return operation(x, y)

result = apply_operation(5, 3, lambda a, b: a + b)
print(f"Result: {result}")

# TypedDict
print("\n--- TypedDict ---")
from typing import TypedDict

class Person(TypedDict):
    name: str
    age: int
    city: str

def process_person(person: Person) -> str:
    return f"{person['name']}, {person['age']}, {person['city']}"

person_data: Person = {"name": "Alice", "age": 30, "city": "NYC"}
print(process_person(person_data))

# Generic types
print("\n--- Generic Types ---")
from typing import TypeVar, Generic

T = TypeVar('T')

def get_first(items: List[T]) -> T:
    return items[0]

first_int = get_first([1, 2, 3])
first_str = get_first(["a", "b", "c"])
print(f"First int: {first_int}")
print(f"First str: {first_str}")

# Literal type
print("\n--- Literal Type ---")
from typing import Literal

def process_status(status: Literal["active", "inactive"]) -> str:
    if status == "active":
        return "User is active"
    return "User is inactive"

print(process_status("active"))

# Forward references
print("\n--- Forward References ---")
class TreeNode:
    def __init__(self, value: int):
        self.value = value
        self.children: List['TreeNode'] = []
    
    def add_child(self, child: 'TreeNode') -> None:
        self.children.append(child)

root = TreeNode(1)
child1 = TreeNode(2)
root.add_child(child1)
print(f"Root value: {root.value}")
print(f"Child value: {root.children[0].value}")

# Class annotations
print("\n--- Class Annotations ---")
class Calculator:
    def __init__(self, initial: int = 0) -> None:
        self.value: int = initial
    
    def add(self, x: int) -> int:
        self.value += x
        return self.value
    
    def multiply(self, x: int) -> int:
        self.value *= x
        return self.value

calc = Calculator(10)
print(f"After add(5): {calc.add(5)}")
print(f"After multiply(2): {calc.multiply(2)}")

# *args and **kwargs
print("\n--- *args and **kwargs Annotations ---")
def flexible_function(
    *args: int,
    **kwargs: str
) -> None:
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

flexible_function(1, 2, 3, name="Alice", city="NYC")

# Checking annotations
print("\n--- Checking Annotations ---")
def annotated_function(name: str, age: int) -> str:
    """Example function"""
    return f"{name} is {age}"

print(f"Annotations: {annotated_function.__annotations__}")

# Runtime type checking
print("\n--- Runtime Type Checking ---")
def validate_and_process(value: int) -> int:
    if not isinstance(value, int):
        raise TypeError(f"Expected int, got {type(value)}")
    return value * 2

print(validate_and_process(5))

# Type hints in modern Python
print("\n--- Python 3.10+ Union Syntax ---")
# In Python 3.10+, you can use: Union[int, str] can be written as int | str
# def modern_function(value: int | str) -> None: ...

# Checking if annotation support is available
from typing import get_type_hints

def example(name: str, age: int) -> str:
    return f"{name} is {age}"

hints = get_type_hints(example)
print(f"Type hints: {hints}")

print("\n" + "=" * 60)
print("TYPE ANNOTATIONS SUMMARY")
print("=" * 60)
print("""
BASIC TYPES:
int, str, bool, float, bytes

COLLECTION TYPES:
List[T]           | List of type T
Dict[K, V]        | Dictionary with keys K and values V
Tuple[T1, T2]     | Tuple of specific types
Set[T]            | Set of type T

SPECIAL TYPES:
Optional[T]       | T or None
Union[T1, T2]     | Either T1 or T2
Any               | Any type
Callable[[P], R]  | Function taking P, returning R
Literal[val]      | Specific literal value

BENEFITS:
✓ Better IDE support
✓ Self-documenting code
✓ Type checking tools (mypy, pyright)
✓ Catch bugs earlier
✓ Improved readability

NOTE:
Type hints are not enforced at runtime by default!
Use tools like mypy to check types statically.
""")
