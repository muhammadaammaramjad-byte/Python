# ==========================================================
# PYTHON DICTIONARIES: TASKS 6–10
# Level: Beginner to Intermediate
# Topics: Updating, Aggregation, Iteration, Validation, Types
# ==========================================================


# ----------------------------------------------------------
# TASK 6: UPDATE EXISTING VALUES
# Topic: Key uniqueness + assignment
# ----------------------------------------------------------

print("=" * 55)
print("TASK 6: UPDATE PRODUCT")
print("=" * 55)

product = {
    "name": "Laptop",
    "price": 85000,
    "stock": 10
}

# STEP 1: Inspect the original dictionary.

print("Original product:", product)

# STEP 2: Update the existing price.

product["price"] = 90000

# STEP 3: Update the existing stock.

product["stock"] = 15

# STEP 4: Add a new key-value pair.

product["brand"] = "Dell"

# STEP 5: Print the updated dictionary.

print("Updated product:", product)

# STEP 6: Count dictionary entries.

print("Dictionary length:", len(product))


# INTERNAL PYTHON LOGIC:
#
# product["price"] = 90000
#
# Python searches for the key "price".
# It already exists.
# Therefore, Python replaces 85000 with 90000.
#
# product["stock"] = 15
#
# Existing key -> Update.
#
# product["brand"] = "Dell"
#
# Missing key -> Add.
#
# IMPORTANT:
# Dictionary keys are unique.
# Assigning a value to an existing key does not create
# a second copy of that key.
#
# len(product) counts top-level key-value pairs.


# EXPECTED OUTPUT:
#
# Original product:
# {'name': 'Laptop', 'price': 85000, 'stock': 10}
#
# Updated product:
# {'name': 'Laptop', 'price': 90000, 'stock': 15, 'brand': 'Dell'}
#
# Dictionary length: 4


# ----------------------------------------------------------
# TASK 7: COUNT DICTIONARY VALUES
# Topic: keys() + values() + sum() + len()
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("TASK 7: STUDENT MARKS ANALYSIS")
print("=" * 55)

marks = {
    "Ali": 85,
    "Sara": 92,
    "Ahmed": 78,
    "Ayesha": 95
}

# STEP 1: Print all student names.

print("Student names:", list(marks.keys()))

# STEP 2: Print all marks.

print("Student marks:", list(marks.values()))

# STEP 3: Count students.

total_students = len(marks)

print("Total students:", total_students)

# STEP 4: Calculate total marks.

total_marks = sum(marks.values())

print("Total marks:", total_marks)

# STEP 5: Calculate average marks.

average_marks = total_marks / total_students

print("Average marks:", average_marks)


# INTERNAL PYTHON LOGIC:
#
# marks.keys()
#
# Returns a dictionary view containing keys.
#
# marks.values()
#
# Returns a dictionary view containing values.
#
# list() converts the view into a list for display.
#
# sum(marks.values())
#
# Python adds:
# 85 + 92 + 78 + 95 = 350
#
# len(marks)
#
# Counts four students.
#
# Average:
# Total marks / Number of students
#
# 350 / 4 = 87.5
#
# IMPORTANT:
# len(marks) and len(marks.values()) both return 4 here.
# But len(marks) is simpler when counting dictionary entries.


# EXPECTED OUTPUT:
#
# Student names: ['Ali', 'Sara', 'Ahmed', 'Ayesha']
# Student marks: [85, 92, 78, 95]
# Total students: 4
# Total marks: 350
# Average marks: 87.5


# ----------------------------------------------------------
# TASK 8: WORK WITH DICTIONARY ITEMS
# Topic: items() + unpacking + sum()
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("TASK 8: PRODUCT PRICE ANALYSIS")
print("=" * 55)

prices = {
    "Laptop": 85000,
    "Mouse": 1500,
    "Keyboard": 3000
}

# STEP 1: Loop through all key-value pairs.

for product_name, price in prices.items():
    print("Product:", product_name, "| Price:", price)

# STEP 2: Calculate the total price.

total_price = sum(prices.values())

print("Total product price:", total_price)


# INTERNAL PYTHON LOGIC:
#
# prices.items() produces key-value pairs.
#
# First iteration:
# product_name = "Laptop"
# price = 85000
#
# Second iteration:
# product_name = "Mouse"
# price = 1500
#
# Third iteration:
# product_name = "Keyboard"
# price = 3000
#
# This is called tuple unpacking.
#
# Each item is effectively a pair:
# ("Laptop", 85000)
#
# Python assigns:
# product_name = "Laptop"
# price = 85000
#
# Total:
# 85000 + 1500 + 3000 = 89500


# EXPECTED OUTPUT:
#
# Product: Laptop | Price: 85000
# Product: Mouse | Price: 1500
# Product: Keyboard | Price: 3000
# Total product price: 89500


# ----------------------------------------------------------
# EXTRA: UNDERSTANDING YOUR zip(*prices.items()) CODE
# ----------------------------------------------------------

print("\nZIP UNPACKING EXAMPLE")

product_names, product_values = zip(*prices.items())

print("Names:", product_names)
print("Prices:", product_values)
print("Total:", sum(product_values))


# INTERNAL PYTHON LOGIC:
#
# prices.items() gives:
#
# (
#     ("Laptop", 85000),
#     ("Mouse", 1500),
#     ("Keyboard", 3000)
# )
#
# The * operator unpacks the outer collection.
#
# zip(*prices.items()) effectively pairs:
#
# ("Laptop", "Mouse", "Keyboard")
# (85000, 1500, 3000)
#
# The assignment:
#
# product_names, product_values = ...
#
# Unpacks the two resulting tuples.
#
# IMPORTANT:
# This is valid Python, but it is unnecessary for this task.
# A normal .items() loop is clearer when processing records.


# EXPECTED OUTPUT:
#
# Names: ('Laptop', 'Mouse', 'Keyboard')
# Prices: (85000, 1500, 3000)
# Total: 89500


# ----------------------------------------------------------
# TASK 9: VALIDATE STUDENT RECORDS
# Topic: Membership + get()
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("TASK 9: STUDENT RECORD VALIDATION")
print("=" * 55)

student = {
    "name": "Usman",
    "age": 20,
    "course": "Python"
}

# STEP 1: Check whether the name key exists.

name_exists = "name" in student

# STEP 2: Check whether the email key exists.

email_exists = "email" in student

# STEP 3: Safely retrieve email.

email = student.get("email", "Not Provided")

# STEP 4: Safely retrieve age.

age = student.get("age", 0)

# STEP 5: Print validation report.

print("Name key exists:", name_exists)
print("Email key exists:", email_exists)
print("Email:", email)
print("Age:", age)

# STEP 6: Print a clear validation message.

if email_exists:
    print("Email status: Provided")
else:
    print("Email status: Missing")


# INTERNAL PYTHON LOGIC:
#
# "name" in student
#
# Python checks whether "name" is a dictionary key.
# Result: True.
#
# "email" in student
#
# Python checks whether "email" exists.
# Result: False.
#
# student.get("email", "Not Provided")
#
# Python searches for email.
# It cannot find it.
# It returns "Not Provided".
#
# IMPORTANT:
# get() does not automatically add a missing key.
# It only retrieves a value or returns a default.
#
# If you actually want to add email:
#
# student["email"] = "Not Provided"
#
# That changes the dictionary.


# EXPECTED OUTPUT:
#
# Name key exists: True
# Email key exists: False
# Email: Not Provided
# Age: 20
# Email status: Missing


# ----------------------------------------------------------
# TASK 10: ANALYZE DICTIONARY STRUCTURE
# Topic: keys + values + items + types
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("TASK 10: DICTIONARY STRUCTURE ANALYSIS")
print("=" * 55)

record = {
    "student": "Bilal",
    "age": 21,
    "skills": ["Python", "SQL"],
    "active": True
}

# STEP 1: Print all keys.

print("Keys:", list(record.keys()))

# STEP 2: Print all values.

print("Values:", list(record.values()))

# STEP 3: Print all key-value pairs.

print("\nKey-value pairs:")

for key, value in record.items():
    print(key, ":", value)

# STEP 4: Print the type of every value.

print("\nValue data types:")

for key, value in record.items():
    print(key, "->", type(value))

# STEP 5: Check whether SQL exists inside skills.

sql_exists = "SQL" in record["skills"]

print("\nSQL skill exists:", sql_exists)


# INTERNAL PYTHON LOGIC:
#
# record.keys()
#
# Returns:
# student, age, skills, active
#
# record.values()
#
# Returns:
# "Bilal", 21, ["Python", "SQL"], True
#
# record.items()
#
# Returns each key-value pair.
#
# type(value)
#
# Checks the data type of the current value.
#
# Expected types:
#
# "Bilal"             -> str
# 21                  -> int
# ["Python", "SQL"]   -> list
# True                -> bool
#
# NESTED ACCESS:
#
# record["skills"]
#
# Returns:
# ["Python", "SQL"]
#
# "SQL" in record["skills"]
#
# Python first retrieves the list.
# Then it checks whether "SQL" exists inside that list.
#
# IMPORTANT:
#
# "SQL" in record
#
# Checks dictionary keys.
# It does not search inside the nested list.
#
# "SQL" in record["skills"]
#
# Checks the list values.


# EXPECTED OUTPUT:
#
# Keys: ['student', 'age', 'skills', 'active']
#
# Values: ['Bilal', 21, ['Python', 'SQL'], True]
#
# Key-value pairs:
# student : Bilal
# age : 21
# skills : ['Python', 'SQL']
# active : True
#
# Value data types:
# student -> <class 'str'>
# age -> <class 'int'>
# skills -> <class 'list'>
# active -> <class 'bool'>
#
# SQL skill exists: True


# ==========================================================
# MISTAKES SECTION: YOUR REPL ERRORS
# REASONS + CORRECTED VERSIONS
# ==========================================================


# ----------------------------------------------------------
# MISTAKE 1: WRONG METHOD NAME
# ----------------------------------------------------------

# YOUR CODE:
#
# print(marks.keyss())

# ERROR:
# AttributeError: 'dict' object has no attribute 'keyss'

# WHY?
#
# The correct dictionary method is keys().
# Python method names must be spelled correctly.

# CORRECT:

print("\nCorrect keys:", list(marks.keys()))


# ----------------------------------------------------------
# MISTAKE 2: WRONG VARIABLE NAME
# ----------------------------------------------------------

# YOUR CODE:
#
# "name" in students

# ERROR:
# NameError: name 'students' is not defined

# WHY?
#
# Your dictionary variable is called student.
# Python cannot automatically guess that students means student.

# CORRECT:

print("Name exists:", "name" in student)


# ----------------------------------------------------------
# MISTAKE 3: ASSIGNING A DICTIONARY KEY TO A STRING
# ----------------------------------------------------------

# YOUR CODE:
#
# defa_val = "not provided"
# defa_val["email"] = "not provided"

# ERROR:
# TypeError: 'str' object does not support item assignment

# WHY?
#
# defa_val is a string.
# Strings are immutable.
# You cannot assign a dictionary-style key to a string.

# CORRECT METHOD 1: USE get()

defa_val = student.get("email", "Not Provided")

print("Email default:", defa_val)

# CORRECT METHOD 2: ADD A KEY TO THE DICTIONARY

student_with_email = student.copy()
student_with_email["email"] = "Not Provided"

print("Updated student:", student_with_email)

# DIFFERENCE:
#
# get() retrieves a value.
# Assignment adds or updates a dictionary entry.


# ----------------------------------------------------------
# MISTAKE 4: ASSIGNING TO A LIST LITERAL
# ----------------------------------------------------------

# YOUR CODE:
#
# ["email"] = "not provided"

# ERROR:
# SyntaxError: cannot assign to literal

# WHY?
#
# A literal is a value written directly in Python.
# ["email"] creates a list.
# You cannot assign a dictionary key to a list literal.

# CORRECT:

student["email"] = "Not Provided"

# This works because student is a dictionary.


# ----------------------------------------------------------
# MISTAKE 5: USING .items() ON .values()
# ----------------------------------------------------------

# YOUR CODE:
#
# record.values().items()

# ERROR:
# AttributeError: 'dict_values' object has no attribute 'items'

# WHY?
#
# record.values() returns a dictionary values view.
# That object does not have an items() method.
#
# .items() belongs to the dictionary itself.

# CORRECT:

for key, value in record.items():
    print(key, value)

# REMEMBER:
#
# record.keys()    -> Keys
# record.values()  -> Values
# record.items()   -> Key-value pairs


# ----------------------------------------------------------
# MISTAKE 6: CHECKING SQL IN THE WRONG PLACE
# ----------------------------------------------------------

# YOUR CODE:
#
# "SQL" in record

# RESULT:
# False

# WHY?
#
# The in operator checks dictionary keys by default.
# SQL is inside the nested skills list.
# It is not a top-level dictionary key.

# CORRECT:

print("SQL exists:", "SQL" in record["skills"])

# OUTPUT:
# SQL exists: True


# ----------------------------------------------------------
# MISTAKE 7: INCORRECT LOOP WITH UNPACKED TUPLES
# ----------------------------------------------------------

# YOUR CODE:
#
# for i, j in key, value.items():
#     print(i, j)

# ERROR:
# AttributeError: 'tuple' object has no attribute 'items'

# WHY?
#
# In your previous code:
#
# key, value = zip(*prices.items())
#
# key and value are tuples.
#
# Therefore, value.items() is invalid.
#
# You cannot use .items() on a tuple.
#
# CORRECT METHOD 1: LOOP THROUGH THE ORIGINAL DICTIONARY

for key, value in prices.items():
    print(key, value)

# CORRECT METHOD 2: LOOP THROUGH THE TWO TUPLES

for name, price in zip(product_names, product_values):
    print(name, price)

# Both approaches work.
# The first is simpler for dictionary iteration.


# ==========================================================
# MINI HINTS: HOW TO THINK IN PYTHON
# ==========================================================

# HINT 1: IDENTIFY THE OBJECT
#
# Ask: What type of object am I using?
#
# type(product)         -> dict
# type(marks.values())  -> dict_values
# type(product["price"])-> int
# type(record["skills"])-> list


# HINT 2: KNOW THE THREE DICTIONARY VIEWS
#
# data.keys()
#     Gives dictionary keys.
#
# data.values()
#     Gives dictionary values.
#
# data.items()
#     Gives key-value pairs.


# HINT 3: UNDERSTAND NESTED DATA
#
# record["skills"]
#
# First level: Access the dictionary key.
#
# "SQL" in record["skills"]
#
# Second level: Search inside the retrieved list.


# HINT 4: UNDERSTAND VARIABLE ASSIGNMENT
#
# total = sum(marks.values())
#
# Python:
# 1. Evaluates sum(marks.values()).
# 2. Calculates 350.
# 3. Assigns 350 to total.
#
# Assignment stores a result in a variable.


# HINT 5: UNDERSTAND THE REPL
#
# >>> means Python is ready for a new command.
# ... means Python expects more code in the current block.
#
# After writing:
#
# for key, value in record.items():
#
# The next line must be indented.
#
# Press Enter on an empty continuation line to finish
# a multiline block in the Python interactive shell.


# HINT 6: UNDERSTAND OUTPUT TYPES
#
# print(marks.keys())
#
# Shows a dict_keys view.
#
# print(list(marks.keys()))
#
# Shows a normal list.
#
# Both contain the same keys, but they are different types.


# HINT 7: DEBUG BEFORE CHANGING CODE
#
# When something goes wrong, inspect:
#
# print(type(variable))
# print(variable)
# print(variable.keys())
# print(variable.values())
#
# Do not change multiple things at once.
# Test the smallest expression that caused the error.


# ==========================================================
# BEST WAY ADVICE
# ==========================================================

# 1. Use meaningful variable names.
#    Example: total_marks instead of okay.
#
# 2. Use .items() when you need both keys and values.
#
# 3. Use .values() when calculating totals and averages.
#
# 4. Use .get() when a key may be missing.
#
# 5. Use nested indexing when accessing nested data.
#
# 6. Check data types before using unfamiliar methods.
#
# 7. Predict the output before executing the code.
#
# 8. Read the error message before rewriting your program.


# ==========================================================
# ONE PROFESSIONAL TESTING TASK
# ==========================================================

# TASK: INVENTORY DATA ANALYZER
#
# Dataset:

inventory = {
    "Laptop": {
        "price": 85000,
        "stock": 5,
        "brand": "Dell"
    },
    "Mouse": {
        "price": 1500,
        "stock": 20,
        "brand": "Logitech"
    },
    "Keyboard": {
        "price": 3000,
        "stock": 10,
        "brand": "HP"
    }
}

# REQUIREMENTS:
#
# 1. Print all product names using keys().
#
# 2. Loop through inventory using items().
#
# 3. Print each product's:
#    - Name
#    - Price
#    - Stock
#    - Brand
#
# 4. Calculate the total number of stock units.
#
# 5. Calculate the total inventory value.
#    Formula: price * stock for each product.
#
# 6. Check whether "Laptop" exists.
#
# 7. Check whether "Samsung" exists as a brand.
#
# 8. Safely retrieve the brand of "Tablet".
#    Default: "Not Available".
#
# 9. Update Mouse stock from 20 to 25.
#
# 10. Add a new product:
#     Monitor:
#         price = 25000
#         stock = 4
#         brand = Samsung
#
# 11. Count the total number of products.
#
# 12. Create a copy of the inventory dictionary.
#
# THINKING HINTS:
#
# - How do you access a dictionary inside another dictionary?
# - How do you loop through nested dictionaries?
# - How do you multiply price by stock?
# - How do you accumulate a total using a variable?
# - How do you check a brand inside nested values?
# - Why should you understand shallow copying here?
#
# Work through the requirements one at a time.
# Print intermediate outputs to verify your calculations.
#
# ==========================================================
# END OF PRACTICE
# ==========================================================