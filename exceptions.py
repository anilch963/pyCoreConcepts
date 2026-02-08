# EXCEPTIONS (ERROR HANDLING)

print("=" * 60)
print("PYTHON EXCEPTIONS AND ERROR HANDLING")
print("=" * 60)

# Basic try-except
print("\n--- Basic Try-Except ---")
try:
    result = 10 / 2
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Cannot divide by zero")

print("\nExample with error:")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")

# Multiple except blocks
print("\n--- Multiple Except Blocks ---")
try:
    data = int("abc")
except ValueError:
    print("ValueError: Cannot convert string to integer")
except TypeError:
    print("TypeError: Wrong type")

# Catching multiple exceptions in one block
print("\n--- Multiple Exceptions in One Block ---")
try:
    x = [1, 2, 3]
    print(x[10])
except (IndexError, KeyError, ZeroDivisionError):
    print("Either IndexError, KeyError, or ZeroDivisionError occurred")

# Generic Exception
print("\n--- Generic Exception ---")
try:
    result = 10 / 0
except Exception as e:
    print(f"An error occurred: {e}")

# Try-except-else
print("\n--- Try-Except-Else ---")
try:
    num = int("123")
except ValueError:
    print("Conversion failed")
else:
    print(f"Successfully converted to: {num}")

# Try-except-finally
print("\n--- Try-Except-Finally ---")
try:
    file = open("nonexistent.txt", "r")
except FileNotFoundError:
    print("File not found")
finally:
    print("Cleanup code runs always")

# Try-except-else-finally
print("\n--- Try-Except-Else-Finally ---")
try:
    x = 10
    y = 2
    result = x / y
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(f"Result: {result}")
finally:
    print("Operation completed")

# Accessing exception details
print("\n--- Exception Details ---")
try:
    result = int("not a number")
except ValueError as e:
    print(f"Exception type: {type(e).__name__}")
    print(f"Exception message: {e}")

# Raising exceptions
print("\n--- Raising Exceptions ---")
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age is unrealistic")
    return True

try:
    validate_age(25)
    print("Age is valid")
except ValueError as e:
    print(f"Validation error: {e}")

try:
    validate_age(-5)
except ValueError as e:
    print(f"Validation error: {e}")

# Custom exception
print("\n--- Custom Exception ---")
class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(f"Insufficient funds. Balance: {self.balance}")
        self.balance -= amount
        return self.balance

account = BankAccount(100)
try:
    account.withdraw(150)
except InsufficientFundsError as e:
    print(f"Error: {e}")

# Common exceptions
print("\n--- Common Exceptions ---")

# ValueError
print("\nValueError:")
try:
    int("abc")
except ValueError:
    print("  Cannot convert to integer")

# TypeError
print("\nTypeError:")
try:
    result = "5" + 5
except TypeError:
    print("  Cannot concatenate string and integer")

# IndexError
print("\nIndexError:")
try:
    lst = [1, 2, 3]
    print(lst[10])
except IndexError:
    print("  Index out of range")

# KeyError
print("\nKeyError:")
try:
    d = {"name": "Alice"}
    print(d["age"])
except KeyError:
    print("  Key not found")

# AttributeError
print("\nAttributeError:")
try:
    s = "hello"
    print(s.some_method())
except AttributeError:
    print("  Attribute not found")

# ZeroDivisionError
print("\nZeroDivisionError:")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("  Cannot divide by zero")

# FileNotFoundError
print("\nFileNotFoundError:")
try:
    with open("nonexistent.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("  File not found")

# NameError
print("\nNameError:")
try:
    print(undefined_variable)
except NameError:
    print("  Variable not defined")

# Chaining exceptions
print("\n--- Exception Chaining ---")
try:
    try:
        x = int("abc")
    except ValueError as e:
        raise RuntimeError("Failed to convert value") from e
except RuntimeError as e:
    print(f"RuntimeError: {e}")
    print(f"Caused by: {e.__cause__}")

# With statement (context manager)
print("\n--- With Statement (Context Manager) ---")
class ManagedResource:
    def __enter__(self):
        print("  Resource acquired")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("  Resource released")
        if exc_type:
            print(f"  Exception occurred: {exc_type.__name__}")
        return False

with ManagedResource() as resource:
    print("  Using resource")

# Nested try-except
print("\n--- Nested Try-Except ---")
try:
    try:
        x = [1, 2, 3]
        print(x[10])
    except IndexError:
        print("Inner: Index error caught")
        raise  # Re-raise
except IndexError:
    print("Outer: Index error caught")

# Assert
print("\n--- Assert ---")
try:
    age = 25
    assert age >= 18, "Must be at least 18"
    print("Age assertion passed")
except AssertionError as e:
    print(f"Assertion failed: {e}")

# Assert with condition
try:
    x = 5
    assert x > 0 and x < 10, "x must be between 0 and 10"
    print("x is in valid range")
except AssertionError as e:
    print(f"Assertion failed: {e}")

# Traceback
print("\n--- Traceback ---")
import traceback

try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error details:")
    traceback.print_exc()

print("\n" + "=" * 60)
print("EXCEPTION SUMMARY")
print("=" * 60)
print("""
COMPONENT         | DESCRIPTION
------------------|--------------------------------------------
try               | Block of code to try
except            | Handle specific exception
else              | Execute if no exception
finally           | Always execute (cleanup)
raise             | Raise/throw exception
assert            | Test condition, raise AssertionError
with              | Context manager (resource management)

COMMON EXCEPTIONS:
ValueError        | Invalid value
TypeError         | Wrong type
IndexError        | Index out of range
KeyError          | Dictionary key not found
AttributeError    | Attribute not found
ZeroDivisionError | Division by zero
FileNotFoundError | File not found
NameError         | Variable not defined
RuntimeError      | General runtime error
""")
