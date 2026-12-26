# ============================================================
# 1. BASIC LIST COMPREHENSION
# ============================================================

numbers = [1, 2, 3, 4, 5]

# Create a new list containing the square of each number.
squares = [x ** 2 for x in numbers]

print(squares)

# OUTPUT:
# [1, 4, 9, 16, 25]


# ============================================================
# 2. THE SAME RESULT USING A NORMAL FOR LOOP
# ============================================================

squares = []

for x in numbers:

    # Calculate the square and store it.
    squares.append(x ** 2)

print(squares)

# OUTPUT:
# [1, 4, 9, 16, 25]

# COMPARISON:
#
# List comprehension:
# squares = [x ** 2 for x in numbers]
#
# Normal loop:
# squares = []
# for x in numbers:
#     squares.append(x ** 2)
#
# Both produce the same result.


# ============================================================
# 3. UNDERSTANDING PRINT() INSIDE AND OUTSIDE THE LOOP
# ============================================================

squares = []

for x in numbers:

    squares.append(x ** 2)

    # This runs during every iteration.
    print(x)

# This runs after the loop finishes.
print(squares)

# OUTPUT:
# 1
# 2
# 3
# 4
# 5
# [1, 4, 9, 16, 25]

# IMPORTANT:
#
# Indented code inside the loop runs repeatedly.
# Code outside the loop runs after the loop finishes.


# ============================================================
# 4. USING range() IN LIST COMPREHENSION
# ============================================================

# Generate numbers from 0 to 4.
numbers = [x for x in range(5)]

print(numbers)

# OUTPUT:
# [0, 1, 2, 3, 4]


# Square numbers from 0 to 4.
squares = [x ** 2 for x in range(5)]

print(squares)

# OUTPUT:
# [0, 1, 4, 9, 16]


# Multiply each number by 2.
doubled = [x * 2 for x in range(5)]

print(doubled)

# OUTPUT:
# [0, 2, 4, 6, 8]


# ============================================================
# 5. FILTERING WITH IF
# ============================================================

numbers = [2, 5, 8, 11, 14, 17, 20]

# Keep only numbers greater than 10.
larger_numbers = [x for x in numbers if x > 10]

print(larger_numbers)

# OUTPUT:
# [11, 14, 17, 20]

# STRUCTURE:
#
# [expression for item in iterable if condition]
#
# The condition decides whether an item is included.
# If the condition is False, the item is skipped.


# ============================================================
# 6. IF-ELSE INSIDE LIST COMPREHENSION
# ============================================================

numbers = [2, 5, 8, 11, 14, 17, 20]

# Label each number as even or odd.
labels = [
    "even" if x % 2 == 0 else "odd"
    for x in numbers
]

print(labels)

# OUTPUT:
# ['even', 'odd', 'even', 'odd', 'even', 'odd', 'even']

# STRUCTURE:
#
# [value_if_true if condition else value_if_false
#  for item in iterable]
#
# IMPORTANT:
# This includes a result for EVERY item.
# It does not filter items out.


# ============================================================
# 7. NESTED LIST COMPREHENSION
# ============================================================

letters = ["A", "B"]
numbers = [1, 2]

# Combine every letter with every number.
combinations = [
    letter + str(number)
    for letter in letters
    for number in numbers
]

print(combinations)

# OUTPUT:
# ['A1', 'A2', 'B1', 'B2']

# UNDERSTANDING THE LOOP ORDER:
#
# First:
# letter = "A"
#     number = 1 -> A1
#     number = 2 -> A2
#
# Second:
# letter = "B"
#     number = 1 -> B1
#     number = 2 -> B2
#
# NORMAL LOOP EQUIVALENT:
#
# combinations = []
#
# for letter in letters:
#     for number in numbers:
#         combinations.append(letter + str(number))


# ============================================================
# 8. MULTIPLICATION USING LIST COMPREHENSION
# ============================================================

numbers = [1, 2, 3, 4, 5, 6]

# Double every number.
doubled = [x * 2 for x in numbers]

print(doubled)

# OUTPUT:
# [2, 4, 6, 8, 10, 12]


# Square every number.
squares = [x ** 2 for x in numbers]

print(squares)

# OUTPUT:
# [1, 4, 9, 16, 25, 36]


# ============================================================
# 9. FILTER EVEN NUMBERS
# ============================================================

numbers = range(1, 21)

# Keep only even numbers.
even_numbers = [
    x for x in numbers
    if x % 2 == 0
]

print(even_numbers)

# OUTPUT:
# [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]


# FILTER ODD NUMBERS.
odd_numbers = [
    x for x in numbers
    if x % 2 != 0
]

print(odd_numbers)

# OUTPUT:
# [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]


# ============================================================
# 10. FILTER STUDENT MARKS
# ============================================================

marks = [35, 78, 49, 90, 55, 42, 88]

# Keep marks greater than or equal to 50.
passing_marks = [
    mark for mark in marks
    if mark >= 50
]

print(passing_marks)

# OUTPUT:
# [78, 90, 55, 88]

# IMPORTANT:
# Use marks as the iterable, not numbers.
# Your earlier numbers variable contained 1 to 20.
# None of those values was greater than or equal to 50.


# ============================================================
# 11. INCREASE MARKS USING IF-ELSE
# ============================================================

marks = [35, 78, 49, 90, 55, 42, 88]

# Increase passing marks by 5.
# Keep failing marks unchanged.

updated_marks = [
    mark + 5 if mark >= 50 else mark
    for mark in marks
]

print(updated_marks)

# OUTPUT:
# [35, 83, 49, 95, 60, 42, 93]

# LOGIC:
#
# 35 -> condition False -> keep 35
# 78 -> condition True  -> 78 + 5 = 83
# 49 -> condition False -> keep 49
# 90 -> condition True  -> 90 + 5 = 95
#
# Notice:
# This creates a NEW list.
# It does not modify the original marks list.


# ============================================================
# 12. FILTER AND TRANSFORM TOGETHER
# ============================================================

marks = [35, 78, 49, 90, 55, 42, 88]

# First filter passing marks.
# Then increase each selected mark by 5.

updated_passing_marks = [
    mark + 5
    for mark in marks
    if mark >= 50
]

print(updated_passing_marks)

# OUTPUT:
# [83, 95, 60, 93]

# DIFFERENCE:
#
# IF-ELSE:
# [mark + 5 if mark >= 50 else mark for mark in marks]
#
# Keeps every item.
#
# IF FILTER:
# [mark + 5 for mark in marks if mark >= 50]
#
# Keeps only items satisfying the condition.


# ============================================================
# 13. COMMON MISTAKES: EXPLANATION AND CORRECTION
# ============================================================

# MISTAKE 1:
# larger_number = [x for x in number if x > 10]
#
# PROBLEM:
# Variable name is number, but your list is numbers.
#
# CORRECT:
# larger_numbers = [x for x in numbers if x > 10]


# MISTAKE 2:
# com = [x, str(y) for x in number for y in letter]
#
# PROBLEM:
# A comprehension needs one expression before its for clause.
# You provided two separate expressions.
#
# CORRECT:
# com = [str(x) + y for x in number for y in letter]
#
# Or:
# com = [y + str(x) for y in number for x in letter]
#
# Choose the order according to the desired output.


# MISTAKE 3:
# x + str(y)
#
# PROBLEM:
# x is an integer and str(y) is a string.
# Python cannot directly add an integer and a string.
#
# CORRECT:
# str(x) + y
#
# OR:
# x + int(y)  # Only if y represents a valid integer.


# MISTAKE 4:
# num = [x for x in numbers if x % 2 == 0 "even" x]
#
# PROBLEM:
# Incorrect syntax.
# You mixed filtering with conditional expressions.
#
# FILTER CORRECTLY:
# num = [x for x in numbers if x % 2 == 0]
#
# CONDITIONAL EXPRESSION CORRECTLY:
# num = ["even" if x % 2 == 0 else "odd" for x in numbers]


# MISTAKE 5:
# num = [x if x >= 50]
#
# PROBLEM:
# This is an incomplete conditional expression.
# An if-else expression requires else.
#
# CORRECT FILTER:
# num = [x for x in marks if x >= 50]
#
# CORRECT IF-ELSE:
# num = [x if x >= 50 else 0 for x in marks]


# MISTAKE 6:
# num = [x += 1 if x >= 50]
#
# PROBLEM:
# += is an assignment statement.
# Assignment statements cannot be used as the expression
# in a list comprehension like this.
#
# CORRECT:
# num = [x + 1 if x >= 50 else x for x in marks]


# MISTAKE 7:
# num = [x for x in numbers if x >= 50]
#
# PROBLEM:
# Your numbers list contained values from 1 to 20.
# Therefore, the result was an empty list.
#
# CORRECT:
# num = [x for x in marks if x >= 50]
#
# Always check which list you are processing.


# ============================================================
# 14. MINI HINTS
# ============================================================

# Transform:
# [x ** 2 for x in numbers]

# Filter:
# [x for x in numbers if x > 10]

# IF-ELSE:
# ["even" if x % 2 == 0 else "odd" for x in numbers]

# Filter + transform:
# [x * 2 for x in numbers if x > 5]

# Nested:
# [x + str(y) for x in letters for y in numbers]

# Normal loop:
# result = []
# for x in numbers:
#     result.append(x ** 2)


# ============================================================
# 15. BEST WAY ADVICE
# ============================================================

# Learn these three structures separately first.

# A. TRANSFORM:
# [expression for item in iterable]

# B. FILTER:
# [expression for item in iterable if condition]

# C. IF-ELSE:
# [value1 if condition else value2 for item in iterable]
#
# Once you understand these three structures,
# nested comprehensions become easier.