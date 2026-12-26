# ============================================================
# PYTHON TUPLES: TASKS 1–6
# Level: Beginner to Intermediate
# Topics:
# Tuple creation, indexing, slicing, count(), index(),
# len(), membership operators
# ============================================================


# ============================================================
# TASK 1: CREATE DIFFERENT TUPLES
# Topic: Tuple Creation
# ============================================================

# 1. Empty tuple
empty_tuple = ()

# 2. Single-item tuple
# IMPORTANT: A comma is required for a single-item tuple.
single_tuple = (100,)

# 3. Tuple containing five programming languages
languages = ("Python", "Java", "C++", "JavaScript", "SQL")

# 4. Tuple without parentheses
numbers_tuple = 10, 20, 30

# 5. Convert a list into a tuple
list_data = [1, 2, 3, 4]
converted_tuple = tuple(list_data)

# Print all five tuples
print("TASK 1: CREATE DIFFERENT TUPLES")

print("Empty tuple:", empty_tuple)
print("Single-item tuple:", single_tuple)
print("Programming languages:", languages)
print("Without parentheses:", numbers_tuple)
print("Converted tuple:", converted_tuple)

# Expected output:
#
# Empty tuple: ()
# Single-item tuple: (100,)
# Programming languages: ('Python', 'Java', 'C++', 'JavaScript', 'SQL')
# Without parentheses: (10, 20, 30)
# Converted tuple: (1, 2, 3, 4)


# ============================================================
# TASK 2: ACCESS TUPLE ELEMENTS
# Topic: Positive and Negative Indexing
# ============================================================

fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes")

# Positive indexing starts from 0.
first_fruit = fruits[0]
third_fruit = fruits[2]

# Negative indexing starts from -1.
last_fruit = fruits[-1]
second_last_fruit = fruits[-2]

print("\nTASK 2: ACCESS TUPLE ELEMENTS")

print("First element:", first_fruit)
print("Last element:", last_fruit)
print("Third element:", third_fruit)
print("Second-last element:", second_last_fruit)

# Expected output:
#
# First element: Apple
# Last element: Grapes
# Third element: Mango
# Second-last element: Orange


# ============================================================
# TASK 3: EXTRACT TUPLE SLICES
# Topic: Tuple Slicing
# ============================================================

numbers = (10, 20, 30, 40, 50, 60, 70, 80)

# 1. First four elements
first_four = numbers[:4]

# 2. Last three elements
last_three = numbers[-3:]

# 3. Elements from index 2 up to index 5
# The ending index is excluded.
middle_elements = numbers[2:6]

# 4. Every second element
every_second = numbers[::2]

# 5. Reverse the tuple
reversed_tuple = numbers[::-1]

print("\nTASK 3: EXTRACT TUPLE SLICES")

print("First four:", first_four)
print("Last three:", last_three)
print("Middle elements:", middle_elements)
print("Every second element:", every_second)
print("Reversed tuple:", reversed_tuple)

# Expected output:
#
# First four: (10, 20, 30, 40)
# Last three: (60, 70, 80)
# Middle elements: (30, 40, 50, 60)
# Every second element: (10, 30, 50, 70)
# Reversed tuple: (80, 70, 60, 50, 40, 30, 20, 10)


# ============================================================
# TASK 4: COUNT REPEATED VALUES
# Topic: count()
# ============================================================

numbers = (10, 20, 10, 30, 10, 40, 20, 50)

# Count how many times each value appears.
count_10 = numbers.count(10)
count_20 = numbers.count(20)
count_50 = numbers.count(50)

print("\nTASK 4: COUNT REPEATED VALUES")

print("10 appears:", count_10)
print("20 appears:", count_20)
print("50 appears:", count_50)

# Expected output:
#
# 10 appears: 3
# 20 appears: 2
# 50 appears: 1


# ============================================================
# TASK 5: FIND ELEMENT POSITIONS
# Topic: index()
# ============================================================

subjects = ("Python", "Math", "English", "Statistics", "Computer")

# Find the index of specific values.
python_index = subjects.index("Python")
statistics_index = subjects.index("Statistics")
computer_index = subjects.index("Computer")

print("\nTASK 5: FIND ELEMENT POSITIONS")

print("Python:", python_index)
print("Statistics:", statistics_index)
print("Computer:", computer_index)

# Expected output:
#
# Python: 0
# Statistics: 3
# Computer: 4


# ============================================================
# TASK 6: MEMBERSHIP AND LENGTH ANALYZER
# Topic: len(), in, not in
# ============================================================

technologies = ("Python", "SQL", "Pandas", "NumPy", "Excel")

# 1. Count the total number of elements.
total = len(technologies)

# 2. Check whether Python exists.
python_exists = "Python" in technologies

# 3. Check whether Java is missing.
java_missing = "Java" not in technologies

# 4. Check whether Excel exists.
excel_exists = "Excel" in technologies

print("\nTASK 6: MEMBERSHIP AND LENGTH ANALYZER")

print("Total:", total)
print("Python exists:", python_exists)
print("Java missing:", java_missing)
print("Excel exists:", excel_exists)

# Expected output:
#
# Total: 5
# Python exists: True
# Java missing: True
# Excel exists: True


# ============================================================
# MISTAKES SECTION: EXPLAINED AND CORRECTED
# ============================================================


# ------------------------------------------------------------
# MISTAKE 1: Single-item tuple
# ------------------------------------------------------------

# Your code:
# single = (5,)

# Problem:
# The task requires 100, not 5.

# Correct:
single_tuple = (100,)

# Output:
# (100,)

# IMPORTANT:
# The comma makes it a tuple.
# Without the comma, it is an integer.

example_one = (100)
example_two = (100,)

print("\nSingle value type:", type(example_one))
print("Single-item tuple type:", type(example_two))

# Output:
# Single value type: <class 'int'>
# Single-item tuple type: <class 'tuple'>


# ------------------------------------------------------------
# MISTAKE 2: Invalid slicing syntax
# ------------------------------------------------------------

# Your code:
# fruits[;;-1]

# Problem:
# Python slicing has three parts:
#
# sequence[start:stop:step]
#
# You cannot leave two consecutive colons
# without providing the middle field correctly.

# Correct:
reversed_fruits = fruits[::-1]

print("\nReversed fruits:", reversed_fruits)

# Output:
# ('Grapes', 'Orange', 'Mango', 'Banana', 'Apple')


# ------------------------------------------------------------
# MISTAKE 3: Understanding tuple slicing
# ------------------------------------------------------------

# Your code:
# fruits[2:3]

# Output:
# ('Mango',)

# Explanation:
# Index 2 is included.
# Index 3 is excluded.
# Therefore, only Mango is returned.

# Correct for two elements:
fruit_slice = fruits[2:4]

print("\nFruit slice:", fruit_slice)

# Output:
# ('Mango', 'Orange')


# ------------------------------------------------------------
# MISTAKE 4: Calling index() without an argument
# ------------------------------------------------------------

# Your code:
# tec.index()

# Error:
# TypeError: index expected at least 1 argument, got 0

# Problem:
# index() needs a value to search for.

# Correct:
tec = ("Python", "SQL", "Pandas", "NumPy", "Excel")

print("\nPython position:", tec.index("Python"))
print("Excel position:", tec.index("Excel"))

# Output:
# Python position: 0
# Excel position: 4


# ------------------------------------------------------------
# MISTAKE 5: Counting the wrong value
# ------------------------------------------------------------

# Your code:
# numbers.count(30)

# This is valid Python, but the task asks you to count 50.

# Correct:
count_50 = numbers.count(50)

print("\n50 appears:", count_50)

# Output:
# 50 appears: 1


# ============================================================
# MINI PYTHON HINTS
# ============================================================


# HINT 1: Create a tuple

my_tuple = (10, 20, 30)

# HINT 2: Create a single-item tuple

single = ("Python",)

# HINT 3: Access an item

print(my_tuple[0])     # 10
print(my_tuple[-1])    # 30

# HINT 4: Extract a slice

print(my_tuple[0:2])   # (10, 20)

# HINT 5: Reverse a tuple

print(my_tuple[::-1])  # (30, 20, 10)

# HINT 6: Count a value

print((10, 20, 10).count(10))  # 2

# HINT 7: Find a value's position

print(my_tuple.index(20))     # 1

# HINT 8: Check membership

print(20 in my_tuple)         # True
print(50 not in my_tuple)     # True

# HINT 9: Count tuple elements

print(len(my_tuple))          # 3

# HINT 10: Convert a list into a tuple

my_list = [1, 2, 3]
my_tuple = tuple(my_list)

print(my_tuple)               # (1, 2, 3)


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Tuples are ordered and immutable.
#    You can access and slice them, but cannot replace
#    individual tuple elements directly.

# 2. Indexing retrieves one element.
#    Example: fruits[0]

# 3. Slicing retrieves multiple elements.
#    Example: fruits[1:4]

# 4. count() counts occurrences.
#    Example: numbers.count(10)

# 5. index() finds the first matching position.
#    Example: subjects.index("Python")

# 6. in and not in check membership.
#    Example: "Python" in technologies

# 7. len() counts the number of elements.
#    Example: len(technologies)

# PROFESSIONAL TIP:
# Tuples are useful for fixed collections of data,
# such as coordinates, configuration values,
# database records, and constant categories.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK 7: STUDENT RECORD ANALYZER
#
# Topic:
# Tuple indexing + slicing + count() + index()
# + membership + len()
#
# DATA:

student_record = (
    "Ali",
    "Computer Science",
    85,
    "Spring 2026",
    85,
    "Pass",
    "Pakistan"
)

# REQUIREMENTS:
#
# 1. Extract the student's name using indexing.
#    Store in student_name.
#
# 2. Extract the first three elements using slicing.
#    Store in basic_information.
#
# 3. Count how many times 85 appears.
#    Store in marks_count.
#
# 4. Find the index of "Pass".
#    Store in result_index.
#
# 5. Check whether "Computer Science" exists.
#    Store in subject_exists.
#
# 6. Calculate the total number of record elements.
#    Store in record_length.
#
# 7. Print all six results.
#
# EXPECTED OUTPUT:
#
# Student name: Ali
# Basic information: ('Ali', 'Computer Science', 85)
# Marks count: 2
# Result index: 5
# Subject exists: True
# Record length: 7
#
# RULE:
# Use tuple operations only.
# Do not convert the tuple into a list.
#
# YOUR TURN:
# Solve this task independently.

# ============================================================

student_record = (
    "Ali",
    "Computer Science",
    85,
    "Spring 2026",
    85,
    "Pass",
    "Pakistan"
)

# 1. Extract the student's name using indexing
student_name = student_record[0]

# 2. Extract the first three elements using slicing
basic_information = student_record[:3]

# 3. Count how many times 85 appears
marks_count = student_record.count(85)

# 4. Find the index of "Pass"
result_index = student_record.index("Pass")

# 5. Check whether "Computer Science" exists
subject_exists = "Computer Science" in student_record

# 6. Calculate the total number of elements
record_length = len(student_record)

# 7. Print all six results
print("Student name:", student_name)
print("Basic information:", basic_information)
print("Marks count:", marks_count)
print("Result index:", result_index)
print("Subject exists:", subject_exists)
print("Record length:", record_length)
