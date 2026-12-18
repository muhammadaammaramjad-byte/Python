
# ============================================================
# PYTHON OOP — CLASSES, OBJECTS, ATTRIBUTES & METHODS
# ============================================================
#
# TOPICS:
# 1. Class
# 2. Object / Instance
# 3. Class Attributes
# 4. Instance Attributes
# 5. Methods
# 6. self
# 7. __init__()
# 8. Multiple Objects
# 9. Class vs Instance Attributes
# 10. Composition (Property and Man)
#
# ============================================================


# ============================================================
# 1. YOUR POLISHED VERSION — BASIC CLASS
# ============================================================

class Man:

    # CLASS ATTRIBUTES
    name = "NNoctyra"
    field = "Data Scientist"
    age = 25

    # INSTANCE METHOD
    def info(self):
        print(
            f"{self.name} is a {self.field}. "
            f"{self.age} years old."
        )


# CREATE OBJECTS
a = Man()
b = Man()
c = Man()


# MODIFY OBJECT ATTRIBUTES
b.name = "Aammar"
b.field = "Data Scientist"
b.age = 19

c.name = "Aammar Tufail"
c.field = "Data Scientist"
c.age = 35


# CALL METHODS
a.info()
b.info()
c.info()


# OUTPUT:
#
# NNoctyra is a Data Scientist. 25 years old.
# Aammar is a Data Scientist. 19 years old.
# Aammar Tufail is a Data Scientist. 35 years old.


# ============================================================
# 2. YOUR MISTAKES — EXPLAINED AND CORRECTED
# ============================================================


# MISTAKE 1: CLASS NAMING
# ------------------------------------------------------------

# YOUR CODE:
#
# class man:

# PROBLEM:
# Python allows lowercase class names.
# However, the recommended convention is PascalCase.

# BETTER:
#
# class Man:
#     pass

# Convention:
# ClassName
# function_name
# variable_name


# MISTAKE 2: INCORRECT INDENTATION
# ------------------------------------------------------------

# YOUR CODE:
#
# class man:
#     def info(self):
#         print("Hello")
#      class property:
#
# PROBLEM:
# You cannot place a new class declaration
# at an unexpected indentation level.

# CORRECT:
#
# class Man:
#     def info(self):
#         print("Hello")
#
#
# class Property:
#     pass

# Property is a separate class.


# MISTAKE 3: MISSING VALUE
# ------------------------------------------------------------

# YOUR CODE:
#
# buy_price =

# PROBLEM:
# Every assignment requires a value.

# CORRECT:
#
# buy_price = 0

# OR:
#
# buy_price = None

# Use None when a value has not been provided yet.


# MISTAKE 4: INCORRECT AGE DESCRIPTION
# ------------------------------------------------------------

# YOUR CODE:
#
# print(f"{self.name} is a {self.field}. "
#       f"{self.age} year old man.")

# BETTER:
#
# print(f"{self.name} is a {self.field}. "
#       f"{self.age} years old.")

# This is a clearer sentence.


# MISTAKE 5: CONFUSING CLASS AND OBJECT
# ------------------------------------------------------------

# YOUR CODE:
#
# a = Man()
# b = Man()
# c = Man()

# EXPLANATION:
#
# Man = Class (blueprint)
#
# a = First object
# b = Second object
# c = Third object
#
# All three objects are created from the same class.
# Each object can have its own instance attributes.


# ============================================================
# 3. UNDERSTAND CLASS ATTRIBUTES
# ============================================================

class Student:

    # CLASS ATTRIBUTES
    name = "John"
    age = 20
    course = "Python"


# CREATE OBJECTS
student1 = Student()
student2 = Student()

# ACCESS CLASS ATTRIBUTES
print(student1.name)
print(student2.name)

# OUTPUT:
#
# John
# John

# Both objects can access the class attributes.


# ============================================================
# 4. INSTANCE ATTRIBUTES
# ============================================================

class Student:

    name = "John"
    age = 20

    def info(self):
        print(self.name, self.age)


student1 = Student()
student2 = Student()

# CREATE / MODIFY INSTANCE ATTRIBUTES
student1.name = "Aammar"
student1.age = 19

student2.name = "Ali"
student2.age = 22

student1.info()
student2.info()

# OUTPUT:
#
# Aammar 19
# Ali 22

# IMPORTANT:
#
# student1.name creates an instance attribute.
# It does not change Student.name.
#
# The original class attribute remains "John".


# ============================================================
# 5. UNDERSTAND self
# ============================================================

class Man:

    name = "NNoctyra"

    def info(self):
        print(self.name)


a = Man()

a.info()

# OUTPUT:
# NNoctyra


# WHAT DOES self MEAN?
#
# self refers to the current object.
#
# When you write:
#
# a.info()
#
# Python internally behaves approximately like:
#
# Man.info(a)
#
# Therefore:
# self = a
#
# When you write:
#
# b.info()
#
# self = b


# ============================================================
# 6. BEST WAY — USING __init__()
# ============================================================

# Instead of creating objects and changing attributes
# separately, use a constructor.

class Man:

    def __init__(self, name, field, age):

        # INSTANCE ATTRIBUTES
        self.name = name
        self.field = field
        self.age = age

    def info(self):

        print(
            f"{self.name} is a {self.field}. "
            f"{self.age} years old."
        )


# CREATE OBJECTS WITH DIFFERENT VALUES

a = Man("NNoctyra", "Data Scientist", 25)

b = Man("Aammar", "Data Scientist", 19)

c = Man("Aammar Tufail", "Data Scientist", 35)


# CALL METHODS

a.info()
b.info()
c.info()


# OUTPUT:
#
# NNoctyra is a Data Scientist. 25 years old.
# Aammar is a Data Scientist. 19 years old.
# Aammar Tufail is a Data Scientist. 35 years old.


# ============================================================
# 7. YOUR PROPERTY CLASS — POLISHED VERSION
# ============================================================

class Property:

    def __init__(
        self,
        place_name,
        square_footage,
        buy_price,
        yearly_tax
    ):

        self.place_name = place_name
        self.square_footage = square_footage
        self.buy_price = buy_price
        self.yearly_tax = yearly_tax

    def info(self):

        print(f"Property: {self.place_name}")
        print(f"Area: {self.square_footage} sq ft")
        print(f"Buy Price: {self.buy_price}")
        print(f"Yearly Tax: {self.yearly_tax}")


# CREATE A PROPERTY OBJECT

house = Property(
    "Hasilpur House",
    2000,
    5000000,
    25000
)

house.info()


# OUTPUT:
#
# Property: Hasilpur House
# Area: 2000 sq ft
# Buy Price: 5000000
# Yearly Tax: 25000


# ============================================================
# 8. CONNECT TWO CLASSES — COMPOSITION
# ============================================================

class Property:

    def __init__(self, place_name, buy_price):

        self.place_name = place_name
        self.buy_price = buy_price


class Man:

    def __init__(self, name, field, age, property):

        self.name = name
        self.field = field
        self.age = age
        self.property = property

    def info(self):

        print(f"Name: {self.name}")
        print(f"Field: {self.field}")
        print(f"Age: {self.age}")

        print(f"Property: {self.property.place_name}")
        print(f"Price: {self.property.buy_price}")


# CREATE PROPERTY OBJECT
house = Property("Hasilpur", 5000000)

# CREATE MAN OBJECT AND ASSOCIATE PROPERTY
person = Man(
    "Aammar",
    "Data Scientist",
    19,
    house
)

person.info()


# OUTPUT:
#
# Name: Aammar
# Field: Data Scientist
# Age: 19
# Property: Hasilpur
# Price: 5000000


# EXPLANATION:
#
# Property is one class.
# Man is another class.
#
# The Man object contains a reference to a Property object.
#
# This relationship is called COMPOSITION / HAS-A relationship.


# ============================================================
# 9. CLASS ATTRIBUTES VS INSTANCE ATTRIBUTES
# ============================================================

class Example:

    # CLASS ATTRIBUTE
    category = "Technology"

    def __init__(self, name):

        # INSTANCE ATTRIBUTE
        self.name = name


a = Example("Python")
b = Example("Data Science")


print(a.category)
print(b.category)

print(a.name)
print(b.name)


# OUTPUT:
#
# Technology
# Technology
# Python
# Data Science


# DIFFERENCE:
#
# CLASS ATTRIBUTE:
# Shared class-level value.
#
# INSTANCE ATTRIBUTE:
# Belongs to an individual object.


# ============================================================
# 10. BEST WAY ADVICE
# ============================================================

# 1. Use PascalCase for class names.
#
# 2. Use lowercase_with_underscores for attributes.
#
# 3. Use __init__() to initialize object attributes.
#
# 4. Use self to access the current object's attributes.
#
# 5. Use instance attributes for individual object data.
#
# 6. Use class attributes for shared class-level data.
#
# 7. Keep separate classes for separate responsibilities.
#
# 8. Use composition when one object contains another object.
#
# 9. Do not use mutable class attributes carelessly.
#    Example: items = [] inside a class is shared by instances.
#
# 10. Start with simple classes before learning inheritance.


# ============================================================
# 11. YOUR NEXT PRACTICE TASK
# ============================================================

# TASK: CREATE A DATA SCIENTIST CLASS
#
# Requirements:
#
# 1. Create a class named DataScientist.
#
# 2. Use __init__().
#
# 3. Add these instance attributes:
#       name
#       age
#       programming_language
#       experience
#
# 4. Create a method named info().
#
# 5. Print all attributes using self.
#
# 6. Create three different objects.
#
# EXPECTED OUTPUT:
#
# Name: Aammar
# Age: 19
# Language: Python
# Experience: Beginner
#
# Name: Ali
# Age: 22
# Language: R
# Experience: Intermediate
#
# Name: John
# Age: 25
# Language: SQL
# Experience: Advanced
#
# BONUS:
#
# Create another class named Project.
#
# Add:
# project_name
# technology
# status
#
# Connect a Project object to a DataScientist object
# using composition.
#
# ============================================================
# END OF LESSON
# ============================================================
