# ============================================================
# PYTHON: ITERATION, ENUMERATE, ZIP AND DATA PROCESSING
#
# Topics:
# 1. enumerate()
# 2. Normal for loop
# 3. Accumulator pattern
# 4. sorted() and sort()
# 5. enumerate(start=1)
# 6. zip()
# 7. Multiple-list calculations
# 8. Even numbers and slicing
# 9. len() and modulo
# 10. Conditional filtering with zip()
# ============================================================


# ------------------------------------------------------------
# 1. enumerate() — INDEX + VALUE
# ------------------------------------------------------------

technologies = ["Python", "SQL", "Pandas", "NumPy", "Excel"]

for i, item in enumerate(technologies):
    print(i, item)

# OUTPUT:
# 0 Python
# 1 SQL
# 2 Pandas
# 3 NumPy
# 4 Excel

# EXPLANATION:
# enumerate() provides two values:
# 1. Index
# 2. Item
#
# i    -> index
# item -> actual value
#
# enumerate(technologies) produces pairs:
# (0, "Python")
# (1, "SQL")
# (2, "Pandas")
# (3, "NumPy")
# (4, "Excel")
#
# MINI HINT:
# Use enumerate() when you need both index and value.


# ------------------------------------------------------------
# 2. NORMAL FOR LOOP — VALUE ONLY
# ------------------------------------------------------------

for item in technologies:
    print(item)

# OUTPUT:
# Python
# SQL
# Pandas
# NumPy
# Excel

# EXPLANATION:
# This loop directly retrieves each value.
#
# You do not need enumerate() when you only need the items.
#
# MINI HINT:
# for item in list:
#     print(item)


# ------------------------------------------------------------
# 3. ACCUMULATOR — CALCULATE TOTAL
# ------------------------------------------------------------

prices = [150, 250, 100, 300, 200]

total = 0

for price in prices:
    total += price

print("Total:", total)

# OUTPUT:
# Total: 1000

# EXPLANATION:
# total = 0
# Creates the starting value.
#
# total += price
# Adds the current price to the running total.
#
# EXECUTION TRACE:
#
# Starting total = 0
#
# First iteration:
# 0 + 150 = 150
#
# Second iteration:
# 150 + 250 = 400
#
# Third iteration:
# 400 + 100 = 500
#
# Fourth iteration:
# 500 + 300 = 800
#
# Fifth iteration:
# 800 + 200 = 1000
#
# FINAL TOTAL = 1000
#
# MINI HINT:
# total += value
# is shorthand for:
# total = total + value


# ------------------------------------------------------------
# 4. PRINTING RUNNING TOTAL
# ------------------------------------------------------------

prices = [150, 250, 100, 300, 200]

total = 0

for price in prices:
    total += price
    print(total)

# OUTPUT:
# 150
# 400
# 500
# 800
# 1000

# EXPLANATION:
# print(total) is inside the loop.
# Therefore, Python displays the total after every addition.
#
# If print(total) is outside the loop:
# You only see the final total.
#
# IMPORTANT:
# Indentation changes when a statement executes.


# ------------------------------------------------------------
# 5. sorted() — BUILT-IN FUNCTION
# ------------------------------------------------------------

prices = [150, 250, 100, 300, 200]

sorted_prices = sorted(prices)

print("Original:", prices)
print("Sorted:", sorted_prices)

# OUTPUT:
# Original: [150, 250, 100, 300, 200]
# Sorted: [100, 150, 200, 250, 300]

# EXPLANATION:
# sorted() is a built-in Python function.
#
# Syntax:
# sorted(iterable)
#
# It returns a NEW sorted list.
# The original list remains unchanged.
#
# You do not write:
# prices.sorted()
#
# You write:
# sorted(prices)


# ------------------------------------------------------------
# 6. sort() — LIST METHOD
# ------------------------------------------------------------

prices = [150, 250, 100, 300, 200]

prices.sort()

print(prices)

# OUTPUT:
# [100, 150, 200, 250, 300]

# EXPLANATION:
# sort() belongs to list objects.
#
# Syntax:
# list_name.sort()
#
# It modifies the original list.
#
# CORRECT:
# prices.sort()
#
# WRONG:
# price.sort()     # if price is an integer
#
# MINI HINT:
# sorted(list) -> new sorted list
# list.sort()   -> modifies original list


# ------------------------------------------------------------
# 7. enumerate(start=1) — NUMBERED LIST
# ------------------------------------------------------------

shop = ["Milk", "Bread", "Eggs", "Butter"]

for index, item in enumerate(shop, start=1):
    print(f"{index}. {item}")

# OUTPUT:
# 1. Milk
# 2. Bread
# 3. Eggs
# 4. Butter

# EXPLANATION:
# Normally enumerate() starts at 0.
#
# start=1 changes the starting index to 1.
#
# IMPORTANT:
# This changes the displayed index.
# It does not change the actual list positions.


# ------------------------------------------------------------
# 8. zip() — COMBINE TWO LISTS
# ------------------------------------------------------------

students = ["Ali", "Sara", "Ahmed", "Ayesha"]
marks = [85, 92, 78, 95]

for student, mark in zip(students, marks):
    print(student, mark)

# OUTPUT:
# Ali 85
# Sara 92
# Ahmed 78
# Ayesha 95

# EXPLANATION:
# zip() combines corresponding elements.
#
# First pair:
# ("Ali", 85)
#
# Second pair:
# ("Sara", 92)
#
# Third pair:
# ("Ahmed", 78)
#
# Fourth pair:
# ("Ayesha", 95)
#
# MINI HINT:
# zip(list1, list2)
# Use it when values from different lists belong together.
#
# IMPORTANT:
# Ordinary zip() stops when the shortest iterable ends.


# ------------------------------------------------------------
# 9. zip() — THREE LISTS TOGETHER
# ------------------------------------------------------------

products = ["Laptop", "Mouse", "Keyboard"]
quantities = [2, 5, 3]
prices = [80000, 1500, 2500]

for product, quantity, price in zip(products, quantities, prices):
    print(product, quantity, price)

# OUTPUT:
# Laptop 2 80000
# Mouse 5 1500
# Keyboard 3 2500

# EXPLANATION:
# zip() combines three lists by position.
#
# product    -> product name
# quantity   -> number of items
# price      -> price of one item
#
# Each iteration gets one value from each list.


# ------------------------------------------------------------
# 10. CALCULATE INDIVIDUAL PRODUCT COST
# ------------------------------------------------------------

products = ["Laptop", "Mouse", "Keyboard"]
quantities = [2, 5, 3]
prices = [80000, 1500, 2500]

total = 0

for product, quantity, price in zip(products, quantities, prices):

    subtotal = quantity * price

    print(product, "Subtotal:", subtotal)

    total += subtotal

print("Grand total:", total)

# OUTPUT:
# Laptop Subtotal: 160000
# Mouse Subtotal: 7500
# Keyboard Subtotal: 7500
# Grand total: 175000

# EXPLANATION:
# First product:
# 2 * 80000 = 160000
#
# Second product:
# 5 * 1500 = 7500
#
# Third product:
# 3 * 2500 = 7500
#
# Grand total:
# 160000 + 7500 + 7500 = 175000
#
# IMPORTANT:
# total += subtotal
# adds the calculated product cost.
#
# Do not add product because product is a string.


# ------------------------------------------------------------
# 11. EVEN NUMBERS — CHECK EACH ITEM
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

for number in numbers:
    if number % 2 == 0:
        print("Even:", number)

# OUTPUT:
# Even: 10
# Even: 20
# Even: 30
# Even: 40
# Even: 50
# Even: 60
# Even: 70
# Even: 80

# EXPLANATION:
# The for loop retrieves one number at a time.
#
# number % 2 == 0
# checks whether the current number is divisible by 2.
#
# % is the modulo operator.
# It returns the remainder.
#
# Examples:
# 10 % 2 = 0 -> Even
# 11 % 2 = 1 -> Odd
# 12 % 2 = 0 -> Even


# ------------------------------------------------------------
# 12. SLICING — EVERY SECOND ITEM
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(numbers[::2])

# OUTPUT:
# [10, 30, 50, 70]

# EXPLANATION:
# Slicing syntax:
#
# list[start:stop:step]
#
# numbers[::2]
#
# Start -> beginning
# Stop  -> end
# Step  -> 2
#
# It selects items at index:
# 0, 2, 4, 6
#
# IMPORTANT:
# This selects every second POSITION.
# It does not check whether values are even.


# ------------------------------------------------------------
# 13. EVEN VALUES USING A LOOP
# ------------------------------------------------------------

numbers = [10, 21, 30, 43, 50, 65, 70, 81]

even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print(even_numbers)

# OUTPUT:
# [10, 30, 50, 70]

# EXPLANATION:
# First, create an empty list.
# Then check every number.
# If it is even, append it to the new list.
#
# This is called collection building.
#
# MINI HINT:
# result = []
# for item in data:
#     if condition:
#         result.append(item)


# ------------------------------------------------------------
# 14. len() — CHECK THE NUMBER OF ITEMS
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

length = len(numbers)

print(length)

# OUTPUT:
# 8

# EXPLANATION:
# len() returns the number of elements in a list.
#
# It does not return the last index.
#
# Number of elements = 8
# Last index = 7


# ------------------------------------------------------------
# 15. CHECK WHETHER LIST LENGTH IS EVEN
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

length = len(numbers)

if length % 2 == 0:
    print("List length is even:", length)
else:
    print("List length is odd:", length)

# OUTPUT:
# List length is even: 8

# EXPLANATION:
# Here, you are checking the number of items,
# not the individual values.
#
# len(numbers) = 8
# 8 % 2 = 0
#
# Therefore, the list length is even.
#
# IMPORTANT DIFFERENCE:
# number % 2 -> checks a number's parity.
# len(numbers) % 2 -> checks the list length's parity.


# ------------------------------------------------------------
# 16. FILTER STUDENTS BY MARKS
# ------------------------------------------------------------

students = ["Ali", "Sara", "Ahmed", "Ayesha"]
marks = [85, 92, 78, 95]

for student, mark in zip(students, marks):
    if mark >= 95:
        print(student, mark)

# OUTPUT:
# Ayesha 95

# EXPLANATION:
# zip() combines the student and mark.
#
# mark >= 95
# checks only the numeric mark.
#
# The student's name is printed when the condition is True.


# ------------------------------------------------------------
# 17. BUILD A LIST OF HIGH-SCORING STUDENTS
# ------------------------------------------------------------

students = ["Ali", "Sara", "Ahmed", "Ayesha"]
marks = [85, 92, 78, 95]

high_scorers = []

for student, mark in zip(students, marks):
    if mark >= 90:
        high_scorers.append(student)

print(high_scorers)

# OUTPUT:
# ['Sara', 'Ayesha']

# EXPLANATION:
# We create an empty list.
# We check each student's marks.
# If marks are at least 90, we add the name.
#
# This pattern is useful for filtering real datasets.


# ============================================================
# MISTAKES SECTION — SEPARATE EXPLANATIONS AND CORRECTIONS
# ============================================================

# MISTAKE 1: ACCUMULATOR NOT RESET
#
# YOUR APPROACH:
# total = 0
# for num in prices:
#     total += num
# print(total)
#
# Then you ran the loop again without resetting total.
#
# WHY?
# total already contained 1000.
# The next loop added another 1000.
#
# Result = 2000
#
# CORRECTION:
# total = 0
# for num in prices:
#     total += num
# print(total)
#
# Reset the accumulator before a new calculation.


# MISTAKE 2: USING sort() ON AN INTEGER
#
# WRONG:
# for num in prices:
#     num.sort()
#
# WHY?
# Each num is an integer.
# Integers do not have a sort() method.
#
# CORRECT:
# prices.sort()
#
# Sort the list itself, not each individual number.


# MISTAKE 3: USING sorted() AS A METHOD
#
# WRONG:
# prices.sorted()
#
# WHY?
# sorted() is a built-in function.
# It is not a list method.
#
# CORRECT:
# sorted_prices = sorted(prices)


# MISTAKE 4: ADDING A STRING TO AN INTEGER
#
# WRONG:
# total += product
#
# WHY?
# product is a string, such as "Laptop".
# total is an integer.
#
# CORRECT:
# total += quantity * price
#
# Calculate the numeric subtotal before adding it.


# MISTAKE 5: APPLYING % TO A LIST
#
# WRONG:
# if numbers % 2 == 0:
#
# WHY?
# numbers is a list.
# The modulo operator is being applied to the entire list.
#
# CORRECT:
# for number in numbers:
#     if number % 2 == 0:
#         print(number)
#
# Check each number separately.


# MISTAKE 6: CONFUSING POSITION WITH VALUE
#
# numbers[::2]
#
# WHY?
# This selects values at every second index.
# It does not check if values are even.
#
# CORRECT FOR EVEN VALUES:
# for number in numbers:
#     if number % 2 == 0:
#         print(number)


# MISTAKE 7: COMPARING A TUPLE WITH AN INTEGER
#
# WRONG:
# if (student, mark) >= 95:
#
# WHY?
# (student, mark) is a tuple containing two values.
# You cannot compare that tuple with the integer 95.
#
# CORRECT:
# if mark >= 95:
#     print(student, mark)


# ============================================================
# MINI HINTS — HOW TO THINK IN PYTHON
# ============================================================

# HINT 1: WHEN YOU NEED ONLY VALUES
# for item in data:
#     print(item)
#
# HINT 2: WHEN YOU NEED INDEX AND VALUE
# for index, item in enumerate(data):
#     print(index, item)
#
# HINT 3: WHEN YOU NEED NUMBERED OUTPUT
# for index, item in enumerate(data, start=1):
#     print(index, item)
#
# HINT 4: WHEN YOU NEED TO COMBINE LISTS
# for name, score in zip(names, scores):
#     print(name, score)
#
# HINT 5: WHEN YOU NEED A TOTAL
# total = 0
# for value in numbers:
#     total += value
#
# HINT 6: WHEN YOU NEED TO FILTER DATA
# result = []
# for value in numbers:
#     if condition:
#         result.append(value)
#
# HINT 7: WHEN YOU NEED TO SORT
# sorted(data)  -> new list
# data.sort()   -> changes original
#
# HINT 8: WHEN YOU NEED EVEN NUMBERS
# number % 2 == 0
#
# HINT 9: WHEN YOU NEED LIST LENGTH
# len(data)
#
# HINT 10: WHEN YOU NEED TO COMPARE ZIP VALUES
# Compare the correct variable:
# if score >= 90:
#     print(name)


# ============================================================
# BEST WAY TO WORK THROUGH A PYTHON PROBLEM
# ============================================================

# STEP 1: IDENTIFY YOUR DATA.
# Example: products, quantities, prices.
#
# STEP 2: IDENTIFY THE OPERATION.
# Example: total, search, filter, sort.
#
# STEP 3: CHOOSE THE RIGHT LOOP.
# for item in list
# enumerate(list)
# zip(list1, list2)
#
# STEP 4: INITIALISE VARIABLES.
# total = 0
# result = []
#
# STEP 5: APPLY YOUR CONDITION OR CALCULATION.
# if number % 2 == 0:
#     result.append(number)
#
# STEP 6: DISPLAY THE FINAL RESULT.
# print(result)


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK: STUDENT PERFORMANCE ANALYZER
#
# SCENARIO:
# You have a small student dataset.
# Your job is to analyse student marks.
#
# GIVEN DATA:

students = ["Ali", "Sara", "Ahmed", "Ayesha", "Usman"]
marks = [85, 92, 78, 95, 88]

# REQUIREMENTS:
#
# 1. Use enumerate(start=1) to print each student
#    with a numbered position.
#
# 2. Use zip() to combine student names and marks.
#
# 3. Calculate the total marks using an accumulator.
#
# 4. Calculate the average marks.
#
# 5. Find students with marks >= 90.
#    Store their names in a new list.
#
# 6. Find students with marks < 80.
#    Store their names in another new list.
#
# 7. Use sorted() to create a new ascending
#    list of marks without changing the original.
#
# 8. Print the original marks to confirm
#    that they have not changed.
#
# EXPECTED OUTPUT:
#
# STUDENT LIST:
# 1. Ali
# 2. Sara
# 3. Ahmed
# 4. Ayesha
# 5. Usman
#
# STUDENT MARKS:
# Ali 85
# Sara 92
# Ahmed 78
# Ayesha 95
# Usman 88
#
# Total marks: 438
# Average marks: 87.6
#
# High scorers: ['Sara', 'Ayesha']
# Students below 80: ['Ahmed']
#
# Sorted marks: [78, 85, 88, 92, 95]
# Original marks: [85, 92, 78, 95, 88]
#
# TESTING RULES:
# - Use for loops.
# - Use enumerate().
# - Use zip().
# - Use an accumulator.
# - Use if conditions.
# - Use append().
# - Use sorted().
# - Do not use sum() for the total.
# - Do not use sort() on the original marks.
#
# YOUR GOAL:
# Build the complete solution independently.
# ============================================================