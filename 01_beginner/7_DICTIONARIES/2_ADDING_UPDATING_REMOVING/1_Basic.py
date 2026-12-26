# ============================================================
# SESSION 2: ADDING / UPDATING / REMOVING
# INTERMEDIATE PYTHON PRACTICE
# ============================================================


# ============================================================
# TASK 1: ADD AND UPDATE STUDENT INFORMATION
# Topic: Dictionary assignment
# ============================================================

student = {
    "name": "Ali",
    "age": 20,
    "course": "Python"
}

# STEP 1: Add a new key-value pair.
student["city"] = "Hasilpur"

# STEP 2: Update an existing value.
student["age"] = 21

# STEP 3: Update another existing value.
student["course"] = "Data Science"

# STEP 4: Print the final dictionary.
print("Task 1:", student)

# OUTPUT:
# Task 1: {
#     'name': 'Ali',
#     'age': 21,
#     'course': 'Data Science',
#     'city': 'Hasilpur'
# }


# ------------------------------------------------------------
# HOW PYTHON WORKS INTERNALLY
# ------------------------------------------------------------

# student["city"] = "Hasilpur"
#
# Python checks whether "city" exists.
# If it does not exist, Python creates a new key.
#
# student["age"] = 21
#
# Python finds the existing "age" key
# and replaces its old value (20) with 21.
#
# IMPORTANT:
# The same assignment syntax handles BOTH adding and updating.


# ============================================================
# TASK 2: MERGE EMPLOYEE RECORDS
# Topic: update()
# ============================================================

employee = {
    "name": "Sara",
    "department": "IT",
    "salary": 45000
}

extra_info = {
    "salary": 55000,
    "experience": 2,
    "city": "Multan"
}

# STEP 1: Merge extra_info into employee.
employee.update(extra_info)

# STEP 2: Identify the overwritten value.
# Both dictionaries contained the "salary" key.
# The value from extra_info replaced the old value.

# STEP 3: Print the final dictionary.
print("\nTask 2:", employee)

# OUTPUT:
# Task 2: {
#     'name': 'Sara',
#     'department': 'IT',
#     'salary': 55000,
#     'experience': 2,
#     'city': 'Multan'
# }

# OVERWRITTEN VALUE:
# Old salary = 45000
# New salary = 55000


# ------------------------------------------------------------
# HOW update() WORKS INTERNALLY
# ------------------------------------------------------------

# employee.update(extra_info)
#
# Python processes each key-value pair in extra_info:
#
# salary      -> already exists -> replace 45000 with 55000
# experience  -> missing        -> add 2
# city        -> missing        -> add "Multan"
#
# update() modifies the original dictionary.
# It does not create a new dictionary.


# ============================================================
# TASK 3: ADD MISSING INFORMATION
# Topic: setdefault()
# ============================================================

student = {
    "name": "Ahmed",
    "age": 19,
    "course": "Python"
}

# STEP 1: Add email only if it is missing.
email_result = student.setdefault("email", "Not Provided")

# STEP 2: Try setting a default age.
age_result = student.setdefault("age", 20)

# STEP 3: Add country if it is missing.
country_result = student.setdefault("country", "Pakistan")

# STEP 4: Print returned values.
print("\nTask 3 returned values:")
print("Email:", email_result)
print("Age:", age_result)
print("Country:", country_result)

# STEP 5: Print updated dictionary.
print("Updated student:", student)

# OUTPUT:
# Task 3 returned values:
# Email: Not Provided
# Age: 19
# Country: Pakistan
#
# Updated student:
# {
#     'name': 'Ahmed',
#     'age': 19,
#     'course': 'Python',
#     'email': 'Not Provided',
#     'country': 'Pakistan'
# }


# ------------------------------------------------------------
# WHY DOES AGE REMAIN 19?
# ------------------------------------------------------------

# setdefault(key, default)
#
# If the key is missing:
#     Add the key with the default value.
#
# If the key already exists:
#     Keep its existing value.
#
# Therefore:
#
# student.setdefault("age", 20)
#
# "age" already exists with value 19.
# Python keeps 19 and returns 19.
#
# setdefault() does not overwrite existing values.


# ============================================================
# TASK 4: REMOVE AND RETURN A VALUE
# Topic: pop()
# ============================================================

product = {
    "name": "Laptop",
    "price": 85000,
    "stock": 10,
    "brand": "Dell"
}

# STEP 1: Remove price and store its returned value.
removed_price = product.pop("price")

# STEP 2: Try removing a missing key safely.
removed_discount = product.pop("discount", 0)

# STEP 3: Print returned values.
print("\nTask 4:")
print("Removed price:", removed_price)
print("Removed discount:", removed_discount)

# STEP 4: Print updated dictionary.
print("Updated product:", product)

# OUTPUT:
# Task 4:
# Removed price: 85000
# Removed discount: 0
# Updated product:
# {'name': 'Laptop', 'stock': 10, 'brand': 'Dell'}


# ------------------------------------------------------------
# HOW pop() WORKS INTERNALLY
# ------------------------------------------------------------

# removed_price = product.pop("price")
#
# 1. Python searches for the "price" key.
# 2. Finds its value: 85000.
# 3. Removes the key-value pair.
# 4. Returns 85000.
# 5. Stores that returned value in removed_price.
#
# pop("missing_key")       -> KeyError
# pop("missing_key", 0)    -> returns 0 safely


# ============================================================
# TASK 5: REMOVE THE LAST INSERTED ITEM
# Topic: popitem()
# ============================================================

student = {
    "name": "Ayesha",
    "age": 22,
    "course": "Data Science",
    "city": "Multan"
}

# STEP 1: Remove the last inserted key-value pair.
removed_item = student.popitem()

# STEP 2: Print removed item.
print("\nTask 5:")
print("Removed item:", removed_item)

# STEP 3: Print remaining dictionary.
print("Remaining student:", student)

# OUTPUT:
# Task 5:
# Removed item: ('city', 'Multan')
# Remaining student:
# {'name': 'Ayesha', 'age': 22, 'course': 'Data Science'}


# ------------------------------------------------------------
# HOW popitem() WORKS INTERNALLY
# ------------------------------------------------------------

# popitem() returns a tuple:
#
# (key, value)
#
# In this example:
# ("city", "Multan")
#
# Python removes the last inserted pair.
#
# Dictionaries preserve insertion order.
# In modern Python, popitem() removes the last inserted pair.


# ============================================================
# TASK 6: DELETE SPECIFIC DICTIONARY KEYS
# Topic: del
# ============================================================

employee = {
    "name": "Usman",
    "age": 25,
    "department": "Finance",
    "salary": 60000
}

# STEP 1: Delete age.
del employee["age"]

# STEP 2: Delete department.
del employee["department"]

# STEP 3: Print remaining dictionary.
print("\nTask 6:", employee)

# OUTPUT:
# Task 6:
# {'name': 'Usman', 'salary': 60000}


# ------------------------------------------------------------
# WHAT IF THE KEY DOES NOT EXIST?
# ------------------------------------------------------------

# del employee["missing"]
#
# This raises:
# KeyError: 'missing'
#
# Unlike pop(), del does not provide a default value.
#
# SAFE APPROACH:

if "missing" in employee:
    del employee["missing"]
else:
    print("Key does not exist.")

# OUTPUT:
# Key does not exist.


# ============================================================
# TASK 7: CLEAR DICTIONARY RECORDS
# Topic: clear()
# ============================================================

temporary_records = {
    "record_1": "Ali",
    "record_2": "Sara",
    "record_3": "Ahmed"
}

# STEP 1: Print original dictionary.
print("\nTask 7:")
print("Original:", temporary_records)

# STEP 2: Remove all dictionary elements.
temporary_records.clear()

# STEP 3: Print empty dictionary.
print("After clear:", temporary_records)

# STEP 4: Check dictionary length.
print("Length:", len(temporary_records))

# OUTPUT:
# Task 7:
# Original:
# {'record_1': 'Ali', 'record_2': 'Sara', 'record_3': 'Ahmed'}
# After clear: {}
# Length: 0


# ------------------------------------------------------------
# HOW clear() WORKS INTERNALLY
# ------------------------------------------------------------

# clear() removes all key-value pairs.
#
# IMPORTANT:
# It does not delete the dictionary variable.
#
# temporary_records still exists.
# Its value is now an empty dictionary: {}


# ============================================================
# TASK 8: COMPARE DICTIONARY COPY METHODS
# Topic: copy() vs dict()
# ============================================================

original = {
    "name": "Ali",
    "age": 20,
    "course": "Python"
}

# STEP 1: Create two copies.
copied_a = original.copy()
copied_b = dict(original)

# STEP 2: Modify the first copy.
copied_a["age"] = 21

# STEP 3: Modify the second copy.
copied_b["city"] = "Hasilpur"

# STEP 4: Print all dictionaries.
print("\nTask 8:")
print("Original:", original)
print("Copied A:", copied_a)
print("Copied B:", copied_b)

# STEP 5: Check object identity.
print("Original is copied_a:", original is copied_a)
print("Original is copied_b:", original is copied_b)

# STEP 6: Compare dictionary values.
print("Original == copied_a:", original == copied_a)
print("Original == copied_b:", original == copied_b)

# OUTPUT:
# Task 8:
# Original: {'name': 'Ali', 'age': 20, 'course': 'Python'}
# Copied A: {'name': 'Ali', 'age': 21, 'course': 'Python'}
# Copied B: {'name': 'Ali', 'age': 20, 'course': 'Python', 'city': 'Hasilpur'}
#
# Original is copied_a: False
# Original is copied_b: False
# Original == copied_a: False
# Original == copied_b: False


# ------------------------------------------------------------
# UNDERSTAND is VS ==
# ------------------------------------------------------------

# is  -> Checks whether two variables reference the same object.
# ==  -> Checks whether two objects have equal values.
#
# Example:
#
# a = {"name": "Ali"}
# b = {"name": "Ali"}
#
# a is b  -> False
# a == b  -> True
#
# They contain equal data but are separate objects.


# ============================================================
# TASK 9: UNDERSTAND SHALLOW COPY
# Topic: Nested mutable objects
# ============================================================

original = {
    "name": "Sara",
    "skills": ["Python", "SQL"],
    "marks": [85, 90]
}

# STEP 1: Create a shallow copy.
shallow_copy = original.copy()

# STEP 2: Modify the copied skills list.
shallow_copy["skills"].append("Pandas")

# STEP 3: Change the first copied mark.
shallow_copy["marks"][0] = 95

# STEP 4: Print both dictionaries.
print("\nTask 9:")
print("Original:", original)
print("Shallow copy:", shallow_copy)

# STEP 5: Check nested object identity.
print("Same skills list:",
      original["skills"] is shallow_copy["skills"])

print("Same marks list:",
      original["marks"] is shallow_copy["marks"])

# OUTPUT:
# Task 9:
# Original:
# {'name': 'Sara',
#  'skills': ['Python', 'SQL', 'Pandas'],
#  'marks': [95, 90]}
#
# Shallow copy:
# {'name': 'Sara',
#  'skills': ['Python', 'SQL', 'Pandas'],
#  'marks': [95, 90]}
#
# Same skills list: True
# Same marks list: True


# ------------------------------------------------------------
# WHY DOES THE ORIGINAL ALSO CHANGE?
# ------------------------------------------------------------

# A shallow copy creates a new outer dictionary.
#
# However, nested lists are not independently copied.
#
# Conceptually:
#
# original ------\
#                 ---> same skills list
# shallow_copy --/
#
# original ------\
#                 ---> same marks list
# shallow_copy --/
#
# Therefore, changing a nested list through either
# dictionary changes the same shared list.
#
# IMPORTANT:
# Changing an outer-level value is different:
#
# shallow_copy["name"] = "Ayesha"
#
# This does NOT change original["name"].
# The outer dictionaries are separate objects.


# ============================================================
# TASK 10: USE DEEP COPY
# Topic: copy.deepcopy()
# ============================================================

import copy

original = {
    "name": "Ahmed",
    "skills": ["Python", "SQL"],
    "marks": [80, 90]
}

# STEP 1: Create a deep copy.
deep_copy = copy.deepcopy(original)

# STEP 2: Add a new skill to the copied dictionary.
deep_copy["skills"].append("NumPy")

# STEP 3: Update the first copied mark.
deep_copy["marks"][0] = 100

# STEP 4: Print both dictionaries.
print("\nTask 10:")
print("Original:", original)
print("Deep copy:", deep_copy)

# STEP 5: Check nested list identity.
print("Same skills list:",
      original["skills"] is deep_copy["skills"])

print("Same marks list:",
      original["marks"] is deep_copy["marks"])

# OUTPUT:
# Task 10:
# Original:
# {'name': 'Ahmed',
#  'skills': ['Python', 'SQL'],
#  'marks': [80, 90]}
#
# Deep copy:
# {'name': 'Ahmed',
#  'skills': ['Python', 'SQL', 'NumPy'],
#  'marks': [100, 90]}
#
# Same skills list: False
# Same marks list: False


# ------------------------------------------------------------
# HOW deepcopy() WORKS INTERNALLY
# ------------------------------------------------------------

# copy.deepcopy(original)
#
# 1. Creates a new outer dictionary.
# 2. Copies nested lists independently.
# 3. Preserves the original nested data.
# 4. Allows independent modifications.
#
# Shallow copy:
#     New outer dictionary.
#     Nested mutable objects may be shared.
#
# Deep copy:
#     New outer dictionary.
#     Nested objects are copied recursively.


# ============================================================
# DICTIONARY METHOD QUICK REFERENCE
# ============================================================

# ADD / UPDATE
# data["city"] = "Multan"
# data.update({"age": 21})
#
# ADD ONLY IF MISSING
# data.setdefault("email", "Not Provided")
#
# REMOVE AND RETURN
# data.pop("age")
# data.pop("missing", 0)
#
# REMOVE LAST INSERTED PAIR
# data.popitem()
#
# DELETE SPECIFIC KEY
# del data["age"]
#
# CLEAR ALL RECORDS
# data.clear()
#
# COPY
# copied = data.copy()
# copied = dict(data)
#
# DEEP COPY
# import copy
# copied = copy.deepcopy(data)


# ============================================================
# SEPARATE MISTAKES: YOUR ERRORS EXPLAINED AND CORRECTED
# ============================================================


# MISTAKE 1: Calling update() on an integer
#
# WRONG:
# student["age"].update(21)
#
# REASON:
# student["age"] returns the integer 20.
# Integers do not have an update() method.
#
# CORRECT:
student = {"age": 20}
student["age"] = 21

# OUTPUT:
print(student)
# {'age': 21}


# MISTAKE 2: Calling update() without an object
#
# WRONG:
# student["age"] = update(21)
#
# REASON:
# Python searches for a function named update().
# No such standalone function has been defined.
#
# CORRECT:
student["age"] = 22


# MISTAKE 3: Using append() on a dictionary
#
# WRONG:
# employee.append(extra_info)
#
# REASON:
# append() is a list method.
# Dictionaries use update() to merge key-value pairs.
#
# CORRECT:
employee = {"name": "Sara"}
extra_info = {"salary": 55000}
employee.update(extra_info)

# OUTPUT:
print(employee)
# {'name': 'Sara', 'salary': 55000}


# MISTAKE 4: Wrong variable name
#
# WRONG:
# employee.update(extra.info)
#
# REASON:
# You created extra_info, not extra.
# Python treats extra.info as an attribute lookup.
#
# CORRECT:
employee.update(extra_info)


# MISTAKE 5: Incorrect setdefault() syntax
#
# WRONG:
# student.setdefault("email":"not provided")
#
# REASON:
# Function arguments are separated with a comma,
# not a colon.
#
# CORRECT:
student = {"name": "Ahmed"}
student.setdefault("email", "Not Provided")

# OUTPUT:
print(student)
# {'name': 'Ahmed', 'email': 'Not Provided'}


# MISTAKE 6: Misspelling a dictionary key
#
# WRONG:
# product.pop("pricw")
#
# REASON:
# "pricw" does not exist.
# pop() raises KeyError when a key is missing
# and no default value is provided.
#
# CORRECT:
product = {"price": 85000}
removed_price = product.pop("price")

# SAFE VERSION:
removed_discount = product.pop("discount", 0)


# MISTAKE 7: Incorrect del syntax
#
# WRONG:
# del employee("age")
# del employee()
#
# REASON:
# Parentheses () are used for function calls.
# Dictionary keys are accessed using square brackets [].
#
# CORRECT:
employee = {"name": "Usman", "age": 25}
del employee["age"]

# OUTPUT:
print(employee)
# {'name': 'Usman'}


# MISTAKE 8: Misspelling original
#
# WRONG:
# orginal == copy_g
#
# REASON:
# Variable names must match exactly.
# Python does not automatically correct spelling.
#
# CORRECT:
original = {"age": 20}
copy_g = original.copy()

print(original == copy_g)
# True


# MISTAKE 9: Using the wrong dictionary copy
#
# WRONG:
# original = {"name": "Sara", "skills": ["Python", "SQL"]}
# copy_g = {"name": "Ali"}
# copy_g["skills"].append("Pandas")
#
# REASON:
# copy_g does not contain a "skills" key.
# Python raises KeyError.
#
# CORRECT:
original = {"name": "Sara", "skills": ["Python", "SQL"]}
copy_g = original.copy()

copy_g["skills"].append("Pandas")

# OUTPUT:
print(copy_g)
# {'name': 'Sara', 'skills': ['Python', 'SQL', 'Pandas']}


# ============================================================
# MINI HINTS: HOW TO THINK IN PYTHON
# ============================================================

# HINT 1: Understand the data type first.
#
# type(student)
# type(student["age"])
#
# A dictionary and an integer have different methods.


# HINT 2: Understand the difference between
# assignment and method calls.
#
# student["age"] = 21
# -> Assignment: add or replace a value.
#
# student.update({"age": 21})
# -> Method call: merge key-value pairs.


# HINT 3: Read method arguments carefully.
#
# pop("price")
# -> One argument: key to remove.
#
# pop("discount", 0)
# -> Two arguments: key and fallback value.
#
# setdefault("email", "Not Provided")
# -> Key and default value.


# HINT 4: Track what each method returns.
#
# result = student.pop("age")
# -> Returns the removed value.
#
# result = student.popitem()
# -> Returns a tuple containing key and value.
#
# result = student.clear()
# -> Returns None.


# HINT 5: Know which object is being modified.
#
# original.copy()
# -> New outer dictionary.
#
# copy.deepcopy(original)
# -> Independent nested objects too.


# HINT 6: Use identity testing for shared objects.
#
# a is b
# -> Same object?
#
# a == b
# -> Same values?
#
# These questions are different.


# HINT 7: Debug one step at a time.
#
# Instead of writing everything at once:
#
# print(type(student))
# print(student)
# print(student["age"])
#
# Check the object before modifying it.


# HINT 8: Use the Python help system.
#
# help(dict.update)
# help(dict.pop)
# help(dict.setdefault)
# help(dict.copy)
#
# This shows Python's built-in documentation.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Before using a method, identify the object:
#    dictionary, list, string, integer, etc.
#
# 2. Use assignment for simple dictionary updates.
#
# 3. Use update() when merging multiple key-value pairs.
#
# 4. Use setdefault() when you only want to add missing keys.
#
# 5. Use pop() when you need the removed value.
#
# 6. Use del when you only need to delete a known key.
#
# 7. Use shallow copy for simple dictionaries with immutable
#    values, or when shared nested objects are intentional.
#
# 8. Use deepcopy() when nested mutable data must be independent.
#
# 9. Test small code sections before combining them.
#
# 10. Read the full error message:
#     Error type + error message + line number.
#
#     These help identify what failed and where.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK 11: STUDENT RECORD MANAGEMENT SYSTEM
# Level: Intermediate
# ============================================================

# DATA:
students = {
    "student_1": {
        "name": "Ali",
        "age": 20,
        "skills": ["Python", "SQL"],
        "marks": [85, 90]
    },
    "student_2": {
        "name": "Sara",
        "age": 21,
        "skills": ["Excel", "Power BI"],
        "marks": [88, 92]
    }
}

# REQUIREMENTS:
#
# 1. Add a new student named Ahmed.
#    Age: 19
#    Skills: ["Python", "Pandas"]
#    Marks: [80, 95]
#
# 2. Update Sara's age to 22.
#
# 3. Add "Statistics" to Ali's skills.
#
# 4. Use setdefault() to add an "email" field
#    to Ahmed with value "Not Provided".
#
# 5. Remove Sara's marks using pop().
#    Store the returned list in removed_marks.
#
# 6. Create a shallow copy of the students dictionary.
#
# 7. Create a deep copy of the students dictionary.
#
# 8. Add "NumPy" to Ahmed's skills in the deep copy.
#
# 9. Print the original and deep-copied dictionaries.
#
# 10. Check whether Ahmed's nested skills lists
#     are the same objects in both dictionaries.
#
# 11. Print the total number of students.
#
# 12. Print the removed marks.
#
# TESTING GOAL:
# Demonstrate that you understand dictionary assignment,
# update(), setdefault(), pop(), copy(), deepcopy(),
# nested dictionaries, and object identity.
#
# Do not copy the solution from the previous tasks.
# Build this program step by step and test each operation.