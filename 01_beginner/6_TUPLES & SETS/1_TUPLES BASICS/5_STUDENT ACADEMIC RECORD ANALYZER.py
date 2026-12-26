# ==================================================
# TASK 11: NESTED TUPLE STUDENT PERFORMANCE ANALYZER
# Topics:
# Indexing, Slicing, Nested Tuples, Loops,
# max(), len(), count(), index(), Membership, +
# ==================================================


# STEP 1: Create the nested tuple

students = (
    ("Ali", 85, 90, 78),
    ("Sara", 92, 88, 95),
    ("Ahmed", 65, 70, 65),
    ("Ayesha", 95, 90, 98)
)


# STEP 2: Extract Sara's complete record

sara_record = students[1]


# STEP 3: Extract Ayesha's marks

# students[-1] selects Ayesha's complete record.
# [1:] skips the name and extracts all marks.

ayesha_marks = students[-1][1:]


# STEP 4: Count the total student records

student_count = len(students)


# STEP 5: Extract all student names into a new tuple

names = tuple(student[0] for student in students)


# STEP 6: Find the highest mark for each student

for student in students:

    name = student[0]
    marks = student[1:]

    highest_mark = max(marks)

    print(f"{name}'s highest mark: {highest_mark}")


# STEP 7: Check whether Ahmed exists in names

ahmed_exists = "Ahmed" in names


# STEP 8: Combine a new student record with original records

new_student = ("Usman", 80, 85, 90)

updated_students = (new_student,) + students


# STEP 9: Count how many times 90 appears

numbers = (85, 90, 78, 90, 95, 90)

count_90 = numbers.count(90)


# STEP 10: Find the first index of 95

marks_data = (85, 90, 78, 95, 90, 98)

index_95 = marks_data.index(95)


# ==================================================
# DISPLAY ALL RESULTS
# ==================================================

print("\n========== STUDENT RECORD ANALYSIS ==========")

print("Sara's record:", sara_record)

print("Ayesha's marks:", ayesha_marks)

print("Student count:", student_count)

print("Names:", names)

print("Ahmed exists:", ahmed_exists)

print("Updated student records:", updated_students)

print("Count of 90:", count_90)

print("Index of 95:", index_95)


# ==================================================
# EXPECTED OUTPUT
# ==================================================

# Ali's highest mark: 90
# Sara's highest mark: 95
# Ahmed's highest mark: 70
# Ayesha's highest mark: 98
#
# ========== STUDENT RECORD ANALYSIS ==========
#
# Sara's record: ('Sara', 92, 88, 95)
# Ayesha's marks: (95, 90, 98)
# Student count: 4
# Names: ('Ali', 'Sara', 'Ahmed', 'Ayesha')
# Ahmed exists: True
# Updated student records:
# (('Usman', 80, 85, 90),
#  ('Ali', 85, 90, 78),
#  ('Sara', 92, 88, 95),
#  ('Ahmed', 65, 70, 65),
#  ('Ayesha', 95, 90, 98))
# Count of 90: 3
# Index of 95: 3


# ==================================================
# 2. UNDERSTAND NESTED TUPLE INDEXING
# ==================================================

# Outer tuple:
#
# students[0] -> ("Ali", 85, 90, 78)
# students[1] -> ("Sara", 92, 88, 95)
# students[2] -> ("Ahmed", 65, 70, 65)
# students[3] -> ("Ayesha", 95, 90, 98)
#
# Inner tuple:
#
# students[1][0] -> "Sara"
# students[1][1] -> 92
# students[1][2] -> 88
# students[1][3] -> 95
#
# Two indexes:
# First index  -> selects a student record.
# Second index -> selects an element inside that record.


# ==================================================
# 3. UNDERSTAND SLICING
# ==================================================

# Complete Ayesha record:
print(students[-1])

# Output:
# ('Ayesha', 95, 90, 98)

# Ayesha's marks:
print(students[-1][1:])

# Output:
# (95, 90, 98)


# ==================================================
# 4. UNDERSTAND LOOPS + max()
# ==================================================

# This loop visits each student record.

for student in students:

    # Extract the student's name.
    name = student[0]

    # Extract the student's marks.
    marks = student[1:]

    # Find the highest mark.
    highest = max(marks)

    print(name, highest)

# Python processes:
#
# 1. Ali    -> (85, 90, 78) -> 90
# 2. Sara   -> (92, 88, 95) -> 95
# 3. Ahmed  -> (65, 70, 65) -> 70
# 4. Ayesha -> (95, 90, 98) -> 98


# ==================================================
# 5. UNDERSTAND MEMBERSHIP IN NESTED TUPLES
# ==================================================

# Incorrect for searching inside nested records:
# "Ahmed" in students
#
# Result: False
#
# Reason:
# The outer tuple contains four inner tuples.
# "Ahmed" is not a direct element of the outer tuple.

# Correct approach 1: Search inside the names tuple.

print("Ahmed" in names)

# True

# Correct approach 2: Search inside a specific record.

print("Ahmed" in students[2])

# True


# ==================================================
# 6. UNDERSTAND count() AND index()
# ==================================================

# count(value):
# Counts occurrences of a value.

numbers = (85, 90, 78, 90, 95, 90)

print(numbers.count(90))

# Output: 3


# index(value):
# Finds the first position of a value.

marks_data = (85, 90, 78, 95, 90, 98)

print(marks_data.index(95))

# Output: 3


# ==================================================
# 7. UNDERSTAND TUPLE CONCATENATION
# ==================================================

new_student = ("Usman", 80, 85, 90)

# Why use (new_student,) instead of new_student?
#
# new_student is already a tuple.
# The comma makes a one-element outer tuple
# containing the complete student record.

updated_students = (new_student,) + students

print(updated_students)


# ==================================================
# 8. YOUR MISTAKES: EXPLAINED AND CORRECTED
# ==================================================

# MISTAKE 1: students.count()
#
# Incorrect:
# students.count()
#
# Error:
# TypeError
#
# Reason:
# count() requires a value to search for.
#
# Correct:
print(students.count(("Sara", 92, 88, 95)))


# MISTAKE 2: Searching for Ahmed in the wrong place
#
# Incorrect:
# "Ahmed" in students
#
# Result: False
#
# Correct:
print("Ahmed" in names)


# MISTAKE 3: Typing studens instead of students
#
# Incorrect:
# "Ahmed" in studens
#
# Reason:
# Variable name spelling mistake.
#
# Correct:
print("Ahmed" in students[2])


# MISTAKE 4: Counting 90 in the wrong tuple
#
# Incorrect:
# students.count(90)
#
# Reason:
# The outer tuple contains inner tuples.
# It does not directly contain the integer 90.
#
# Correct:
numbers = (85, 90, 78, 90, 95, 90)
print(numbers.count(90))


# MISTAKE 5: Counting an integer inside a string
#
# Incorrect:
# students[0][0].count(90)
#
# students[0][0] is "Ali", a string.
# String count() expects a string argument.
#
# Correct:
print(students[0][1:].count(90))


# ==================================================
# 9. MINI HINTS
# ==================================================

# Nested indexing:
# students[1][0]

# Nested slicing:
# students[-1][1:]

# Number of records:
# len(students)

# Create a tuple using comprehension:
# tuple(student[0] for student in students)

# Loop through nested tuples:
# for student in students:

# Extract marks:
# student[1:]

# Highest mark:
# max(student[1:])

# Membership:
# "Ahmed" in names

# Tuple concatenation:
# (new_student,) + students

# Count:
# numbers.count(90)

# Find index:
# marks_data.index(95)


# ==================================================
# 10. BEST WAY ADVICE
# ==================================================

# When working with nested tuples, think in layers:
#
# Layer 1: Outer tuple
#          Contains student records.
#
# Layer 2: Inner tuple
#          Contains name and marks.
#
# Layer 3: Individual values
#          Name, mark 1, mark 2, mark 3.
#
# First select the correct record.
# Then select the correct value.
#
# Example:
#
# students[1][0]
#
# students[1] selects Sara's record.
# [0] selects Sara's name.


# ==================================================
# 11. ONE PROFESSIONAL TESTING TASK
# ==================================================

# TASK: PRODUCT PERFORMANCE ANALYZER
#
# Set:
#
# products = (
#     ("Laptop", 80000, 5, 4),
#     ("Mouse", 1500, 20, 5),
#     ("Keyboard", 3500, 10, 4),
#     ("Monitor", 25000, 8, 5)
# )
#
# Requirements:
#
# 1. Extract the complete Mouse record.
# 2. Extract Monitor's price and quantities using slicing.
# 3. Count the total number of products.
# 4. Extract all product names into a new tuple.
# 5. Find the highest price using a loop and max().
# 6. Check whether "Keyboard" exists in the names tuple.
# 7. Add this new product to the beginning:
#    ("Headphones", 5000, 12, 5)
# 8. Count how many times 5 appears in:
#    (4, 5, 3, 5, 5, 4, 5)
# 9. Find the first index of 3500 in:
#    (1500, 3500, 80000, 3500, 25000)
#
# Try solving all requirements independently.