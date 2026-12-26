# ==========================================================
# PYTHON DICTIONARIES: FIVE IMPORTANT PRACTICE TASKS
# Level: Beginner to Intermediate
# Topics: Creation, zip, dict, access, membership, hashability
# ==========================================================


# ----------------------------------------------------------
# TASK 1: CREATE A STUDENT DICTIONARY
# Topic: Dictionary creation
# ----------------------------------------------------------

print("=" * 55)
print("TASK 1: CREATE A STUDENT DICTIONARY")
print("=" * 55)

# STEP 1: Create an empty dictionary.

student = {}

# STEP 2: Add the student's name.

student["name"] = "Ali"

# STEP 3: Add the student's age.

student["age"] = 20

# STEP 4: Add the student's course.

student["course"] = "Python"

# STEP 5: Print the complete dictionary.

print("Student:", student)

# STEP 6: Check its data type.

print("Data type:", type(student))

# STEP 7: Count dictionary entries.

print("Dictionary length:", len(student))


# INTERNAL PYTHON LOGIC:
#
# student = {}
#
# Python creates an empty dictionary object.
#
# student["name"] = "Ali"
#
# Python checks whether "name" exists.
# It does not, so Python creates a new key-value pair.
#
# The same process happens for age and course.
#
# FINAL STRUCTURE:
#
# {
#     "name": "Ali",
#     "age": 20,
#     "course": "Python"
# }
#
# IMPORTANT:
# {} creates an empty dictionary.
# [] creates an empty list.
#
# Dictionary assignment:
# dictionary[key] = value
#
# len() counts the number of key-value pairs.


# EXPECTED OUTPUT:
#
# =======================================================
# TASK 1: CREATE A STUDENT DICTIONARY
# =======================================================
# Student: {'name': 'Ali', 'age': 20, 'course': 'Python'}
# Data type: <class 'dict'>
# Dictionary length: 3


# ----------------------------------------------------------
# TASK 2: CREATE DICTIONARIES USING dict() AND zip()
# Topic: Dictionary construction
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("TASK 2: DICTIONARY CREATION METHODS")
print("=" * 55)

# PROVIDED DATA:

keys = ["name", "age", "city"]
values = ["Sara", 21, "Hasilpur"]

# METHOD 1: Using dict() with key-value pairs.

dictionary_one = dict(
    name="Sara",
    age=21,
    city="Hasilpur"
)

# METHOD 2: Using zip() and dict().

dictionary_two = dict(zip(keys, values))

# Print both dictionaries.

print("Dictionary one:", dictionary_one)
print("Dictionary two:", dictionary_two)

# Compare both dictionaries.

print("Are dictionaries equal?", dictionary_one == dictionary_two)


# INTERNAL PYTHON LOGIC:
#
# METHOD 1:
#
# dict(name="Sara", age=21, city="Hasilpur")
#
# Python creates three key-value pairs.
#
# METHOD 2:
#
# zip(keys, values)
#
# Python pairs items by position.
#
# Pair 1: ("name", "Sara")
# Pair 2: ("age", 21)
# Pair 3: ("city", "Hasilpur")
#
# dict() converts these pairs into a dictionary.
#
# METHOD 2 EXECUTION:
#
# dictionary_two = dict(zip(keys, values))
#
# 1. zip() matches corresponding positions.
# 2. dict() receives the paired values.
# 3. A dictionary is created.
#
# COMPARISON:
#
# dictionary_one == dictionary_two
#
# Python compares their key-value contents.
# Dictionary insertion order does not affect equality.
#
# If all keys and values match, the result is True.
#
# IMPORTANT:
# zip() stops when the shortest iterable ends.


# EXPECTED OUTPUT:
#
# Dictionary one: {'name': 'Sara', 'age': 21, 'city': 'Hasilpur'}
# Dictionary two: {'name': 'Sara', 'age': 21, 'city': 'Hasilpur'}
# Are dictionaries equal? True


# ----------------------------------------------------------
# TASK 3: SAFE VALUE ACCESS
# Topic: [] vs get()
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("TASK 3: SAFE VALUE ACCESS")
print("=" * 55)

employee = {
    "name": "Ahmed",
    "department": "IT",
    "salary": 45000
}

# REQUIREMENT 1:
# Access the employee's name using [].

employee_name = employee["name"]

# REQUIREMENT 2:
# Access salary using get().

employee_salary = employee.get("salary")

# REQUIREMENT 3:
# Access missing email using get().

employee_email = employee.get("email")

# REQUIREMENT 4:
# Return "Not Available" if email is missing.

safe_email = employee.get("email", "Not Available")

# REQUIREMENT 5:
# Print all results.

print("Employee name:", employee_name)
print("Employee salary:", employee_salary)
print("Email without default:", employee_email)
print("Email with default:", safe_email)


# INTERNAL PYTHON LOGIC:
#
# employee["name"]
#
# Python searches for "name".
# It finds the key and returns "Ahmed".
#
# employee.get("salary")
#
# Python searches for "salary".
# It finds the key and returns 45000.
#
# employee.get("email")
#
# Python searches for "email".
# It cannot find the key.
# The default return value is None.
#
# employee.get("email", "Not Available")
#
# The key is still missing.
# Python returns the supplied default value.
#
# IMPORTANT DIFFERENCE:
#
# employee["email"]
# Raises KeyError if the key is missing.
#
# employee.get("email")
# Returns None if the key is missing.
#
# employee.get("email", "Not Available")
# Returns your chosen default value.


# EXPECTED OUTPUT:
#
# Employee name: Ahmed
# Employee salary: 45000
# Email without default: None
# Email with default: Not Available


# ----------------------------------------------------------
# TASK 4: CHECK KEYS AND VALUES
# Topic: in + keys() + values()
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("TASK 4: CHECK KEYS AND VALUES")
print("=" * 55)

student = {
    "name": "Ayesha",
    "age": 22,
    "course": "Data Science",
    "city": "Multan"
}

# REQUIREMENT 1:
# Check whether "course" exists as a key.

course_exists = "course" in student.keys()

# REQUIREMENT 2:
# Check whether "marks" exists as a key.

marks_exists = "marks" in student.keys()

# REQUIREMENT 3:
# Check whether "Multan" exists in values.

multan_exists = "Multan" in student.values()

# REQUIREMENT 4:
# Check whether "Pakistan" exists in values.

pakistan_exists = "Pakistan" in student.values()

# REQUIREMENT 5:
# Print results.

print("Course key exists:", course_exists)
print("Marks key exists:", marks_exists)
print("Multan exists in values:", multan_exists)
print("Pakistan exists in values:", pakistan_exists)


# INTERNAL PYTHON LOGIC:
#
# "course" in student.keys()
#
# Python checks the dictionary keys.
# The key exists -> True.
#
# "marks" in student.keys()
#
# The key does not exist -> False.
#
# "Multan" in student.values()
#
# Python searches dictionary values.
# It finds Multan -> True.
#
# "Pakistan" in student.values()
#
# Pakistan is not present -> False.
#
# SHORTCUT:
#
# "course" in student
#
# This also checks dictionary keys.
#
# Therefore:
#
# "course" in student
#
# is equivalent to:
#
# "course" in student.keys()
#
# But:
#
# "Multan" in student
#
# checks keys, not values.


# EXPECTED OUTPUT:
#
# Course key exists: True
# Marks key exists: False
# Multan exists in values: True
# Pakistan exists in values: False


# ----------------------------------------------------------
# TASK 5: DICTIONARY KEY RULES
# Topic: Hashable and unhashable keys
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("TASK 5: DICTIONARY KEY RULES")
print("=" * 55)

# METHOD 1: STRING KEYS

string_dictionary = {
    "name": "Ali",
    "course": "Python"
}

# METHOD 2: INTEGER KEYS

integer_dictionary = {
    101: "Ali",
    102: "Sara",
    103: "Ahmed"
}

# METHOD 3: TUPLE KEYS

tuple_dictionary = {
    (1, 2): "First position",
    (3, 4): "Second position"
}

# METHOD 4: INVALID LIST KEY EXAMPLE

# invalid_dictionary = {
#     [1, 2]: "This will fail"
# }

# Print valid dictionaries.

print("String keys:", string_dictionary)
print("Integer keys:", integer_dictionary)
print("Tuple keys:", tuple_dictionary)

# Access values using different key types.

print("String key access:", string_dictionary["name"])
print("Integer key access:", integer_dictionary[101])
print("Tuple key access:", tuple_dictionary[(1, 2)])


# INTERNAL PYTHON LOGIC:
#
# DICTIONARY KEYS MUST BE HASHABLE.
#
# What does hashable mean?
#
# Python must be able to calculate a stable hash value
# for an object so it can use that object as a dictionary key.
#
# VALID EXAMPLES:
#
# "name"     -> String
# 101        -> Integer
# (1, 2)     -> Tuple containing integers
#
# INVALID EXAMPLES:
#
# [1, 2]                 -> List
# {"name": "Ali"}        -> Dictionary
# {1, 2, 3}              -> Set
#
# WHY IS A LIST INVALID?
#
# Lists are mutable.
# Their contents can change after creation.
# Therefore, lists are unhashable.
#
# A tuple is hashable only if all its elements are hashable.
#
# For example:
#
# (1, 2)       -> Hashable
# (1, [2, 3])  -> Unhashable
#
# Python raises TypeError when an unhashable object
# is used as a dictionary key.


# EXPECTED OUTPUT:
#
# String keys: {'name': 'Ali', 'course': 'Python'}
# Integer keys: {101: 'Ali', 102: 'Sara', 103: 'Ahmed'}
# Tuple keys: {(1, 2): 'First position', (3, 4): 'Second position'}
# String key access: Ali
# Integer key access: Ali
# Tuple key access: First position


# ==========================================================
# YOUR REPL MISTAKES: REASONS + CORRECTED CODE
# ==========================================================


# ----------------------------------------------------------
# MISTAKE 1: len() ON AN INTEGER
# ----------------------------------------------------------

# YOUR CODE:
#
# for key, value in zip(keys, values):
#     if len(key) == len(value):
#         print("okay")

# ERROR:
# TypeError: object of type 'int' has no len()

# WHY?
#
# Your zip() produces:
#
# ("name", "Sara")
# ("age", 21)
# ("city", "Hasilpur")
#
# First iteration:
# len("name") == len("Sara")
# 4 == 4 -> True
#
# Second iteration:
# len("age") == len(21)
#
# Python cannot calculate the length of integer 21.
#
# Integers do not have a length.
#
# CORRECT VERSION IF YOU WANT TO CHECK DATA TYPES:

for key, value in zip(keys, values):
    print(key, value, type(key), type(value))

# OUTPUT:
#
# name Sara <class 'str'> <class 'str'>
# age 21 <class 'str'> <class 'int'>
# city Hasilpur <class 'str'> <class 'str'>


# ----------------------------------------------------------
# MISTAKE 2: INCORRECT LOOP INDENTATION
# ----------------------------------------------------------

# YOUR CODE:
#
# for key, value in zip(keys, values):
# print(key, value)

# ERROR:
# IndentationError: expected an indented block

# WHY?
#
# Python uses indentation to identify which instructions
# belong inside a loop.
#
# CORRECT:

for key, value in zip(keys, values):
    print(key, value)

# OUTPUT:
#
# name Sara
# age 21
# city Hasilpur


# ----------------------------------------------------------
# MISTAKE 3: EMPTY SQUARE BRACKETS
# ----------------------------------------------------------

# YOUR CODE:
#
# employee[]

# ERROR:
# SyntaxError

# WHY?
#
# Square brackets need a key or index expression.
#
# CORRECT:

print(employee["name"])

# OUTPUT:
# Ahmed


# ----------------------------------------------------------
# MISTAKE 4: USING A SLICE ON A DICTIONARY
# ----------------------------------------------------------

# YOUR CODE:
#
# employee[:]

# ERROR:
# KeyError: slice(None, None, None)

# WHY?
#
# Slicing is commonly used with lists, tuples and strings.
# A dictionary expects a key inside square brackets.
#
# employee[:] tries to find a dictionary key representing
# that slice.
#
# CORRECT WAYS TO COPY A DICTIONARY:

employee_copy = employee.copy()

# Or:

employee_copy_two = dict(employee)

print(employee_copy)


# ----------------------------------------------------------
# MISTAKE 5: get() WITH SQUARE BRACKETS
# ----------------------------------------------------------

# YOUR CODE:
#
# employee.get["name"]

# ERROR:
# TypeError: 'builtin_function_or_method' object is not subscriptable

# WHY?
#
# get is a method.
# Parentheses () call a method.
# Square brackets [] access a dictionary key.
#
# Python interprets employee.get["name"] as trying to
# access an item from the method object itself.
#
# CORRECT:

print(employee.get("name"))

# OUTPUT:
# Ahmed


# ----------------------------------------------------------
# MISTAKE 6: DICTIONARY ADDITION USING +
# ----------------------------------------------------------

# YOUR CODE:
#
# a = {(1, 2): "value"}
# b = {"name": "prupa"}
# c = {"age": 10}
#
# data = a + b + c

# ERROR:
# TypeError: unsupported operand type(s) for +: 'dict' and 'dict'

# WHY?
#
# Dictionaries do not support + for combining dictionaries.
#
# CORRECT METHOD 1: UNPACKING

a = {(1, 2): "value"}
b = {"name": "prupa"}
c = {"age": 10}

combined_dictionary = {
    **a,
    **b,
    **c
}

print(combined_dictionary)

# OUTPUT:
# {(1, 2): 'value', 'name': 'prupa', 'age': 10}

# CORRECT METHOD 2: UPDATE

data = a.copy()

data.update(b)
data.update(c)

print(data)

# OUTPUT:
# {(1, 2): 'value', 'name': 'prupa', 'age': 10}

# IMPORTANT:
# If multiple dictionaries contain the same key,
# the later value replaces the earlier value.


# ----------------------------------------------------------
# MISTAKE 7: USING append() ON A DICTIONARY
# ----------------------------------------------------------

# YOUR CODE:
#
# d = a.append(b)

# ERROR:
# AttributeError: 'dict' object has no attribute 'append'

# WHY?
#
# append() belongs to lists.
# It adds an element to the end of a list.
#
# Dictionaries use keys and values.
#
# CORRECT:

a["new_key"] = "new_value"

print(a)

# OUTPUT:
# {(1, 2): 'value', 'new_key': 'new_value'}


# ----------------------------------------------------------
# MISTAKE 8: USING add() ON A DICTIONARY
# ----------------------------------------------------------

# YOUR CODE:
#
# d = a.add(b)

# ERROR:
# AttributeError: 'dict' object has no attribute 'add'

# WHY?
#
# add() is a set method.
# It adds an element to a set.
#
# Dictionaries do not use add() to insert entries.
#
# CORRECT:

a["course"] = "Python"

print(a)

# OUTPUT:
# {(1, 2): 'value', 'new_key': 'new_value', 'course': 'Python'}


# ==========================================================
# MINI HINTS: HOW TO WORK WITH PYTHON INTERNALLY
# ==========================================================

# HINT 1: UNDERSTAND THE OBJECT FIRST
#
# Before using a method, check:
#
# type(variable)
#
# Example:
#
# type(employee)             # dict
# type(employee["salary"])   # int
#
# This helps you choose the correct operation.


# HINT 2: UNDERSTAND FUNCTION CALLS
#
# function()
#
# Example:
#
# len(employee)
# employee.get("name")
# dict(keys_and_values)
#
# Parentheses mean you are calling a function or method.


# HINT 3: UNDERSTAND KEY ACCESS
#
# dictionary[key]
#
# Example:
#
# employee["salary"]
#
# Square brackets retrieve the value associated with a key.
#
# They are not the same as calling a method.


# HINT 4: UNDERSTAND zip()
#
# zip(first, second)
#
# Combines corresponding items.
#
# It does not automatically check whether their data types
# or lengths are equal.


# HINT 5: UNDERSTAND len()
#
# len("Python")       # 6
# len([10, 20, 30])   # 3
# len({"a": 1})      # 1
#
# len() works on objects that define a length.
# Integers do not have a length.


# HINT 6: UNDERSTAND MUTABILITY
#
# Mutable:
# list, dict, set
#
# Immutable:
# int, float, str, tuple (outer structure)
#
# A tuple containing a list is not hashable because
# the nested list is unhashable.


# HINT 7: UNDERSTAND PYTHON ERRORS
#
# SyntaxError:
# Python cannot understand the written syntax.
#
# IndentationError:
# Code is not correctly aligned.
#
# TypeError:
# An operation is not supported for the given data type.
#
# KeyError:
# A requested dictionary key does not exist.
#
# AttributeError:
# An object does not have the requested attribute or method.


# ==========================================================
# BEST WAY TO WORK THROUGH A PYTHON TASK
# ==========================================================

# STEP 1: READ THE REQUIREMENTS.
# Identify what the program needs to produce.
#
# STEP 2: IDENTIFY THE DATA STRUCTURE.
# Is the data a dictionary, list, tuple or set?
#
# STEP 3: IDENTIFY THE INPUT.
# What data does the operation receive?
#
# STEP 4: CHOOSE THE OPERATION.
# For example:
# Access -> []
# Safe access -> get()
# Add -> dictionary[key] = value
# Combine -> update()
# Iterate -> items()
#
# STEP 5: PREDICT THE OUTPUT.
# Work out what Python should return.
#
# STEP 6: RUN THE CODE.
# Test one operation at a time.
#
# STEP 7: READ ERRORS.
# Identify the object, operation and error type.
#
# STEP 8: CORRECT AND RETEST.
# Change only what is necessary.


# ==========================================================
# ONE PROFESSIONAL TESTING TASK
# ==========================================================

# TASK: DATASET RECORD BUILDER
#
# You are preparing a small dataset for data analysis.
#
# DATA:

field_names = ["student_id", "name", "age", "course"]
field_values = [101, "Sara", 21, "Data Science"]

# REQUIREMENTS:
#
# 1. Create an empty dictionary called student_record.
#
# 2. Add these four fields using individual assignments.
#
# 3. Create another dictionary using dict(zip(...)).
#
# 4. Compare both dictionaries using ==.
#
# 5. Access student_id using [].
#
# 6. Safely access a missing email field using get().
#    Return "Not Available".
#
# 7. Check whether "course" exists as a key.
#
# 8. Check whether "Pakistan" exists among the values.
#
# 9. Create a tuple-key dictionary:
#    {(101, "Sara"): "Data Science"}
#
# 10. Combine the two student dictionaries using update()
#     without modifying the original student_record.
#
# 11. Print the type and length of the combined dictionary.
#
# THINKING HINTS:
#
# - Which method creates an empty dictionary?
# - How does zip() pair two lists?
# - What does get() return when a key is missing?
# - What does in check by default in a dictionary?
# - Why can a tuple be used as a key?
# - Why should you copy a dictionary before modifying it
#   when the original must remain unchanged?
#
# Do not solve everything in one line.
# Complete each requirement separately and inspect the output.
#
# ==========================================================
# END OF PRACTICE
# ==========================================================