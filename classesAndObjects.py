# CLASSES AND OBJECTS

print("=" * 60)
print("PYTHON CLASSES AND OBJECTS")
print("=" * 60)

# Basic Class
print("\n--- Basic Class ---")
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        print(f"{self.name} says: Woof!")

dog1 = Dog("Buddy", 3)
dog1.bark()
print(f"Name: {dog1.name}, Age: {dog1.age}")

# Class with attributes and methods
print("\n--- Attributes and Methods ---")
class Person:
    species = "Homo sapiens"  # Class attribute
    
    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age
    
    def greet(self):
        return f"Hello, I'm {self.name} and I'm {self.age} years old"
    
    def birthday(self):
        self.age += 1
        return f"Happy birthday! Now {self.age} years old"

person1 = Person("Alice", 25)
print(person1.greet())
print(person1.birthday())
print(f"Species: {Person.species}")

# Constructor (__init__)
print("\n--- Constructor ---")
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def __str__(self):
        return f"{self.year} {self.brand} {self.model}"

car = Car("Toyota", "Camry", 2020)
print(f"Car: {car}")

# Instance vs Class attributes
print("\n--- Instance vs Class Attributes ---")
class Circle:
    pi = 3.14159  # Class attribute
    
    def __init__(self, radius):
        self.radius = radius  # Instance attribute
    
    def area(self):
        return Circle.pi * self.radius ** 2

circle1 = Circle(5)
circle2 = Circle(3)

print(f"Circle 1 radius: {circle1.radius}, area: {circle1.area():.2f}")
print(f"Circle 2 radius: {circle2.radius}, area: {circle2.area():.2f}")

# Methods
print("\n--- Methods ---")
class Calculator:
    def __init__(self, value):
        self.value = value
    
    def add(self, x):
        self.value += x
        return self.value
    
    def subtract(self, x):
        self.value -= x
        return self.value
    
    def multiply(self, x):
        self.value *= x
        return self.value

calc = Calculator(10)
print(f"Initial value: {calc.value}")
print(f"After add(5): {calc.add(5)}")
print(f"After subtract(3): {calc.subtract(3)}")
print(f"After multiply(2): {calc.multiply(2)}")

# Inheritance
print("\n--- Inheritance ---")
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says: Meow!"

class Bird(Animal):
    def speak(self):
        return f"{self.name} says: Tweet!"

cat = Cat("Whiskers")
bird = Bird("Tweety")

print(cat.speak())
print(bird.speak())

# super() method
print("\n--- super() Method ---")
class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def info(self):
        return f"Brand: {self.brand}"

class Bike(Vehicle):
    def __init__(self, brand, speed):
        super().__init__(brand)
        self.speed = speed
    
    def info(self):
        return super().info() + f", Speed: {self.speed} km/h"

bike = Bike("Harley", 180)
print(bike.info())

# Private and Protected attributes
print("\n--- Private and Protected Attributes ---")
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Private attribute
    
    def deposit(self, amount):
        self.__balance += amount
        return self.__balance
    
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            return self.__balance
        return "Insufficient funds"
    
    def get_balance(self):
        return self.__balance

account = BankAccount(1000)
print(f"Initial balance: {account.get_balance()}")
print(f"After deposit(500): {account.deposit(500)}")
print(f"After withdraw(200): {account.withdraw(200)}")

# Class methods
print("\n--- Class Methods ---")
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius
    
    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        celsius = (fahrenheit - 32) * 5 / 9
        return cls(celsius)
    
    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

temp1 = Temperature(25)
print(f"Temperature: {temp1.celsius}°C = {temp1.to_fahrenheit():.1f}°F")

temp2 = Temperature.from_fahrenheit(77)
print(f"Temperature: {temp2.celsius:.1f}°C = {temp2.to_fahrenheit():.1f}°F")

# Static methods
print("\n--- Static Methods ---")
class MathOps:
    @staticmethod
    def add(a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b

print(f"add(5, 3) = {MathOps.add(5, 3)}")
print(f"multiply(4, 2) = {MathOps.multiply(4, 2)}")

# Properties
print("\n--- Properties ---")
class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height
    
    @property
    def width(self):
        return self._width
    
    @width.setter
    def width(self, value):
        self._width = value
    
    @property
    def area(self):
        return self._width * self._height

rect = Rectangle(5, 3)
print(f"Width: {rect.width}, Area: {rect.area}")
rect.width = 7
print(f"Width: {rect.width}, Area: {rect.area}")

# __str__ and __repr__
print("\n--- __str__ and __repr__ ---")
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def __str__(self):
        return f"{self.title} by {self.author}"
    
    def __repr__(self):
        return f"Book('{self.title}', '{self.author}')"

book = Book("1984", "George Orwell")
print(f"str: {str(book)}")
print(f"repr: {repr(book)}")

# Polymorphism
print("\n--- Polymorphism ---")
class Shape:
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side ** 2

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2

shapes = [Square(5), Circle(3)]
for shape in shapes:
    print(f"Area: {shape.area():.2f}")

# Composition
print("\n--- Composition ---")
class Engine:
    def __init__(self, power):
        self.power = power
    
    def start(self):
        return "Engine started"

class Truck:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine
    
    def info(self):
        return f"{self.brand} with {self.engine.power}HP engine"

engine = Engine(500)
truck = Truck("Volvo", engine)
print(truck.info())
print(truck.engine.start())

print("\n" + "=" * 60)
print("CLASS SUMMARY")
print("=" * 60)
print("""
CONCEPT           | DESCRIPTION
------------------|--------------------------------------------
class             | Define a class
def __init__      | Constructor/initializer
self              | Reference to instance
instance          | Object created from class
attribute         | Variable in class/instance
method            | Function in class
inheritance       | Class inheriting from another
super()           | Call parent class method
@classmethod      | Method acting on class, not instance
@staticmethod     | Method not using self
@property         | Getter for attribute
polymorphism      | Different classes, same interface
composition       | Class containing other classes
encapsulation     | Bundling data and methods
""")
