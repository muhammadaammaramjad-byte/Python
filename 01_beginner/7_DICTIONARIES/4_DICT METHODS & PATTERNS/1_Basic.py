# ============================================================
# DICTIONARY INTERMEDIATE PRACTICE
# TASK 1 AND TASK 2
# ============================================================


# ============================================================
# TASK 1: DICTIONARY VIEW INSPECTOR
# Topic: keys(), values(), items(), len()
# ============================================================

course = {
    "Python": 85,
    "SQL": 90,
    "Pandas": 88,
    "Statistics": 92
}

# STEP 1: Access dictionary views.

course_keys = course.keys()``
course_values = course.values()
course_items = course.items()

# STEP 2: Print each view.

print("TASK 1: DICTIONARY VIEWS")

print("Keys:", course_keys)
print("Values:", course_values)
print("Items:", course_items)

# OUTPUT:
# Keys: dict_keys(['Python', 'SQL', 'Pandas', 'Statistics'])
# Values: dict_values([85, 90, 88, 92])
# Items: dict_items([
#     ('Python', 85),
#     ('SQL', 90),
#     ('Pandas', 88),
#     ('Statistics', 92)
# ])

# ------------------------------------------------------------
# STEP 3: Count dictionary records.
# ------------------------------------------------------------

total_records = len(course)

print("Total records:", total_records)

# OUTPUT:
# Total records: 4

# IMPORTANT:
# len(course) counts top-level key-value pairs.
# It does not count individual characters or values.


# ------------------------------------------------------------
# STEP 4: Inspect the types of the views.
# ------------------------------------------------------------

print("Keys type:", type(course_keys))
print("Values type:", type(course_values))
print("Items type:", type(course_items))

# OUTPUT:
# Keys type: <class 'dict_keys'>
# Values type: <class 'dict_values'>
# Items type: <class 'dict_items'>


# ------------------------------------------------------------
# STEP 5: Convert views into lists when needed.
# ------------------------------------------------------------

keys_list = list(course_keys)
values_list = list(course_values)
items_list = list(course_items)

print("Keys list:", keys_list)
print("Values list:", values_list)
print("Items list:", items_list)

# OUTPUT:
# Keys list: ['Python', 'SQL', 'Pandas', 'Statistics']
# Values list: [85, 90, 88, 92]
# Items list: [
#     ('Python', 85),
#     ('SQL', 90),
#     ('Pandas', 88),
#     ('Statistics', 92)
# ]


# ------------------------------------------------------------
# HOW PYTHON WORKS INTERNALLY
# ------------------------------------------------------------

# course.keys()
#     Returns a dictionary keys view.
#
# course.values()
#     Returns a dictionary values view.
#
# course.items()
#     Returns a dictionary items view.
#
# These are NOT ordinary lists.
#
# A view provides access to dictionary data.
#
# IMPORTANT:
# Views are dynamic.
# If the dictionary changes, its views reflect those changes.

# Example:

course_keys = course.keys()

course["Machine Learning"] = 95

print("Updated keys view:", course_keys)

# OUTPUT:
# dict_keys([
#     'Python',
#     'SQL',
#     'Pandas',
#     'Statistics',
#     'Machine Learning'
# ])


# ============================================================
# TASK 2: SAFE STUDENT RECORD ACCESS
# Topic: get()
# ============================================================

student = {
    "name": "Ali",
    "age": 20,
    "course": "Data Science",
    "marks": 87
}

# ------------------------------------------------------------
# STEP 1: Safely access the student's name.
# ------------------------------------------------------------

student_name = student.get("name")

print("\nTASK 2: SAFE ACCESS")
print("Student name:", student_name)

# OUTPUT:
# Student name: Ali


# ------------------------------------------------------------
# STEP 2: Access missing email without a default.
# ------------------------------------------------------------

student_email = student.get("email")

print("Email without default:", student_email)

# OUTPUT:
# Email without default: None


# ------------------------------------------------------------
# STEP 3: Access missing email with a default.
# ------------------------------------------------------------

student_email = student.get("email", "Not Provided")

print("Email with default:", student_email)

# OUTPUT:
# Email with default: Not Provided


# ------------------------------------------------------------
# STEP 4: Access missing attendance with default 0.
# ------------------------------------------------------------

attendance = student.get("attendance", 0)

print("Attendance:", attendance)

# OUTPUT:
# Attendance: 0


# ------------------------------------------------------------
# STEP 5: Access existing student information.
# ------------------------------------------------------------

student_age = student.get("age", 0)
student_course = student.get("course", "Unknown")
student_marks = student.get("marks", 0)

print("Age:", student_age)
print("Course:", student_course)
print("Marks:", student_marks)

# OUTPUT:
# Age: 20
# Course: Data Science
# Marks: 87


# ------------------------------------------------------------
# STEP 6: Print the original dictionary.
# ------------------------------------------------------------

print("Original dictionary:", student)

# OUTPUT:
# {
#     'name': 'Ali',
#     'age': 20,
#     'course': 'Data Science',
#     'marks': 87
# }

# IMPORTANT:
# get() does not add missing keys.
# The original dictionary remains unchanged.


# ============================================================
# HOW get() WORKS INTERNALLY
# ============================================================

# Syntax:
#
# dictionary.get(key)
# dictionary.get(key, default_value)
#
# CASE 1: Key exists.
#
# student.get("name")
# -> Returns "Ali"
#
# CASE 2: Key is missing.
#
# student.get("email")
# -> Returns None
#
# CASE 3: Key is missing with a default.
#
# student.get("email", "Not Provided")
# -> Returns "Not Provided"
#
# IMPORTANT:
# get() only retrieves a value.
# It does not insert the default into the dictionary.


# ============================================================
# DIFFERENCE: get() VS setdefault()
# ============================================================

student = {
    "name": "Ali",
    "age": 20
}

# get() does not add a missing key.
email = student.get("email", "Not Provided")

print("\nget() result:", email)
print("Dictionary after get():", student)

# OUTPUT:
# get() result: Not Provided
# Dictionary after get(): {'name': 'Ali', 'age': 20}


# setdefault() adds a missing key.
email = student.setdefault("email", "Not Provided")

print("setdefault() result:", email)
print("Dictionary after setdefault():", student)

# OUTPUT:
# setdefault() result: Not Provided
# Dictionary after setdefault():
# {'name': 'Ali', 'age': 20, 'email': 'Not Provided'}


# ============================================================
# SEPARATE MISTAKES: YOUR ERRORS EXPLAINED AND CORRECTED
# ============================================================


# ------------------------------------------------------------
# MISTAKE 1: Unterminated string literal
# ------------------------------------------------------------

# WRONG:
# for value in student.items()"

# REASON:
# You accidentally added a quotation mark.
# Python thinks you started a string but did not close it.
#
# CORRECT:

for value in student.items():
    print(value)

# OUTPUT:
# ('name', 'Ali')
# ('age', 20)
# ('email', 'Not Provided')


# ------------------------------------------------------------
# MISTAKE 2: Calling get() on a tuple
# ------------------------------------------------------------

# WRONG:
# for value in student.items():
#     print(value.get())
#
# REASON:
# student.items() returns key-value tuples.
#
# Example:
# value = ("name", "Ali")
#
# A tuple does not have a dictionary get() method.
#
# CORRECT OPTION A: Unpack the tuple.

for key, value in student.items():
    print(key, value)

# OUTPUT:
# name Ali
# age 20
# email Not Provided


# CORRECT OPTION B: Use the dictionary's get() method.

print(student.get("name"))
# Ali


# ------------------------------------------------------------
# MISTAKE 3: Calling get() on a string
# ------------------------------------------------------------

# WRONG:
# for key, value in student.items():
#     print(key.get())
#
# REASON:
# key contains a string such as "name".
# Strings do not have a dictionary get() method.
#
# CORRECT:

for key, value in student.items():
    print("Key:", key)
    print("Value:", value)


# ------------------------------------------------------------
# MISTAKE 4: Trying to modify a tuple value
# ------------------------------------------------------------

# WRONG:
# value += 1
#
# REASON:
# In student.items(), value may be a string,
# an integer, or another object.
#
# Adding 1 to a string causes TypeError.
# Adding 1 to an integer is possible,
# but it does not update the dictionary automatically.
#
# CORRECT: Update a dictionary value explicitly.

student["age"] = student["age"] + 1

print(student["age"])

# OUTPUT:
# 21


# ------------------------------------------------------------
# MISTAKE 5: Using get() on the wrong variable
# ------------------------------------------------------------

# WRONG:
# key.get("email")
#
# REASON:
# key is a string, not the dictionary.
#
# CORRECT:
email = student.get("email", "Not Provided")

print(email)

# OUTPUT:
# Not Provided


# ------------------------------------------------------------
# MISTAKE 6: Typing the wrong dictionary key
# ------------------------------------------------------------

# YOUR CODE:
# student.get("sttendance", 0)
#
# REASON:
# The requested key is misspelled.
# The method still returns 0 because the key is missing.
#
# CORRECT:
attendance = student.get("attendance", 0)

print(attendance)

# OUTPUT:
# 0


# ------------------------------------------------------------
# MISTAKE 7: Using [] before checking a missing key
# ------------------------------------------------------------

# WRONG:
# student["email"].setdefault("not provided")
#
# REASON:
# student["email"] tries to retrieve the email value first.
# But email does not exist.
# Python raises KeyError before setdefault() can run.
#
# CORRECT:
student.setdefault("email", "Not Provided")

print(student)

# OUTPUT:
# {
#     'name': 'Ali',
#     'age': 21,
#     'email': 'Not Provided'
# }


# ------------------------------------------------------------
# MISTAKE 8: Incorrect setdefault() arguments
# ------------------------------------------------------------

# WRONG:
# student.setdefault("not provided")
#
# REASON:
# The first argument is interpreted as the key.
# Since you supplied only one argument,
# Python uses None as the default value.
#
# Result:
# {"not provided": None}
#
# CORRECT:
student.setdefault("email", "Not Provided")

# GENERAL SYNTAX:
# dictionary.setdefault(key, default_value)


# ------------------------------------------------------------
# MISTAKE 9: Confusing get() with setdefault()
# ------------------------------------------------------------

# get():
# Returns a default but does not insert it.
#
# setdefault():
# Returns a default AND inserts it if the key is missing.
#
# Compare:

data = {}

result_a = data.get("city", "Hasilpur")

print(result_a)
print(data)

# OUTPUT:
# Hasilpur
# {}


result_b = data.setdefault("city", "Hasilpur")

print(result_b)
print(data)

# OUTPUT:
# Hasilpur
# {'city': 'Hasilpur'}


# ============================================================
# MINI HINTS: THINKING INTERNALLY IN PYTHON
# ============================================================

# HINT 1: Inspect the type before using a method.

print(type(student))
print(type(student.get("name")))
print(type(student.items()))

# OUTPUT:
# <class 'dict'>
# <class 'str'>
# <class 'dict_items'>


# HINT 2: Understand what items() returns.

for item in student.items():
    print(item, type(item))

# Each item is a tuple.


# HINT 3: Understand tuple unpacking.

for key, value in student.items():
    print(key)
    print(value)

# Python automatically separates each pair.


# HINT 4: Know which object owns the method.

# student.get("name")
# Correct: get() belongs to the dictionary.

# key.get("name")
# Incorrect: key is a string.

# value.get("name")
# Incorrect when value is a tuple, string, or integer.


# HINT 5: Understand None.

result = student.get("missing_key")

print(result)
print(type(result))

# OUTPUT:
# None
# <class 'NoneType'>


# HINT 6: Inspect dictionary data while debugging.

print(student.keys())
print(student.values())
print(student.items())
print(len(student))


# HINT 7: Understand square brackets vs parentheses.

# student["name"]
# -> Retrieve a value using a key.

# student.get("name")
# -> Safely retrieve a value.

# student.setdefault("email", "Not Provided")
# -> Insert a missing key with a default.

# student.items()
# -> Retrieve key-value pairs.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Use keys() when you need dictionary keys.
#
# 2. Use values() when you need dictionary values.
#
# 3. Use items() when you need both key and value.
#
# 4. Use len(dictionary) to count records.
#
# 5. Use get() when a key may be missing.
#
# 6. Use setdefault() when a missing key should be inserted.
#
# 7. Before using a method, check the object's type.
#
# 8. Do not assume every loop variable is a dictionary.
#
# 9. Use descriptive variable names:
#       key, value
#       student_name
#       student_marks
#
# 10. Test one operation at a time in the Python REPL.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK 3: STUDENT RECORD INSPECTOR
# Level: Intermediate
# ============================================================

student_records = {
    "Ali": {
        "age": 20,
        "course": "Data Science",
        "marks": 87,
        "email": "ali@example.com"
    },
    "Sara": {
        "age": 21,
        "course": "Python",
        "marks": 92
    },
    "Ahmed": {
        "age": 19,
        "course": "Statistics",
        "marks": 78,
        "email": "ahmed@example.com"
    }
}

# REQUIREMENTS:
#
# 1. Print all student names using keys().
#
# 2. Print all student records using values().
#
# 3. Print all name-record pairs using items().
#
# 4. Count the total students.
#
# 5. Display Sara's email using get().
#    If missing, return "Not Provided".
#
# 6. Display Ahmed's attendance using get().
#    If missing, return 0.
#
# 7. Use setdefault() to add Sara's email.
#
# 8. Print the updated Sara record.
#
# 9. Inspect the types of keys(), values(), and items().
#
# 10. Convert the dictionary keys into a list.
#
# TESTING GOAL:
# Demonstrate that you understand dictionary views,
# safe access, missing keys, default values,
# nested dictionary access, and data types.
#
# Build each requirement step by step.