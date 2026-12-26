# ============================================================
# TASK 11: STUDENT PERFORMANCE ANALYZER
# Topic: Mixed List Comprehension Techniques
# ============================================================


# STEP 1: ORIGINAL DATA

students = ["ali", "sara", "ahmed", "ayesha", "usman"]
marks = [75, 92, 48, 85, 35]

grades = ["A", "B"]
sections = [1, 2, 3]


# ============================================================
# STEP 2: FORMAT STUDENT NAMES
# Topic: String method + List Comprehension
# ============================================================

formatted_names = [
    student.title()
    for student in students
]

print("Formatted names:")
print(formatted_names)

# Output:
# ['Ali', 'Sara', 'Ahmed', 'Ayesha', 'Usman']


# ============================================================
# STEP 3: FILTER PASSING MARKS
# Topic: Filtering + List Comprehension
# ============================================================

passing_marks = [
    mark
    for mark in marks
    if mark >= 50
]

print("\nPassing marks:")
print(passing_marks)

# Output:
# [75, 92, 85]


# ============================================================
# STEP 4: CREATE PASS / FAIL LABELS
# Topic: Conditional Expression
# ============================================================

results = [
    "Pass" if mark >= 50 else "Fail"
    for mark in marks
]

print("\nResults:")
print(results)

# Output:
# ['Pass', 'Pass', 'Fail', 'Pass', 'Fail']


# ============================================================
# STEP 5: CALCULATE SQUARES OF PASSING MARKS
# Topic: Transformation + Filtering
# ============================================================

passing_mark_squares = [
    mark ** 2
    for mark in marks
    if mark >= 50
]

print("\nPassing mark squares:")
print(passing_mark_squares)

# Output:
# [5625, 8464, 7225]


# ============================================================
# STEP 6: GENERATE EVERY GRADE-SECTION COMBINATION
# Topic: Nested List Comprehension
# ============================================================

grade_combinations = [
    grade + str(section)
    for grade in grades
    for section in sections
]

print("\nGrade combinations:")
print(grade_combinations)

# Output:
# ['A1', 'A2', 'A3', 'B1', 'B2', 'B3']


# ============================================================
# STEP 7: COMPLETE OUTPUT
# ============================================================

# Formatted names:
# ['Ali', 'Sara', 'Ahmed', 'Ayesha', 'Usman']
#
# Passing marks:
# [75, 92, 85]
#
# Results:
# ['Pass', 'Pass', 'Fail', 'Pass', 'Fail']
#
# Passing mark squares:
# [5625, 8464, 7225]
#
# Grade combinations:
# ['A1', 'A2', 'A3', 'B1', 'B2', 'B3']


# ============================================================
# STEP 8: UNDERSTAND YOUR MISTAKES
# ============================================================


# MISTAKE 1: Incorrect condition syntax

# Your code:
# squ = [mar**2 for mar in marks if >= 50]

# Problem:
# You wrote a comparison without specifying the variable.
# Python needs to know which value should be compared.

# Correct:
passing_mark_squares = [
    mar ** 2
    for mar in marks
    if mar >= 50
]

# Remember:
# if variable >= condition


# ------------------------------------------------------------
# MISTAKE 2: Using zip() instead of nested loops
# ------------------------------------------------------------

# Your code:
mass = [x + str(y) for x, y in zip(grades, sections)]

print(mass)

# Output:
# ['A1', 'B2']

# Problem:
# zip() combines corresponding items by position.

# Pairing:
# A + 1 = A1
# B + 2 = B2

# The remaining section 3 has no matching grade.
# zip() stops when the shortest iterable is exhausted.

# Correct:
grade_combinations = [
    grade + str(section)
    for grade in grades
    for section in sections
]

# Output:
# ['A1', 'A2', 'A3', 'B1', 'B2', 'B3']


# ------------------------------------------------------------
# MISTAKE 3: Reversing the zip() variables
# ------------------------------------------------------------

# Your code:
mass = [y + str(x) for y, x in zip(grades, sections)]

# Problem:
# This still uses zip(), so it still creates only
# corresponding pairs.
#
# Changing variable names or their order does not
# generate every possible combination.

# Correct:
grade_combinations = [
    grade + str(section)
    for grade in grades
    for section in sections
]


# ------------------------------------------------------------
# MISTAKE 4: Incorrect multiple iterable syntax
# ------------------------------------------------------------

# Your code:
# mass = [x + str(y) for x, y in grades, sections]

# Problem:
# Python does not accept two separate iterables
# in that position using this syntax.

# Correct nested comprehension:
grade_combinations = [
    grade + str(section)
    for grade in grades
    for section in sections
]


# ------------------------------------------------------------
# MISTAKE 5: Incorrect unpacking
# ------------------------------------------------------------

# Your code:
# mass = [x + str(y) for x, y in (grades, sections)]

# Problem:
# (grades, sections) is a tuple containing TWO lists.
#
# Python tries to unpack each list into x and y.
# But each list contains more than two items.
# This causes ValueError.

# Correct:
# Iterate over each list separately:
grade_combinations = [
    grade + str(section)
    for grade in grades
    for section in sections
]


# ============================================================
# STEP 9: MINI PYTHON HINTS
# ============================================================


# HINT 1: Transform every item

numbers = [1, 2, 3]

doubled = [number * 2 for number in numbers]

# Output:
# [2, 4, 6]


# HINT 2: Filter items

numbers = [10, -5, 20, -3, 30]

positive = [number for number in numbers if number > 0]

# Output:
# [10, 20, 30]


# HINT 3: Conditional expression

marks = [80, 35, 60]

labels = [
    "Pass" if mark >= 50 else "Fail"
    for mark in marks
]

# Output:
# ['Pass', 'Fail', 'Pass']


# HINT 4: Transform only matching items

marks = [35, 75, 92, 48]

squares = [
    mark ** 2
    for mark in marks
    if mark >= 50
]

# Output:
# [5625, 8464]


# HINT 5: Pair corresponding items with zip()

grades = ["A", "B"]
sections = [1, 2]

pairs = [
    grade + str(section)
    for grade, section in zip(grades, sections)
]

# Output:
# ['A1', 'B2']


# HINT 6: Generate every combination with nested loops

grades = ["A", "B"]
sections = [1, 2, 3]

combinations = [
    grade + str(section)
    for grade in grades
    for section in sections
]

# Output:
# ['A1', 'A2', 'A3', 'B1', 'B2', 'B3']


# ============================================================
# STEP 10: BEST WAY ADVICE
# ============================================================

# Learn these five patterns:

# 1. TRANSFORMATION
# [expression for item in iterable]

# 2. FILTERING
# [item for item in iterable if condition]

# 3. CONDITIONAL EXPRESSION
# [value1 if condition else value2 for item in iterable]

# 4. FILTER + TRANSFORMATION
# [expression for item in iterable if condition]

# 5. NESTED COMPREHENSION
# [expression for item1 in iterable1
#             for item2 in iterable2]


# IMPORTANT DIFFERENCE:
#
# zip():
# Combines corresponding items.
#
# Nested comprehension:
# Combines every item from the first iterable
# with every item from the second iterable.
#
# Number of combinations:
# len(grades) * len(sections)
#
# 2 * 3 = 6 combinations


# ============================================================
# STEP 11: ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK 12: PRODUCT INVENTORY PERFORMANCE ANALYZER
#
# Topic:
# Mixed List Comprehension + zip() + Nested Comprehension
#
# DATA:

products = ["laptop", "mouse", "keyboard", "monitor"]

prices = [80000, 1500, 2500, 30000]

quantities = [2, 10, 5, 3]

categories = ["Electronics", "Accessories"]

levels = [1, 2, 3]


# REQUIREMENTS:
#
# 1. Convert all product names into title case.
#    Store in formatted_products.
#
# 2. Select prices greater than or equal to 5000.
#    Store in expensive_prices.
#
# 3. Create price labels:
#    "Expensive" if price >= 5000.
#    "Affordable" otherwise.
#    Store in price_labels.
#
# 4. Calculate every product's total value:
#    price * quantity
#    Use zip().
#    Store in inventory_values.
#
# 5. Generate every category-level combination:
#    Example: Electronics-1
#    Use nested list comprehension.
#    Store in category_levels.
#
# 6. Print all five resulting lists.
#
# EXPECTED OUTPUT:
#
# Formatted products:
# ['Laptop', 'Mouse', 'Keyboard', 'Monitor']
#
# Expensive prices:
# [80000, 30000]
#
# Price labels:
# ['Expensive', 'Affordable', 'Affordable', 'Expensive']
#
# Inventory values:
# [160000, 15000, 12500, 90000]
#
# Category levels:
# ['Electronics-1', 'Electronics-2', 'Electronics-3',
#  'Accessories-1', 'Accessories-2', 'Accessories-3']
#
# RULE:
# Use list comprehension for all five requirements.
# Use zip() only for the product-price-quantity calculation.
# Do not use normal for loops.
#
# YOUR TURN: Write the solution yourself.

# ============================================================


# ============================================================
# TASK: PRODUCT AND INVENTORY ANALYZER
# Topics: List comprehension + zip() + nested comprehension
# ============================================================

# 1. Original data
products = ["laptop", "mouse", "keyboard", "monitor"]

prices = [80000, 1500, 2500, 30000]

quantities = [2, 10, 5, 3]

categories = ["Electronics", "Accessories"]

levels = [1, 2, 3]


# 2. Convert product names into title case
formatted_products = [product.title() for product in products]


# 3. Select prices >= 5000
expensive_prices = [price for price in prices if price >= 5000]


# 4. Create price labels
price_labels = [
    "Expensive" if price >= 5000 else "Affordable"
    for price in prices
]


# 5. Calculate inventory values using zip()
inventory_values = [
    price * quantity
    for price, quantity in zip(prices, quantities)
]


# 6. Generate category-level combinations
category_levels = [
    category + "-" + str(level)
    for category in categories
    for level in levels
]


# 7. Display all results
print("Formatted products:", formatted_products)
print("Expensive prices:", expensive_prices)
print("Price labels:", price_labels)
print("Inventory values:", inventory_values)
print("Category levels:", category_levels)
