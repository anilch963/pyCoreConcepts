# Python Core Concepts

A comprehensive educational repository containing 27 Python files covering all fundamental programming concepts. Each file is standalone, executable, and includes multiple practical examples with clear explanations.

## 📚 Repository Overview

This repository serves as a complete Python learning resource, designed for students and developers who want to understand Python from the ground up. Every concept is demonstrated with working code examples.

---

## 📁 Files and Descriptions

### 🔤 String Operations

#### [stringMethods.py](stringMethods.py)
Comprehensive guide to all Python string methods including:
- Case conversion (upper, lower, title, capitalize)
- String search (find, index, count)
- String manipulation (replace, strip, split, join, format)
- String validation (isalpha, isdigit, isspace, etc.)
- Practical examples with real-world use cases

#### [escapingCharacters.py](escapingCharacters.py)
Complete coverage of escape sequences and special characters:
- Common escape sequences (\n, \t, \r, \\, \')
- Unicode escapes (\x, \u, \N)
- Raw strings and multi-line strings
- Practical file paths and data examples

#### [stringSlicing.py](stringSlicing.py)
String indexing and slicing operations:
- Positive and negative indexing
- Slicing with start, stop, and step parameters
- Reverse operations and string extraction
- Common slicing patterns and use cases

---

### 📊 Data Types

#### [dataTypes.py](dataTypes.py)
All Python data types with comprehensive coverage:
- Numeric types (int, float, complex)
- Text type (str)
- Sequence types (list, tuple, range)
- Mapping type (dict)
- Set types (set, frozenset)
- Boolean and None types
- Type checking and conversion

#### [booleans.py](booleans.py)
Boolean operations and logic:
- Boolean values (True, False)
- Logical operators (and, or, not)
- Comparison operators
- Truthy and falsy values
- Boolean functions (all, any)
- Truth tables and logic gates

#### [lists.py](lists.py)
Complete list operations and methods:
- List creation and indexing
- List methods (append, extend, insert, remove, pop, etc.)
- List slicing and copying
- List comprehensions basics
- Common list patterns

#### [tuples.py](tuples.py)
Immutable sequence operations:
- Tuple creation and unpacking
- Tuple methods (count, index)
- Named tuples (namedtuple)
- Tuple unpacking and packing
- Use cases for immutable data

#### [dictionaries.py](dictionaries.py)
Dictionary operations and methods:
- Dictionary creation and access
- Dictionary methods (keys, values, items, get, pop, update)
- Dictionary comprehensions
- Nested dictionaries
- Sorting and filtering dictionaries

#### [sets.py](sets.py)
Set operations and mathematical set algebra:
- Set creation and basic operations
- Set methods (add, remove, discard, pop, clear)
- Set operations (union, intersection, difference, symmetric_difference)
- Frozenset (immutable sets)
- Set comprehensions

---

### ⚙️ Operators and Expressions

#### [operators.py](operators.py)
All operator types with examples:
- Arithmetic operators (+, -, *, /, //, %, **)
- Comparison operators (==, !=, <, >, <=, >=)
- Logical operators (and, or, not)
- Assignment operators (=, +=, -=, *=, /=, etc.)
- Bitwise operators (&, |, ^, ~, <<, >>)
- Membership and identity operators

#### [expressionsAndStatements.py](expressionsAndStatements.py)
Understanding expressions vs statements:
- Expression types and evaluation
- Statement types and execution
- Compound statements
- Expression statements
- Control flow statements

#### [variables.py](variables.py)
Variable assignment and scope:
- Variable naming conventions
- Dynamic typing and type checking
- Variable scope (global, local, nonlocal)
- Variable unpacking
- Type hints and annotations
- Memory references and identity

---

### 🎛️ Control Flow

#### [controlStatements.py](controlStatements.py)
All control flow structures:
- if/elif/else statements
- Ternary conditional operator
- for loops with ranges, lists, strings
- while loops
- break, continue, and pass statements
- for-else and while-else constructs

#### [loops.py](loops.py)
Advanced looping techniques:
- for loops with enumerate
- for loops with zip
- while loops and infinite loops
- Nested loops
- Loop control (break, continue)
- Loop-else constructs
- Loop best practices

---

### 🔧 Functions and Advanced Concepts

#### [functions.py](functions.py)
Function definition and advanced features:
- Function definition with def keyword
- Parameters and arguments
- Default parameters
- *args (variable positional arguments)
- **kwargs (variable keyword arguments)
- Return statements and return values
- Nested functions and closures
- Function scope and nonlocal keyword
- Decorators introduction

#### [lambdaFunctions.py](lambdaFunctions.py)
Anonymous function definitions:
- Lambda function syntax
- Lambda with single and multiple parameters
- Lambda with map, filter, sorted
- Lambda in data structures
- Conditional lambdas
- When to use lambdas vs functions

#### [mapFilterReduce.py](mapFilterReduce.py)
Functional programming primitives:
- map() function for transformations
- filter() function for selection
- reduce() function from functools
- Combining map, filter, and reduce
- Comparison with list comprehensions
- Real-world functional programming examples

#### [recursion.py](recursion.py)
Recursive function design:
- Base case and recursive case
- Simple recursion examples (factorial, fibonacci)
- Tail recursion
- Tree and graph traversal
- Memoization for performance
- Common recursive algorithms
- Recursion depth and limits

#### [decorators.py](decorators.py)
Function and class decorators:
- Basic decorator syntax
- Decorators with arguments
- Function wrapping with functools.wraps
- Multiple decorators (chaining)
- Practical decorators (timing, logging, caching)
- Class decorators
- Decorator best practices

#### [listComprehension.py](listComprehension.py)
Comprehension syntax for data structures:
- List comprehensions basics
- Conditional list comprehensions
- Nested list comprehensions
- Dictionary comprehensions
- Set comprehensions
- Generator expressions
- Performance comparison with loops

#### [typeAnnotations.py](typeAnnotations.py)
Type hints and static type checking:
- Basic type annotations (int, str, bool)
- Collection types (List, Dict, Tuple, Set)
- Optional and Union types
- Callable types
- TypedDict for structured dictionaries
- Generic types
- Literal types
- Type checking with get_type_hints()
- Modern Python 3.10+ syntax

---

### 🏗️ Object-Oriented Programming

#### [classesAndObjects.py](classesAndObjects.py)
Object-oriented programming fundamentals:
- Class definition and instantiation
- __init__ method (constructor)
- Instance variables and methods
- Class variables and class methods
- Static methods
- Inheritance and super()
- Method overriding
- Properties (@property, @setter, @deleter)
- Polymorphism and duck typing
- Composition
- Special methods (__str__, __repr__, __len__, etc.)

---

### 🔢 Special Concepts

#### [enums.py](enums.py)
Enumeration types:
- Basic Enum class
- IntEnum for integer enums
- auto() for automatic values
- Flag for bitwise flags
- IntFlag for integer flags
- Enum methods and properties
- Comparison and membership tests

#### [exceptions.py](exceptions.py)
Exception handling and error management:
- try/except blocks
- except with specific exception types
- else block (runs if no exception)
- finally block (always runs)
- raise statement for custom exceptions
- Custom exception classes
- Exception hierarchy
- Context managers (with statement)
- Common built-in exceptions
- Exception chaining
- assert statement

#### [builtInFunctions.py](builtInFunctions.py)
Comprehensive guide to built-in functions:
- I/O functions (print, input)
- Type functions (type, isinstance, issubclass)
- Sequence functions (len, sorted, reversed, enumerate, zip)
- Functional programming (map, filter, all, any, sum, min, max)
- Object functions (id, hash, dir, vars, getattr, setattr, hasattr)
- Other utilities (range, slice, abs, round, divmod, pow)

#### [sortingLists.py](sortingLists.py)
Sorting techniques and custom keys:
- sorted() function
- list.sort() method
- key parameter with lambda functions
- Multiple sort criteria
- Reverse sorting
- Sorting dictionaries
- Sorting custom objects
- Sort stability

---

### 🎯 Additional Concepts

#### [additionalConcepts.py](additionalConcepts.py)
Comprehensive collection of important topics:
- Docstrings and documentation
- User input with input()
- Polymorphism with inheritance
- Operator overloading (__add__, __sub__, __mul__, __eq__, etc.)
- Context managers (__enter__, __exit__)
- Variable scope review
- Break and continue statements
- Command line arguments (sys.argv)
- Modules and imports
- Package management (pip)
- Advanced sorting techniques
- Advanced slicing patterns

---

## 🚀 How to Use This Repository

### Run Individual Files
Each file can be executed independently:
```bash
python stringMethods.py
python lists.py
python classesAndObjects.py
python decorators.py
```

### Learning Path
Start with the basics and progress to advanced topics:
1. **Basics**: variables.py → dataTypes.py → operators.py
2. **Strings**: stringMethods.py → escapingCharacters.py → stringSlicing.py
3. **Collections**: lists.py → tuples.py → dictionaries.py → sets.py
4. **Control Flow**: controlStatements.py → loops.py
5. **Functions**: functions.py → lambdaFunctions.py → recursion.py → decorators.py
6. **OOP**: classesAndObjects.py → additionalConcepts.py
7. **Advanced**: exceptions.py → listComprehension.py → typeAnnotations.py

### Understanding the Code
- Each file includes multiple examples
- Comments explain key concepts
- Summary sections at the end of each file
- Real-world use cases demonstrated
- Best practices highlighted

---

## 📝 Features

✅ **27 Comprehensive Files** - Covering all Python core concepts  
✅ **Executable Code** - Every example is ready to run  
✅ **No External Dependencies** - Uses only Python standard library  
✅ **Well-Documented** - Comments and docstrings throughout  
✅ **Practical Examples** - Real-world use cases for each concept  
✅ **Progressive Complexity** - Start simple, advance gradually  
✅ **Independent Files** - Learn any topic in any order  

---

## 📊 Quick Reference

| Concept | File |
|---------|------|
| String methods | stringMethods.py |
| Lists & operations | lists.py |
| Dictionaries | dictionaries.py |
| Functions | functions.py |
| Classes & OOP | classesAndObjects.py |
| Exceptions | exceptions.py |
| Type hints | typeAnnotations.py |
| Recursion | recursion.py |
| Decorators | decorators.py |
| List comprehensions | listComprehension.py |

---

## 🎓 Learning Goals

By studying these files, you will:
- ✅ Master Python fundamentals
- ✅ Understand data types and structures
- ✅ Write efficient functions
- ✅ Use object-oriented programming
- ✅ Handle exceptions properly
- ✅ Write type-annotated code
- ✅ Apply functional programming concepts
- ✅ Use decorators effectively
- ✅ Understand scope and closures
- ✅ Build production-ready Python code

---

## 💡 Tips

- Each file is self-contained and can be studied independently
- Run each file to see output and understand concepts
- Modify examples to experiment and learn
- Try creating your own variations
- Use these files as reference material during projects

---

**Happy Learning! 🐍**
