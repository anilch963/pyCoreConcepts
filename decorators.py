# DECORATORS

print("=" * 60)
print("PYTHON DECORATORS")
print("=" * 60)

# Basic decorator
print("\n--- Basic Decorator ---")
def my_decorator(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()

# Decorator without @syntax
print("\n--- Without @ Syntax ---")
def simple_decorator(func):
    def wrapper():
        print("Something before")
        func()
        print("Something after")
    return wrapper

def my_function():
    print("Inside function")

decorated = simple_decorator(my_function)
decorated()

# Decorator with arguments
print("\n--- Decorator with Arguments to Function ---")
def decorator_with_args(func):
    def wrapper(*args, **kwargs):
        print(f"Function called with args: {args}, kwargs: {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@decorator_with_args
def add(a, b):
    return a + b

result = add(5, 3)
print(f"Result: {result}")

# Decorator that takes arguments
print("\n--- Decorator Taking Arguments ---")
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            result = None
            for i in range(times):
                print(f"  Execution {i + 1}")
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")

# Timing decorator
print("\n--- Timing Decorator ---")
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Function {func.__name__} took {end - start:.6f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.1)
    return "Done"

slow_function()

# Logging decorator
print("\n--- Logging Decorator ---")
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args: {args}, kwargs: {kwargs}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return wrapper

@logger
def multiply(a, b):
    return a * b

multiply(4, 5)

# Authentication decorator
print("\n--- Authentication Decorator ---")
def require_login(func):
    def wrapper(user=None):
        if user is None:
            print("Login required!")
            return
        print(f"User {user} logged in")
        return func(user)
    return wrapper

@require_login
def view_profile(user):
    print(f"Viewing profile of {user}")

view_profile()
view_profile("Alice")

# Chaining decorators
print("\n--- Chaining Decorators ---")
def decorator1(func):
    def wrapper():
        print("Decorator 1 start")
        func()
        print("Decorator 1 end")
    return wrapper

def decorator2(func):
    def wrapper():
        print("Decorator 2 start")
        func()
        print("Decorator 2 end")
    return wrapper

@decorator1
@decorator2
def my_func():
    print("My function")

my_func()

# Preserving function metadata
print("\n--- Preserving Metadata ---")
from functools import wraps

def my_decorator_proper(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        """Wrapper function"""
        print("Wrapped!")
        return func(*args, **kwargs)
    return wrapper

@my_decorator_proper
def documented_function():
    """Original function documentation"""
    return "Result"

print(f"Function name: {documented_function.__name__}")
print(f"Docstring: {documented_function.__doc__}")

# Decorator for validation
print("\n--- Validation Decorator ---")
def validate_age(func):
    def wrapper(age):
        if not isinstance(age, int) or age < 0 or age > 150:
            print("Invalid age!")
            return None
        return func(age)
    return wrapper

@validate_age
def check_age(age):
    return f"Age {age} is valid"

print(check_age(25))
print(check_age(-5))
print(check_age("abc"))

# Caching/Memoization decorator
print("\n--- Caching Decorator ---")
def memoize(func):
    cache = {}
    
    def wrapper(n):
        if n not in cache:
            cache[n] = func(n)
        return cache[n]
    
    return wrapper

@memoize
def expensive_function(n):
    print(f"Computing result for {n}")
    time.sleep(0.1)
    return n ** 2

print("First call:")
result1 = expensive_function(5)
print("Second call (cached):")
result2 = expensive_function(5)

# Counter decorator
print("\n--- Counter Decorator ---")
def count_calls(func):
    func.calls = 0
    
    def wrapper(*args, **kwargs):
        func.calls += 1
        print(f"Call #{func.calls} to {func.__name__}")
        return func(*args, **kwargs)
    
    return wrapper

@count_calls
def say_hi():
    print("Hi!")

say_hi()
say_hi()
say_hi()

# Type checking decorator
print("\n--- Type Checking Decorator ---")
def type_check(*expected_types):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for arg, expected_type in zip(args, expected_types):
                if not isinstance(arg, expected_type):
                    raise TypeError(f"Expected {expected_type}, got {type(arg)}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@type_check(int, int)
def add_typed(a, b):
    return a + b

print(add_typed(5, 3))
# add_typed("5", 3)  # Would raise TypeError

# Retry decorator
print("\n--- Retry Decorator ---")
def retry(max_attempts):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
                    if attempt == max_attempts:
                        raise
        return wrapper
    return decorator

@retry(3)
def unreliable_function():
    import random
    if random.random() < 0.7:
        raise ValueError("Random failure")
    return "Success"

try:
    result = unreliable_function()
    print(f"Result: {result}")
except Exception as e:
    print(f"Failed after all attempts: {e}")

print("\n" + "=" * 60)
print("DECORATOR PATTERNS")
print("=" * 60)
print("""
PATTERN                   | USE CASE
--------------------------|---------------------------
Simple decorator          | Add behavior to function
Decorator with arguments  | Pass options to decorator
Chained decorators        | Apply multiple decorators
Functools.wraps           | Preserve metadata
Class decorator           | Decorate entire class
Method decorator          | Decorate instance method

COMMON USES:
✓ Logging and debugging
✓ Authentication/Authorization
✓ Caching/Memoization
✓ Input validation
✓ Performance timing
✓ Retry logic
✓ Type checking
✓ Rate limiting
""")
