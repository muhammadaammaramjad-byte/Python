# ============================================================
# TASK 9: STUDENT MARKS TABLE
# Topic: Nested loops + lists + indexing
# ============================================================


# STEP 1: CREATE THE LISTS

students = ["Ali", "Sara", "Ahmed"]

subjects = ["Python", "Math", "English"]

marks = [
    [85, 90, 78],
    [92, 88, 95],
    [75, 80, 82]
]


# STEP 2: USE NESTED LOOPS

# Outer loop: visit every student.
for i in range(len(students)):

    # Print the student's name.
    print(f"{students[i]}:")

    # Inner loop: visit every subject.
    for j in range(len(subjects)):

        # Get the corresponding mark.
        student_mark = marks[i][j]

        # Print subject and mark.
        print(f"{subjects[j]}: {student_mark}")

    # Add an empty line between students.
    print()


# ============================================================
# EXPECTED OUTPUT:
# ============================================================

# Ali:
# Python: 85
# Math: 90
# English: 78
#
# Sara:
# Python: 92
# Math: 88
# English: 95
#
# Ahmed:
# Python: 75
# Math: 80
# English: 82


# ============================================================
# UNDERSTANDING THE DATA STRUCTURE
# ============================================================

# STUDENTS:
#
# Index 0 -> Ali
# Index 1 -> Sara
# Index 2 -> Ahmed
#
#
# SUBJECTS:
#
# Index 0 -> Python
# Index 1 -> Math
# Index 2 -> English
#
#
# MARKS:
#
# Index 0 -> [85, 90, 78]  -> Ali's marks
# Index 1 -> [92, 88, 95]  -> Sara's marks
# Index 2 -> [75, 80, 82]  -> Ahmed's marks
#
#
# IMPORTANT:
#
# marks[i][j]
#
# First index [i] selects the student's marks list.
# Second index [j] selects the subject's mark.
#
# Example:
#
# marks[0][0] = 85  -> Ali's Python mark
# marks[0][1] = 90  -> Ali's Math mark
# marks[0][2] = 78  -> Ali's English mark
#
# marks[1][0] = 92  -> Sara's Python mark
# marks[1][1] = 88  -> Sara's Math mark
# marks[1][2] = 95  -> Sara's English mark


# ============================================================
# STEP-BY-STEP EXECUTION
# ============================================================

# FIRST STUDENT:
#
# i = 0
# students[i] = "Ali"
#
# Inner loop:
# j = 0 -> subjects[0] = Python
#          marks[0][0] = 85
#
# j = 1 -> subjects[1] = Math
#          marks[0][1] = 90
#
# j = 2 -> subjects[2] = English
#          marks[0][2] = 78
#
#
# SECOND STUDENT:
#
# i = 1
# students[i] = "Sara"
#
# Inner loop:
# j = 0 -> Python: 92
# j = 1 -> Math: 88
# j = 2 -> English: 95
#
#
# THIRD STUDENT:
#
# i = 2
# students[i] = "Ahmed"
#
# Inner loop:
# j = 0 -> Python: 75
# j = 1 -> Math: 80
# j = 2 -> English: 82


# ============================================================
# MISTAKES SECTION
# ============================================================

# MISTAKE 1: USING A THIRD LOOP FOR MARKS
#
# YOUR CODE:
#
# for student in students:
#     print()
#     print(f"{student}:")
#     for subject in subjects:
#         for mark in marks:
#             print(f"{subject}: {mark}")
#
# WHY IS THIS WRONG?
#
# The loop:
#     for mark in marks:
#
# visits ALL THREE STUDENTS' MARKS LISTS
# for EVERY subject.
#
# It does not know which student's marks
# should match the current subject.
#
# CORRECTED:
#
# for i in range(len(students)):
#     print(f"{students[i]}:")
#     for j in range(len(subjects)):
#         print(f"{subjects[j]}: {marks[i][j]}")
#     print()


# MISTAKE 2: NOT MATCHING THE CORRECT INDEX
#
# WRONG:
# print(f"{subject}: {marks[0][0]}")
#
# WHY?
# marks[0][0] always selects Ali's Python mark.
# It does not change when the student or subject changes.
#
# CORRECT:
# marks[i][j]
#
# The indexes change automatically with the loops.


# MISTAKE 3: CONFUSING A LIST WITH AN INDIVIDUAL MARK
#
# marks[0] gives:
# [85, 90, 78]
#
# marks[0][0] gives:
# 85
#
# marks[0][1] gives:
# 90
#
# marks[0][2] gives:
# 78
#
# Remember:
# One index selects a student's complete marks list.
# Two indexes select one individual mark.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Understand this relationship:
#
# students[i] -> current student
# subjects[j] -> current subject
# marks[i][j] -> corresponding mark
#
# A nested loop is useful because:
#
# Outer loop:
# Selects one student.
#
# Inner loop:
# Visits all subjects for that student.
#
# DATA RELATIONSHIP:
#
# Student index i
#       |
#       v
# Marks row marks[i]
#       |
#       v
# Subject index j
#       |
#       v
# Individual mark marks[i][j]
#
# This is a common technique when working with
# tabular data and two-dimensional lists.


# ============================================================
# ONE NEW PRACTICE TASK
# ============================================================

# TASK 10: PRODUCT INVENTORY TABLE
#
# Topic: Nested loops + lists + indexing
#
# Set:
#
# products = ["Laptop", "Mouse", "Keyboard"]
#
# stores = ["Store A", "Store B", "Store C"]
#
# stock = [
#     [10, 15, 8],
#     [25, 30, 20],
#     [12, 18, 14]
# ]
#
# REQUIREMENTS:
#
# 1. Use nested loops.
# 2. Print each product name.
# 3. Print each store and its corresponding stock.
# 4. Use indexes to match the correct values.
#
# EXPECTED OUTPUT:
#
# Laptop:
# Store A: 10
# Store B: 15
# Store C: 8
#
# Mouse:
# Store A: 25
# Store B: 30
# Store C: 20
#
# Keyboard:
# Store A: 12
# Store B: 18
# Store C: 14
#
# HINT:
#
# Outer loop -> products
# Inner loop -> stores
# Stock value -> stock[i][j]
#
# Write the solution yourself.
# ============================================================

# 1. DATA
products = ["Laptop", "Mouse", "Keyboard"]

stores = ["Store A", "Store B", "Store C"]

stock = [
    [10, 15, 8],
    [25, 30, 20],
    [12, 18, 14]
]

# 2. OUTER LOOP: Visit each product.
for i in range(len(products)):

    # Print the current product name.
    print(f"{products[i]}:")

    # 3. INNER LOOP: Visit each store.
    for j in range(len(stores)):

        # Get the stock for this product and store.
        market = stock[i][j]

        # Print the store name and corresponding stock.
        print(f"{stores[j]}: {market}")

    # Add an empty line after each product.
    print()
