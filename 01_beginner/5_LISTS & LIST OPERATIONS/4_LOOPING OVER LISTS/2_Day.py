# ============================================================
# TASK 6: CALCULATE INDIVIDUAL PRICES
# Topic: zip() + multiplication
# ============================================================

products = ["Laptop", "Mouse", "Keyboard"]
quantities = [2, 5, 3]
prices = [80000, 1500, 2500]

# zip() combines corresponding items from all three lists.
for product, quantity, price in zip(products, quantities, prices):

    # Calculate the total cost for each product.
    subtotal = quantity * price

    print(f"{product}: {subtotal}")


# OUTPUT:
# Laptop: 160000
# Mouse: 7500
# Keyboard: 7500


# ============================================================
# TASK 7: FIND ITEMS AT EVEN INDEXES
# Topic: enumerate() + if condition
# ============================================================

numbers = [10, 20, 30, 40, 50, 60, 70]

# enumerate() provides both index and value.
for index, value in enumerate(numbers):

    # Check whether the index is divisible by 2.
    if index % 2 == 0:
        print(value)


# OUTPUT:
# 10
# 30
# 50
# 70

# INDEX OVERVIEW:
# Index 0 -> 10  (even)
# Index 1 -> 20  (odd)
# Index 2 -> 30  (even)
# Index 3 -> 40  (odd)
# Index 4 -> 50  (even)
# Index 5 -> 60  (odd)
# Index 6 -> 70  (even)


# ============================================================
# TASK 8: FIND THE HIGHEST MARK WITH ITS STUDENT
# Topic: enumerate() + comparison
# ============================================================

students = ["Ali", "Sara", "Ahmed", "Ayesha"]
marks = [85, 92, 78, 95]

# Start with the first student's mark and name.
highest_mark = marks[0]
top_student = students[0]

# Loop through marks with their indexes.
for index, mark in enumerate(marks):

    # Update the highest mark if a larger mark is found.
    if mark > highest_mark:

        highest_mark = mark

        # Use the same index to find the student's name.
        top_student = students[index]

print("Top student:", top_student)
print("Highest mark:", highest_mark)


# OUTPUT:
# Top student: Ayesha
# Highest mark: 95


# ============================================================
# TASK 9: COMPARE TWO LISTS
# Topic: zip() + conditional
# ============================================================

list1 = [10, 20, 30, 40]
list2 = [10, 25, 30, 50]

# zip() combines corresponding values.
for value1, value2 in zip(list1, list2):

    if value1 == value2:
        print("Match")

    else:
        print("Different")


# OUTPUT:
# Match
# Different
# Match
# Different


# ============================================================
# TASK 10: BUILD A LIST WITH enumerate()
# Topic: enumerate() + title() + append()
# ============================================================

names = ["ali", "sara", "ahmed", "ayesha"]

# Create an empty list to store formatted names.
formatted_names = []

# enumerate() gives each name an index and a value.
for index, name in enumerate(names):

    # Convert the current name into title case.
    formatted_name = name.title()

    # Add the formatted string to the new list.
    formatted_names.append(formatted_name)

print(formatted_names)


# OUTPUT:
# ['Ali', 'Sara', 'Ahmed', 'Ayesha']


# ============================================================
# MISTAKES: EXPLANATION AND CORRECTION
# ============================================================

# MISTAKE 1:
# for pro, qua pri in zip(products, quantities, prices):
#
# PROBLEM:
# Missing comma between qua and pri.
#
# CORRECT:
# for pro, qua, pri in zip(products, quantities, prices):
#
# HINT:
# Each item produced by zip() must be unpacked into
# the same number of variables.


# MISTAKE 2:
# name.append(formatted_names)
#
# PROBLEM:
# name is a string, for example "ali".
# Strings do not have the list method append().
#
# CORRECT:
# formatted_names.append(name.title())
#
# REMEMBER:
# list.append(value)
# The list is on the left side of the dot.


# MISTAKE 3:
# index.append(formatted_names)
#
# PROBLEM:
# index is an integer, such as 0 or 1.
# Integers do not have append().
#
# CORRECT:
# formatted_names.append(name.title())


# MISTAKE 4:
# if index == name:
#
# PROBLEM:
# index is an integer.
# name is a string.
# Comparing them does not help build the new list.
#
# CORRECT:
# formatted_name = name.title()
# formatted_names.append(formatted_name)


# MISTAKE 5:
# if index != 0:
#
# PROBLEM:
# This condition skips the first name.
# The task requires all names to be included.
#
# CORRECT:
# Do not use this condition.
# Process every name in the loop.


# MISTAKE 6:
# print("Differnet")
#
# PROBLEM:
# Spelling mistake.
#
# CORRECT:
# print("Different")


# MISTAKE 7:
# top_s was not initialized before the loop.
#
# PROBLEM:
# Your code works with the given data because a higher mark
# is found. But if no higher mark is found, top_s may not
# exist.
#
# BETTER:
# top_student = students[0]
# highest_mark = marks[0]


# ============================================================
# MINI HINTS: HOW TO THINK IN PYTHON
# ============================================================

# 1. zip()
# Use when you need corresponding items from multiple lists.
#
# for name, mark in zip(students, marks):
#     print(name, mark)


# 2. enumerate()
# Use when you need both the position and the value.
#
# for index, value in enumerate(numbers):
#     print(index, value)


# 3. append()
# Use to add one item to the end of a list.
#
# result = []
# result.append("Python")


# 4. title()
# Use to capitalize the first letter of each word.
#
# name = "ali ahmed"
# print(name.title())
# Output: Ali Ahmed


# 5. Modulo (%)
# Use to check whether a number is even or odd.
#
# if number % 2 == 0:
#     print("Even")


# 6. Accumulator
# Use a variable to keep updating a total.
#
# total = 0
# for price in prices:
#     total += price


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Before writing a loop, identify these three things:
#
# 1. INPUT:
#    Which data am I processing?
#
# 2. OPERATION:
#    What should Python do with each item?
#
# 3. OUTPUT:
#    Where should the result be stored or displayed?
#
# For Task 10:
#
# INPUT:
# names = ["ali", "sara", "ahmed", "ayesha"]
#
# OPERATION:
# name.title()
#
# OUTPUT STORAGE:
# formatted_names.append(formatted_name)
#
# The most important idea:
# Call append() on the list that stores your results,
# not on the individual string or integer.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# Task 11: Product Sales Performance Analyzer
# Topic: zip() + enumerate() + conditions + append()
# ============================================================

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
quantities = [2, 10, 5, 3, 4]
prices = [80000, 1500, 2500, 30000, 12000]

# REQUIREMENTS:
#
# 1. Use enumerate() with start=1 to display numbered products.
#
# 2. Use zip() to combine products, quantities, and prices.
#
# 3. Calculate each product's revenue:
#    quantity * price
#
# 4. Calculate the total revenue using an accumulator.
#    Do not use sum().
#
# 5. Create an empty list called high_value_products.
#
# 6. Add product names to that list when their revenue
#    is greater than or equal to 50000.
#
# 7. Create another empty list called low_value_products.
#
# 8. Add product names when their revenue is below 10000.
#
# 9. Print the total revenue and both result lists.
#
# EXPECTED OUTPUT:
#
# PRODUCT SALES:
# 1. Laptop: 160000
# 2. Mouse: 15000
# 3. Keyboard: 12500
# 4. Monitor: 90000
# 5. Printer: 48000
#
# Total revenue: 325500
#
# High-value products: ['Laptop', 'Monitor']
# Low-value products: []
#
# IMPORTANT:
# Write the solution yourself.
# Try to combine the concepts without copying Task 6–10.