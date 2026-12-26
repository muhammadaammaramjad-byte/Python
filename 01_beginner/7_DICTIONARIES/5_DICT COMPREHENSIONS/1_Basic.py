# ============================================================
# PYTHON INTERMEDIATE PRACTICE
# TOPIC: DICTIONARY COMPREHENSIONS
# ============================================================

# BASIC SYNTAX:
#
# new_dict = {key: value for item in iterable}
#
# WITH .items():
# new_dict = {
#     new_key: new_value
#     for key, value in old_dict.items()
# }
#
# WITH CONDITION:
# new_dict = {
#     key: value
#     for key, value in old_dict.items()
#     if condition
# }
#
# WITH CONDITIONAL VALUE:
# new_dict = {
#     key: "A" if condition else "B"
#     for key, value in old_dict.items()
# }


# ============================================================
# TASK 1: CREATE A DICTIONARY FROM PAIRS
# Topic: Basic dictionary comprehension
# ============================================================

course_pairs = [
    ("Python", 85),
    ("SQL", 90),
    ("Statistics", 88),
    ("Pandas", 92)
]

# A list contains tuples.
# Each tuple contains two values: course and score.
#
# Unpack each tuple into key and value.

course_scores = {
    key: value
    for key, value in course_pairs
}

print("TASK 1: COURSE SCORES")
print(course_scores)

# OUTPUT:
# {
#     'Python': 85,
#     'SQL': 90,
#     'Statistics': 88,
#     'Pandas': 92
# }

# INTERNAL WORKING:
#
# First iteration:
# key = "Python"
# value = 85
# Result: {"Python": 85}
#
# Second iteration:
# key = "SQL"
# value = 90
# Result: {"Python": 85, "SQL": 90}
#
# Python repeats this process for every tuple.
#
# IMPORTANT:
# course_pairs is a LIST, not a dictionary.
# Therefore, use:
# for key, value in course_pairs
#
# Do not use:
# course_pairs.items()


# ============================================================
# TASK 2: DOUBLE PRODUCT PRICES
# Topic: Transform dictionary values
# ============================================================

product_prices = {
    "Laptop": 50000,
    "Mouse": 1500,
    "Keyboard": 2500,
    "Monitor": 30000
}

# .items() gives key-value pairs.
# Keep the product name and double its price.

doubled_prices = {
    product: price * 2
    for product, price in product_prices.items()
}

print("\nTASK 2: DOUBLED PRICES")
print(doubled_prices)

print("ORIGINAL PRICES")
print(product_prices)

# OUTPUT:
# {
#     'Laptop': 100000,
#     'Mouse': 3000,
#     'Keyboard': 5000,
#     'Monitor': 60000
# }
#
# ORIGINAL:
# {
#     'Laptop': 50000,
#     'Mouse': 1500,
#     'Keyboard': 2500,
#     'Monitor': 30000
# }

# INTERNAL WORKING:
#
# product = "Laptop"
# price = 50000
#
# product: price * 2
# "Laptop": 100000
#
# The comprehension creates a NEW dictionary.
# The original dictionary remains unchanged.
#
# Remember:
# price * 2 means numerical multiplication.
# "Laptop" * 2 means string repetition.


# ============================================================
# TASK 3: FILTER PASSING STUDENTS
# Topic: Conditional comprehension
# ============================================================

student_marks = {
    "Ali": 85,
    "Sara": 92,
    "Ahmed": 42,
    "Usman": 78,
    "Ayesha": 35,
    "Hamza": 66
}

# Keep only students whose marks are at least 50.

passed_students = {
    name: mark
    for name, mark in student_marks.items()
    if mark >= 50
}

print("\nTASK 3: PASSING STUDENTS")
print(passed_students)

# Count the passing students.
passing_count = len(passed_students)

print("Passing Students:", passing_count)

# OUTPUT:
# {
#     'Ali': 85,
#     'Sara': 92,
#     'Usman': 78,
#     'Hamza': 66
# }
#
# Passing Students: 4

# INTERNAL WORKING:
#
# Ali:    85 >= 50 -> True  -> Include
# Sara:   92 >= 50 -> True  -> Include
# Ahmed:  42 >= 50 -> False -> Skip
# Usman:  78 >= 50 -> True  -> Include
# Ayesha: 35 >= 50 -> False -> Skip
# Hamza:  66 >= 50 -> True  -> Include
#
# The if condition filters records.
# False records are not inserted into the new dictionary.


# ============================================================
# TASK 4: INVERT EMPLOYEE RECORDS
# Topic: Inverting dictionaries
# ============================================================

employee_roles = {
    "Ali": "Analyst",
    "Sara": "Developer",
    "Ahmed": "Engineer",
    "Usman": "Manager"
}

# Swap original values and keys.

role_employees = {
    role: employee
    for employee, role in employee_roles.items()
}

print("\nTASK 4: INVERTED EMPLOYEE RECORDS")
print(role_employees)

# OUTPUT:
# {
#     'Analyst': 'Ali',
#     'Developer': 'Sara',
#     'Engineer': 'Ahmed',
#     'Manager': 'Usman'
# }

# INTERNAL WORKING:
#
# Original:
# "Ali": "Analyst"
#
# Inverted:
# "Analyst": "Ali"
#
# WHY UNIQUE VALUES MATTER:
#
# Dictionary keys must be unique.
# If two employees have the same role:
#
# {"Ali": "Developer", "Sara": "Developer"}
#
# Inverting produces:
# {"Developer": "Sara"}
#
# The second value overwrites the first.
#
# Therefore, simple inversion works without losing records
# when all original values are unique.


# ============================================================
# TASK 5: GENERATE NUMBER SQUARES
# Topic: range() + comprehension
# ============================================================

# range(1, 11) produces 1 through 10.
# The ending value 11 is excluded.

squares = {
    number: number ** 2
    for number in range(1, 11)
}

print("\nTASK 5: NUMBER SQUARES")
print(squares)

# OUTPUT:
# {
#     1: 1,
#     2: 4,
#     3: 9,
#     4: 16,
#     5: 25,
#     6: 36,
#     7: 49,
#     8: 64,
#     9: 81,
#     10: 100
# }

# INTERNAL WORKING:
#
# number = 1 -> 1 ** 2 = 1
# number = 2 -> 2 ** 2 = 4
# number = 3 -> 3 ** 2 = 9
#
# ** means exponentiation.
# number ** 2 means number squared.
#
# Your earlier range(10) was also correct,
# but it generates 0 through 9, not 1 through 10.


# ============================================================
# TASK 6: GENERATE EVEN NUMBER RECORDS
# Topic: Range + filtering
# ============================================================

even_cubes = {
    number: number ** 3
    for number in range(1, 21)
    if number % 2 == 0
}

print("\nTASK 6: EVEN NUMBER CUBES")
print(even_cubes)

# OUTPUT:
# {
#     2: 8,
#     4: 64,
#     6: 216,
#     8: 512,
#     10: 1000,
#     12: 1728,
#     14: 2744,
#     16: 4096,
#     18: 5832,
#     20: 8000
# }

# INTERNAL WORKING:
#
# number % 2 calculates the remainder.
#
# 2 % 2 = 0 -> Even
# 3 % 2 = 1 -> Odd
# 4 % 2 = 0 -> Even
#
# The condition:
# if number % 2 == 0
#
# includes only even numbers.
#
# ** 3 calculates the cube:
# 2 ** 3 = 8
# 4 ** 3 = 64
#
# Note:
# Your earlier variable named cube used ** 2.
# That calculates squares, not cubes.


# ============================================================
# TASK 7: CONVERT TEMPERATURE VALUES
# Topic: Transform dictionary values
# ============================================================

celsius_temperatures = {
    "Monday": 20,
    "Tuesday": 25,
    "Wednesday": 18,
    "Thursday": 30,
    "Friday": 22
}

# Fahrenheit formula:
# F = (C * 9 / 5) + 32

fahrenheit_temperatures = {
    day: (celsius * 9 / 5) + 32
    for day, celsius in celsius_temperatures.items()
}

print("\nTASK 7: FAHRENHEIT TEMPERATURES")
print(fahrenheit_temperatures)

# OUTPUT:
# {
#     'Monday': 68.0,
#     'Tuesday': 77.0,
#     'Wednesday': 64.4,
#     'Thursday': 86.0,
#     'Friday': 71.6
# }

# INTERNAL WORKING:
#
# Monday:
# (20 * 9 / 5) + 32
# 180 / 5 + 32
# 36 + 32 = 68.0
#
# Wednesday:
# (18 * 9 / 5) + 32
# 162 / 5 + 32
# 32.4 + 32 = 64.4
#
# Notice:
# This task transforms every value.
# There is no if condition because all days are included.


# ============================================================
# TASK 8: FILTER AND TRANSFORM SALARIES
# Topic: Conditional transformation
# ============================================================

employee_salaries = {
    "Ali": 45000,
    "Sara": 75000,
    "Ahmed": 38000,
    "Usman": 90000,
    "Ayesha": 65000
}

# Keep salaries >= 60000.
# Increase qualifying salaries by 10%.

senior_salaries = {
    employee: salary * 1.10
    for employee, salary in employee_salaries.items()
    if salary >= 60000
}

print("\nTASK 8: SENIOR SALARIES")
print(senior_salaries)

# OUTPUT:
# {
#     'Sara': 82500.0,
#     'Usman': 99000.0,
#     'Ayesha': 71500.0
# }

# INTERNAL WORKING:
#
# Sara:
# 75000 * 1.10 = 82500
#
# Usman:
# 90000 * 1.10 = 99000
#
# Ayesha:
# 65000 * 1.10 = 71500
#
# Ali and Ahmed are excluded because their salaries
# are below 60000.
#
# WHY 1.10?
#
# 100% original salary + 10% increase = 110%.
# 110 / 100 = 1.10
#
# Alternative:
# salary + (salary * 0.10)
#
# IMPORTANT:
# The condition filters the original salary.
# The expression transforms the included salary.


# ============================================================
# TASK 9: CREATE WORD LENGTH DICTIONARY
# Topic: Transforming list data
# ============================================================

words = [
    "Python",
    "Statistics",
    "SQL",
    "Pandas",
    "MachineLearning",
    "NumPy"
]

word_lengths = {
    word: len(word)
    for word in words
}

print("\nTASK 9: WORD LENGTHS")
print(word_lengths)

# OUTPUT:
# {
#     'Python': 6,
#     'Statistics': 10,
#     'SQL': 3,
#     'Pandas': 6,
#     'MachineLearning': 15,
#     'NumPy': 5
# }

# INTERNAL WORKING:
#
# word = "Python"
# len(word) = 6
#
# word = "Statistics"
# len(word) = 10
#
# The word becomes the dictionary key.
# Its length becomes the dictionary value.
#
# IMPORTANT:
# words is a list of strings.
# You do not need .items() because there are no
# dictionary key-value pairs to unpack.
#
# Correct:
# for word in words
#
# Incorrect:
# for key, value in words


# ============================================================
# TASK 10: CREATE A GRADE CLASSIFICATION
# Topic: Conditional value expressions
# ============================================================

student_marks = {
    "Ali": 92,
    "Sara": 76,
    "Ahmed": 48,
    "Usman": 85,
    "Ayesha": 63
}

# Conditional expression:
#
# value_if_true if condition else value_if_false
#
# Multiple conditions can be chained.

student_grades = {
    name: (
        "A" if mark >= 90
        else "B" if mark >= 80
        else "C" if mark >= 70
        else "D" if mark >= 50
        else "F"
    )
    for name, mark in student_marks.items()
}

print("\nTASK 10: STUDENT GRADES")
print(student_grades)

# OUTPUT:
# {
#     'Ali': 'A',
#     'Sara': 'C',
#     'Ahmed': 'F',
#     'Usman': 'B',
#     'Ayesha': 'D'
# }

# INTERNAL WORKING:
#
# Ali = 92
# 92 >= 90 -> True -> "A"
#
# Sara = 76
# 76 >= 90 -> False
# 76 >= 80 -> False
# 76 >= 70 -> True -> "C"
#
# Ahmed = 48
# All conditions are False -> "F"
#
# Usman = 85
# 85 >= 90 -> False
# 85 >= 80 -> True -> "B"
#
# Ayesha = 63
# 63 >= 90 -> False
# 63 >= 80 -> False
# 63 >= 70 -> False
# 63 >= 50 -> True -> "D"
#
# IMPORTANT:
# Conditions are checked from left to right.
# Once one is True, Python selects its result.
#
# This is an expression, not a normal if/elif statement.


# ============================================================
# COMPLETE OUTPUT SUMMARY
# ============================================================

"""
TASK 1:
{'Python': 85, 'SQL': 90, 'Statistics': 88, 'Pandas': 92}

TASK 2:
{'Laptop': 100000, 'Mouse': 3000,
 'Keyboard': 5000, 'Monitor': 60000}

TASK 3:
{'Ali': 85, 'Sara': 92, 'Usman': 78, 'Hamza': 66}
Passing Students: 4

TASK 4:
{'Analyst': 'Ali', 'Developer': 'Sara',
 'Engineer': 'Ahmed', 'Manager': 'Usman'}

TASK 5:
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25,
 6: 36, 7: 49, 8: 64, 9: 81, 10: 100}

TASK 6:
{2: 8, 4: 64, 6: 216, 8: 512, 10: 1000,
 12: 1728, 14: 2744, 16: 4096, 18: 5832, 20: 8000}

TASK 7:
{'Monday': 68.0, 'Tuesday': 77.0,
 'Wednesday': 64.4, 'Thursday': 86.0, 'Friday': 71.6}

TASK 8:
{'Sara': 82500.0, 'Usman': 99000.0, 'Ayesha': 71500.0}

TASK 9:
{'Python': 6, 'Statistics': 10, 'SQL': 3,
 'Pandas': 6, 'MachineLearning': 15, 'NumPy': 5}

TASK 10:
{'Ali': 'A', 'Sara': 'C', 'Ahmed': 'F',
 'Usman': 'B', 'Ayesha': 'D'}
"""


# ============================================================
# YOUR ACTUAL MISTAKES: EXPLAINED AND CORRECTED
# ============================================================

# ------------------------------------------------------------
# MISTAKE 1: MISSING COMMA BETWEEN UNPACKING VARIABLES
# ------------------------------------------------------------

# Your incorrect code:
#
# box = {
#     product: price * 2
#     for product price in prices.items()
# }
#
# ERROR:
# SyntaxError: 'in' expected after for-loop variables
#
# REASON:
# Python needs two separate variables.
# A comma separates the variables being unpacked.
#
# CORRECT:
#
# box = {
#     product: price * 2
#     for product, price in prices.items()
# }
#
# REMEMBER:
# for key, value in dictionary.items()


# ------------------------------------------------------------
# MISTAKE 2: WRONG VARIABLE NAME
# ------------------------------------------------------------

# Your incorrect code:
#
# student_mark.items()
#
# But your actual dictionary was:
# student_marks
#
# ERROR:
# NameError: name 'student_mark' is not defined
#
# REASON:
# Python variable names must match exactly.
# student_mark and student_marks are different names.
#
# CORRECT:
#
# student_marks.items()


# ------------------------------------------------------------
# MISTAKE 3: USING .items() ON A LIST
# ------------------------------------------------------------

# Your incorrect code:
#
# course_pairs.items()
#
# ERROR:
# AttributeError: 'list' object has no attribute 'items'
#
# REASON:
# .items() is a dictionary method.
# course_pairs is a list containing tuples.
#
# CORRECT:
#
# box = {
#     key: value
#     for key, value in course_pairs
# }
#
# RULE:
# Dictionary -> .items()
# List of tuples -> direct unpacking


# ------------------------------------------------------------
# MISTAKE 4: SWAPPING THE WRONG VARIABLES
# ------------------------------------------------------------

# Your incorrect code:
#
# box = {
#     key: value ** 2
#     for value, key in product_prices.items()
# }
#
# REASON:
# .items() returns:
# ("Laptop", 50000)
#
# But you unpacked it as:
# value = "Laptop"
# key = 50000
#
# Then value ** 2 tried to square a string.
#
# ERROR:
# TypeError: unsupported operand type(s) for ** or pow()
#
# CORRECT:
#
# box = {
#     key: value ** 2
#     for key, value in product_prices.items()
# }
#
# BETTER HABIT:
# Use descriptive variable names:
# product, price


# ------------------------------------------------------------
# MISTAKE 5: FORGETTING .items() WHEN UNPACKING
# ------------------------------------------------------------

# Your incorrect code:
#
# pass_s = {
#     key: value
#     for key, value in student_marks
#     if value >= 50
# }
#
# ERROR:
# ValueError: too many values to unpack (expected 2)
#
# REASON:
# Iterating over a dictionary directly returns keys only.
#
# Example:
# for item in student_marks:
#     print(item)
#
# Output:
# Ali
# Sara
# Ahmed
# Usman
#
# CORRECT:
#
# pass_s = {
#     key: value
#     for key, value in student_marks.items()
#     if value >= 50
# }


# ------------------------------------------------------------
# MISTAKE 6: USING THE WRONG POWER OPERATOR
# ------------------------------------------------------------

# Your earlier code:
#
# cube = {
#     x: x ** 2
#     for x in range(10)
# }
#
# This creates squares, not cubes.
#
# Correct square:
# x ** 2
#
# Correct cube:
# x ** 3
#
# Example:
# 3 ** 2 = 9
# 3 ** 3 = 27


# ------------------------------------------------------------
# MISTAKE 7: MIXING UP KEYS AND VALUES
# ------------------------------------------------------------

# Your code:
#
# box = {
#     value ** 2
#     for value, key in product_prices.items()
# }
#
# REASON:
# You unpacked the price into key and product into value.
# Therefore, value was a string such as "Laptop".
#
# Also, a comprehension without key: value creates a SET,
# not a dictionary.
#
# CORRECT:
#
# box = {
#     product: price ** 2
#     for product, price in product_prices.items()
# }
#
# DICTIONARY:
# {key: value for ...}
#
# SET:
# {value for ...}


# ------------------------------------------------------------
# MISTAKE 8: USING max() ON AN INTEGER
# ------------------------------------------------------------

# Your incorrect code:
#
# value * (1 + 10 / max(value))
#
# ERROR:
# TypeError: 'int' object is not iterable
#
# REASON:
# max() expects an iterable or multiple arguments.
# value is already an integer.
#
# For example:
# max(90000)  # Incorrect
#
# Correct examples:
# max([45000, 75000, 90000])
# max(employee_salaries.values())
#
# But you do not need max() to increase a salary by 10%.
#
# Correct:
#
# salary * 1.10


# ------------------------------------------------------------
# MISTAKE 9: INCORRECT PERCENTAGE CALCULATION
# ------------------------------------------------------------

# Your attempt:
#
# value * (1 + 10 / value)
#
# REASON:
# You divided 10 by the salary.
# That adds 10 currency units, not 10 percent.
#
# Example:
# 45000 * (1 + 10 / 45000)
# = 45010
#
# Correct:
#
# salary * (1 + 10 / 100)
#
# Or:
#
# salary * 1.10


# ------------------------------------------------------------
# MISTAKE 10: UNPACKING WORDS AS PAIRS
# ------------------------------------------------------------

# Your incorrect code:
#
# box = {
#     len(value)
#     for key, value in words
# }
#
# ERROR:
# ValueError: too many values to unpack (expected 2)
#
# REASON:
# Each item in words is a string, not a key-value pair.
#
# CORRECT:
#
# word_lengths = {
#     word: len(word)
#     for word in words
# }


# ------------------------------------------------------------
# MISTAKE 11: INVALID CONDITIONAL EXPRESSION
# ------------------------------------------------------------

# Your attempt:
#
# {
#     key: value
#     for key, value in student_marks.items()
#     "A" if value >= 90
#     "B" elif value >= 80
# }
#
# REASON:
# You mixed normal if/elif statement syntax
# with dictionary comprehension syntax.
#
# A conditional expression has this structure:
#
# RESULT_IF_TRUE if CONDITION else RESULT_IF_FALSE
#
# CORRECT:
#
# student_grades = {
#     name: (
#         "A" if mark >= 90
#         else "B" if mark >= 80
#         else "C" if mark >= 70
#         else "D" if mark >= 50
#         else "F"
#     )
#     for name, mark in student_marks.items()
# }
#
# ALSO:
# Your code used student_narks instead of student_marks.
# That is another variable-name typo.


# ============================================================
# MINI HINTS: HOW TO THINK IN PYTHON
# ============================================================

# HINT 1: IDENTIFY THE DATA TYPE FIRST
#
# type(course_pairs)       -> list
# type(product_prices)     -> dict
# type(words)              -> list
#
# Your data type determines how you iterate.


# HINT 2: UNDERSTAND WHAT ITERATION RETURNS
#
# for item in my_dict:
#     # item is a key
#
# for key, value in my_dict.items():
#     # key and value are unpacked
#
# for item in my_list:
#     # item is one list element
#
# for key, value in my_list_of_tuples:
#     # each tuple is unpacked


# HINT 3: READ COMPREHENSIONS IN THIS ORDER
#
# {key: value for item in iterable if condition}
#
# 1. What do I want to create? -> key: value
# 2. Where does the data come from? -> iterable
# 3. Which records should stay? -> condition
#
# This makes long comprehensions easier to understand.


# HINT 4: DISTINGUISH THREE OPERATIONS
#
# TRANSFORMATION:
# {key: value * 2 for key, value in data.items()}
#
# FILTERING:
# {key: value for key, value in data.items() if value > 50}
#
# CONDITIONAL VALUE:
# {key: "Pass" if value >= 50 else "Fail"
#  for key, value in data.items()}


# HINT 5: USE TEMPORARY VARIABLES FOR COMPLEX LOGIC
#
# If a comprehension becomes difficult to understand,
# first write the same logic using a normal for loop.
#
# Once you understand the loop, convert it into
# dictionary comprehension.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Practise these five patterns until you can recognize them:
#
# 1. CREATE:
#    {key: value for key, value in pairs}
#
# 2. TRANSFORM:
#    {key: value * 2 for key, value in data.items()}
#
# 3. FILTER:
#    {key: value for key, value in data.items()
#     if value >= 50}
#
# 4. GENERATE:
#    {x: x ** 2 for x in range(1, 11)}
#
# 5. CLASSIFY:
#    {key: "Pass" if value >= 50 else "Fail"
#     for key, value in data.items()}
#
# Professional advice:
# Do not try to memorize ten separate solutions.
# Understand these five reusable patterns.
# Most dictionary comprehension problems are combinations
# of creation, transformation, filtering, and classification.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK: DATA SCIENCE STUDENT PERFORMANCE ANALYZER
#
# Given:

student_data = {
    "Ali": {"Python": 85, "SQL": 72, "Statistics": 90},
    "Sara": {"Python": 95, "SQL": 88, "Statistics": 92},
    "Ahmed": {"Python": 45, "SQL": 55, "Statistics": 48},
    "Usman": {"Python": 78, "SQL": 82, "Statistics": 75},
    "Ayesha": {"Python": 91, "SQL": 94, "Statistics": 89}
}

# REQUIREMENTS:
#
# 1. Create student_averages using dictionary comprehension.
#    Calculate each student's average marks.
#
# 2. Create high_performers using dictionary comprehension.
#    Include students whose average is >= 80.
#
# 3. Create student_results using dictionary comprehension.
#    Assign:
#       Average >= 90 -> "Excellent"
#       Average >= 80 -> "Good"
#       Average >= 50 -> "Pass"
#       Otherwise     -> "Fail"
#
# 4. Create rounded_averages using dictionary comprehension.
#    Round each average to 2 decimal places.
#
# 5. Print all four dictionaries.
#
# RULES:
# - Use .items() when iterating through dictionaries.
# - Use nested dictionary values correctly.
# - Use at least three dictionary comprehensions.
# - Do not manually calculate individual students' averages.
#
# THINK STEP BY STEP:
#
# First:
# How can you access one student's marks?
#
# Second:
# How can you calculate the average?
#
# Third:
# How can you filter students by their average?
#
# Fourth:
# How can you classify each average?
#
# Fifth:
# How can you round the result?
#
# Complete this task independently.