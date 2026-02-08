# FUNCTIONS

print("=" * 60)
print("PYTHON FUNCTIONS")
print("=" * 60)

# Basic function
print("\n--- Basic Function ---")
def greet():
    print("Hello!")

greet()

# Function with parameters
print("\n--- Function with Parameters ---")
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# Function with multiple parameters
print("\n--- Multiple Parameters ---")
def add(a, b):
    result = a + b
    return result

print(f"add(5, 3) = {add(5, 3)}")

# Function with default parameters
print("\n--- Default Parameters ---")
def introduce(name, age=25, city="Unknown"):
    print(f"{name} is {age} years old and lives in {city}")

introduce("Alice")
introduce("Bob", 30)
introduce("Charlie", 35, "NYC")

# Function with return value
print("\n--- Return Value ---")
def multiply(x, y):
    return x * y

result = multiply(4, 5)
print(f"multiply(4, 5) = {result}")

# Function with multiple return values
print("\n--- Multiple Return Values ---")
def get_min_max(numbers):
    return min(numbers), max(numbers)

numbers = [3, 1, 4, 1, 5, 9, 2, 6]
min_val, max_val = get_min_max(numbers)
print(f"Min: {min_val}, Max: {max_val}")

# Function with *args
print("\n--- *args (Variable Arguments) ---")
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

print(f"sum_all(1, 2, 3): {sum_all(1, 2, 3)}")
print(f"sum_all(1, 2, 3, 4, 5): {sum_all(1, 2, 3, 4, 5)}")

# Function with **kwargs
print("\n--- **kwargs (Keyword Arguments) ---")
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print("Example 1:")
print_info(name="Alice", age=30, city="NYC")
print("Example 2:")
print_info(product="Laptop", price=1000, stock=50)

# Function with *args and **kwargs
print("\n--- *args and **kwargs ---")
def full_function(*args, **kwargs):
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

full_function(1, 2, 3, name="Alice", age=30)

# Docstring
print("\n--- Docstring ---")
def calculate_area(radius):
    """
    Calculate the area of a circle.
    
    Args:
        radius: The radius of the circle
    
    Returns:
        The area of the circle
    """
    import math
    return math.pi * radius ** 2

print(f"Area of circle with radius 5: {calculate_area(5):.2f}")
print(f"Docstring: {calculate_area.__doc__}")

# Type annotations
print("\n--- Type Annotations ---")
def add_typed(a: int, b: int) -> int:
    return a + b

print(f"add_typed(5, 3) = {add_typed(5, 3)}")

def greet_typed(name: str) -> str:
    return f"Hello, {name}!"

print(greet_typed("Alice"))

# Anonymous function (lambda)
print("\n--- Lambda Function ---")
square = lambda x: x ** 2
print(f"square(5) = {square(5)}")

multiply_lambda = lambda x, y: x * y
print(f"multiply(4, 3) = {multiply_lambda(4, 3)}")

# Lambda with map
print("\n--- Lambda with map ---")
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"Squared: {squared}")

# Lambda with filter
print("\n--- Lambda with filter ---")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")

# Function as argument
print("\n--- Function as Argument ---")
def apply_function(func, value):
    return func(value)

def double(x):
    return x * 2

result = apply_function(double, 5)
print(f"apply_function(double, 5) = {result}")

# Nested function
print("\n--- Nested Function ---")
def outer(x):
    def inner(y):
        return x + y
    return inner

add_5 = outer(5)
print(f"add_5(3) = {add_5(3)}")
print(f"add_5(10) = {add_5(10)}")

# Closure
print("\n--- Closure ---")
def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

multiply_by_3 = make_multiplier(3)
multiply_by_5 = make_multiplier(5)

print(f"multiply_by_3(10) = {multiply_by_3(10)}")
print(f"multiply_by_5(10) = {multiply_by_5(10)}")

# Decorator
print("\n--- Decorator ---")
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

# Recursion
print("\n--- Recursion ---")
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"factorial(5) = {factorial(5)}")

# Function with scope
print("\n--- Variable Scope ---")
global_var = 10

def function_scope():
    local_var = 20
    print(f"global_var: {global_var}")
    print(f"local_var: {local_var}")

function_scope()

# Using global keyword
print("\n--- Global Keyword ---")
count = 0

def increment():
    global count
    count += 1
    return count

print(f"increment() = {increment()}")
print(f"increment() = {increment()}")
print(f"increment() = {increment()}")

# Using nonlocal keyword
print("\n--- Nonlocal Keyword ---")
def outer_scope():
    x = 5
    
    def inner_scope():
        nonlocal x
        x += 1
        return x
    
    print(f"After inner_scope(): {inner_scope()}")
    print(f"x in outer_scope: {x}")

outer_scope()

# Generator function
print("\n--- Generator Function ---")
def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for num in count_up(3):
    print(f"  {num}")

# Function documentation
print("\n--- Function Information ---")
def example_func(a, b):
    """Example function with parameters a and b"""
    return a + b

print(f"Function name: {example_func.__name__}")
print(f"Docstring: {example_func.__doc__}")

print("\n" + "=" * 60)
print("FUNCTION SUMMARY")
print("=" * 60)
print("""
CONCEPT           | DESCRIPTION
------------------|--------------------------------------------
def               | Define function
return            | Return value from function
parameter         | Named input to function
argument          | Actual value passed to function
*args             | Variable positional arguments
**kwargs          | Variable keyword arguments
default argument  | Parameter with default value
docstring         | Documentation string
lambda            | Anonymous function
closure           | Function accessing outer scope
decorator         | Function wrapping another function
recursion         | Function calling itself
generator         | Function using yield
scope             | Variable visibility (local/global)
nonlocal          | Reference variable in enclosing scope
""")
