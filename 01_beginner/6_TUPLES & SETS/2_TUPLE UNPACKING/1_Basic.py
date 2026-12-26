# ==================================================
# TASK 10: EXTRACT MIDDLE VALUES FROM A RECORD
# Topic: Star unpacking + ignored values
# ==================================================

# Step 1: Create the employee tuple

employee = (
    1001,
    "Sara",
    "Data Scientist",
    "Python",
    "SQL",
    "Statistics",
    85000
)


# Step 2: Unpack the tuple

_, name, *skills, salary = employee


# Step 3: Display the extracted information

print("Name:", name)
print("Skills:", skills)
print("Salary:", salary)


# ==================================================
# EXPECTED OUTPUT
# ==================================================

# Name: Sara
# Skills: ['Data Scientist', 'Python', 'SQL', 'Statistics']
# Salary: 85000


# ==================================================
# 2. UNDERSTAND STAR UNPACKING INTERNALLY
# ==================================================

# Original employee tuple:
#
# (
#     1001,
#     "Sara",
#     "Data Scientist",
#     "Python",
#     "SQL",
#     "Statistics",
#     85000
# )
#
# Unpacking:
#
# _, name, *skills, salary = employee
#
# _       -> 1001
# name    -> "Sara"
# skills  -> ["Data Scientist", "Python",
#             "SQL", "Statistics"]
# salary  -> 85000
#
# Important:
# The * operator collects multiple remaining
# elements into a LIST.
#
# The original employee remains a TUPLE.


# ==================================================
# 3. UNDERSTAND EACH VARIABLE
# ==================================================

print(type(employee))
# <class 'tuple'>

print(type(name))
# <class 'str'>

print(type(skills))
# <class 'list'>

print(type(salary))
# <class 'int'>

# Notice:
# employee is a tuple.
# skills is a list.
#
# Star unpacking creates a list for the
# collected middle values.


# ==================================================
# 4. YOUR PREVIOUS PRACTICE: POLISHED EXAMPLES
# ==================================================

# A. NORMAL UNPACKING

student = ("Ali", 20, "Computer Science")

student_name, age, course = student

print(student_name, age, course)


# B. VARIABLE SWAPPING

a = 100
b = 500

a, b = b, a

print("a:", a)
print("b:", b)

# Output:
# a: 500
# b: 100


# C. COLLECT EVERYTHING AFTER THE FIRST VALUE

numbers = [10, 20, 30, 40, 50, 60]

first, *remaining = numbers

print(first)
print(remaining)

# Output:
# 10
# [20, 30, 40, 50, 60]


# D. COLLECT EVERYTHING BEFORE THE LAST VALUE

*middle, last = numbers

print(middle)
print(last)

# Output:
# [10, 20, 30, 40, 50]
# 60


# E. COLLECT MIDDLE VALUES

numbers = [5, 10, 15, 20, 25, 30, 35]

first, *middle, last = numbers

print(first)
print(middle)
print(last)

# Output:
# 5
# [10, 15, 20, 25, 30]
# 35


# ==================================================
# 5. YOUR MISTAKES: EXPLAINED AND CORRECTED
# ==================================================

# MISTAKE 1: Incorrect employee unpacking

# Incorrect:
# _, name, job, _ = employee

# This is valid syntax, but it requires exactly
# four values because there are four targets.
#
# Your employee tuple has seven values.
#
# Correct:
_, name, *skills, salary = employee


# MISTAKE 2: Using an undefined variable

# Incorrect:
# return tota, multi

# Correct:
def calculate(a, b):
    total = a + b
    multiplication = a * b
    return total, multiplication

total, multiplication = calculate(10, 5)

print(total, multiplication)

# Output:
# 15 50


# MISTAKE 3: Unexpected indentation

# Incorrect at the Python REPL:
#
# >>>  students = [
#
# The extra leading space before students
# causes IndentationError.
#
# Correct:
students = [
    ("Ali", 85),
    ("Sara", 92),
    ("Ahmed", 78),
    ("Ayesha", 95)
]

# At the beginning of a new top-level statement,
# do not add unnecessary indentation.


# MISTAKE 4: Incorrect enumerate() syntax

names = ["Ali", "Sara", "Ahmed"]

# Incorrect:
# for index, mark, name enumerate(names, start=1):
#
# Correct:
for index, name in enumerate(names, start=1):
    print(index, name)

# Output:
# 1 Ali
# 2 Sara
# 3 Ahmed


# MISTAKE 5: Mixing enumerate() and zip()

marks = [85, 92, 78]

# enumerate() provides:
# (index, item)

for index, name in enumerate(names, start=1):
    print(index, name)

# zip() pairs corresponding elements:
# (name, mark)

for name, mark in zip(names, marks):
    print(name, mark)

# Output:
# Ali 85
# Sara 92
# Ahmed 78

# To combine index, name, and mark:
for index, (name, mark) in enumerate(
    zip(names, marks), start=1
):
    print(index, name, mark)

# Output:
# 1 Ali 85
# 2 Sara 92
# 3 Ahmed 78


# ==================================================
# 6. MINI HINTS: HOW TO THINK IN PYTHON
# ==================================================

# Normal unpacking:
# a, b, c = (10, 20, 30)

# Ignore a value:
# _, name, age = (100, "Sara", 21)

# Collect remaining values:
# first, *middle = (10, 20, 30, 40)

# Collect values before the last:
# *middle, last = (10, 20, 30, 40)

# Collect values between two variables:
# first, *middle, last = (10, 20, 30, 40)

# Star unpacking always collects into a list.

# One important rule:
# Only ONE starred target is allowed
# in a single unpacking assignment.


# ==================================================
# 7. BEST WAY ADVICE
# ==================================================

# Use normal unpacking when you know every position.
#
# Use _ when you intentionally ignore a value.
#
# Use * when you want to collect multiple values.
#
# Use enumerate() when you need an index.
#
# Use zip() when you need to pair two iterables.
#
# Use enumerate(zip(...)) when you need both
# an index and paired values.


# ==================================================
# 8. ONE PROFESSIONAL TESTING TASK
# ==================================================

# TASK: DATA SCIENCE PROJECT RECORD EXTRACTOR
#
# Set:
#
# project = (
#     501,
#     "Customer Churn Prediction",
#     "Python",
#     "Pandas",
#     "Scikit-learn",
#     "Machine Learning",
#     120000
# )
#
# Requirements:
#
# 1. Ignore the project ID.
# 2. Extract the project name.
# 3. Collect all technologies into technologies.
# 4. Extract the final budget into budget.
# 5. Print all extracted values.
# 6. Print the type of technologies.
#
# Expected output:
#
# Project: Customer Churn Prediction
# Technologies: ['Python', 'Pandas', 'Scikit-learn',
#                'Machine Learning']
# Budget: 120000
# Technologies type: <class 'list'>
#
# Solve it using star unpacking.