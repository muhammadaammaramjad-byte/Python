# ============================================================
# TASK 8: CREATE MULTIPLICATION RESULTS
# Topic: Nested List Comprehension
# ============================================================

# STEP 1: DATA
numbers = [1, 2, 3]
multipliers = [10, 20, 30]


# STEP 2: POLISHED SOLUTION
# Multiply every number by every multiplier.

products = [
    number * multiplier
    for number in numbers
    for multiplier in multipliers
]

print("Multiplication results:", products)


# ============================================================
# STEP 3: UNDERSTAND HOW THE NESTED LOOPS WORK
# ============================================================

# The list comprehension above is equivalent to:

products = []

for number in numbers:               # Outer loop
    for multiplier in multipliers:   # Inner loop
        result = number * multiplier
        products.append(result)

print("Using normal loops:", products)


# ============================================================
# STEP 4: EXPECTED OUTPUT
# ============================================================

# Multiplication results:
# [10, 20, 30, 20, 40, 60, 30, 60, 90]

# Using normal loops:
# [10, 20, 30, 20, 40, 60, 30, 60, 90]


# ============================================================
# STEP 5: EXECUTION BREAKDOWN
# ============================================================

# First outer-loop iteration:
# number = 1
#
# Inner loop:
# 1 * 10 = 10
# 1 * 20 = 20
# 1 * 30 = 30
#
# Results: [10, 20, 30]


# Second outer-loop iteration:
# number = 2
#
# Inner loop:
# 2 * 10 = 20
# 2 * 20 = 40
# 2 * 30 = 60
#
# Results: [10, 20, 30, 20, 40, 60]


# Third outer-loop iteration:
# number = 3
#
# Inner loop:
# 3 * 10 = 30
# 3 * 20 = 60
# 3 * 30 = 90
#
# Final results:
# [10, 20, 30, 20, 40, 60, 30, 60, 90]


# ============================================================
# STEP 6: UNDERSTAND THE SYNTAX
# ============================================================

# General structure:
#
# [expression for item1 in iterable1 for item2 in iterable2]
#
# In this task:
#
# expression  = number * multiplier
# item1       = number
# iterable1   = numbers
# item2       = multiplier
# iterable2   = multipliers
#
# IMPORTANT:
# The outer loop comes first.
# The inner loop comes second.


# ============================================================
# STEP 7: YOUR MISTAKES — EXPLAINED AND CORRECTED
# ============================================================

# MISTAKE 1: Typo in the variable name

# Incorrect:
# num = [num * multi for multi in multipers]

# Problem:
# multipers does not exist.
# Your actual variable is named multipliers.

# Correct:
# products = [
#     number * multiplier
#     for number in numbers
#     for multiplier in multipliers
# ]


# MISTAKE 2: Using an undefined variable

# Incorrect:
# num = [num * multi for multi in multipliers]

# Problem:
# num is the name of the result variable you are creating.
# It is not an individual number from your numbers list.

# Correct:
# Use "number" as the loop variable:
#
# [number * multiplier
#  for number in numbers
#  for multiplier in multipliers]


# MISTAKE 3: Multiplying a list instead of an individual number

# Incorrect:
# num = [numbers * multi for multi in multipliers]

# Problem:
# numbers is the entire list: [1, 2, 3].
# Multiplying a list by an integer repeats the list.
#
# For example:
# [1, 2, 3] * 2
# [1, 2, 3, 1, 2, 3]

# Correct:
# Use number, which represents one item at a time.


# MISTAKE 4: Multiplying an individual number by a list

# Incorrect:
# num = [numb * multipliers for numb in numbers]

# Problem:
# numb is an integer.
# multipliers is an entire list.
# This repeats the list instead of multiplying matching values.

# Correct:
# Iterate through both lists:
#
# [numb * multi
#  for numb in numbers
#  for multi in multipliers]


# MISTAKE 5: Using the power operator instead of multiplication

# Incorrect:
# num = [numbers ** multi for multi in multipliers]

# Problem:
# ** means exponentiation (power).
# * means multiplication.
#
# Example:
# 2 * 3  = 6
# 2 ** 3 = 8

# Correct:
# number * multiplier

# Also remember:
# You cannot use ** directly between a list and an integer.


# ============================================================
# STEP 8: MINI PYTHON HINTS
# ============================================================

# 1. A list stores multiple values:
numbers = [1, 2, 3]

# 2. A for loop gets one item at a time:
for number in numbers:
    print(number)

# 3. Nested loops combine every item from two lists:
for number in numbers:
    for multiplier in multipliers:
        print(number, multiplier)

# 4. Multiplication uses:
result = 2 * 10

# 5. append() adds one result to a list:
products = []
products.append(20)

# 6. Nested list comprehension can replace both loops:
products = [
    number * multiplier
    for number in numbers
    for multiplier in multipliers
]


# ============================================================
# STEP 9: BEST WAY ADVICE
# ============================================================

# Think in this order:
#
# 1. Which list should the outer loop use?
#    numbers
#
# 2. Which list should the inner loop use?
#    multipliers
#
# 3. What calculation should happen?
#    number * multiplier
#
# 4. Where should the result go?
#    products
#
# 5. How many results should be generated?
#    3 numbers * 3 multipliers = 9 results
#
# PROFESSIONAL TIP:
# Use meaningful variable names.
# "number" and "multiplier" are clearer than "numb" and "multi".
#
# Remember:
# The order of the loops determines the order of the results.


# ============================================================
# STEP 10: ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK 9: PRODUCT PRICE SCALING ANALYZER
#
# Topic:
# Nested list comprehension + multiplication
#
# Set:
#
# prices = [100, 200, 300]
# quantities = [2, 3, 4]
#
# Requirements:
#
# 1. Use nested list comprehension.
# 2. Multiply every price by every quantity.
# 3. Store all results in total_values.
# 4. Print the final list.
# 5. Do not use normal for loops.
#
# Expected output:
#
# [200, 300, 400,
#  400, 600, 800,
#  600, 900, 1200]
#
# YOUR TURN:
# Write the list comprehension yourself.
# ============================================================


# 1. Original data
prices = [100, 200, 300]
quantities = [2, 3, 4]

# 2. Multiply every price by every quantity
total_values = [
    price * quantity
    for price in prices
    for quantity in quantities
]

# 3. Display final results
print("Total values:", total_values)
