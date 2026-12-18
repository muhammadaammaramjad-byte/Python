
# ==================================================
# TASK 8: STUDENT MARKS
# Topic: zip()
# ==================================================


# 1. ORIGINAL CODE

students = ["Ali", "Sara", "Ahmed"]
marks = [85, 92, 78]

for i, box in zip(students, marks, start=1):
    print(i, box)


# ==================================================
# 2. MISTAKES SECTION
# ==================================================

# Mistake 1: zip() does not support start=1.
#
# Incorrect:
# zip(students, marks, start=1)
#
# Error:
# TypeError: zip() got an unexpected keyword argument 'start'
#
# Explanation:
# enumerate() supports start=1.
# zip() does not have a start parameter.
#
# Correction:
# zip(students, marks)


# Mistake 2: Variable names are not descriptive.
#
# Original:
# for i, box in zip(students, marks):
#
# Problem:
# i and box do not clearly explain their values.
#
# Better:
# for name, mark in zip(students, marks):


# ==================================================
# 3. POLISHED VERSION (BEST)
# ==================================================

students = ["Ali", "Sara", "Ahmed"]
marks = [85, 92, 78]

for name, mark in zip(students, marks):
    print(f"{name}: {mark}")


# Expected Output:
# Ali: 85
# Sara: 92
# Ahmed: 78


# ==================================================
# 4. UNDERSTANDING zip()
# ==================================================

# zip() combines corresponding items
# from multiple iterables.

students = ["Ali", "Sara", "Ahmed"]
marks = [85, 92, 78]

print(list(zip(students, marks)))


# Output:
# [('Ali', 85), ('Sara', 92), ('Ahmed', 78)]


# ==================================================
# 5. HOW zip() WORKS
# ==================================================

# First pair:  ('Ali', 85)
# Second pair: ('Sara', 92)
# Third pair:  ('Ahmed', 78)

for name, mark in zip(students, marks):
    print(f"{name}: {mark}")


# ==================================================
# 6. BONUS: NUMBER + NAME + MARKS
# ==================================================

# If you also need numbering, combine enumerate() and zip().

for number, (name, mark) in enumerate(
    zip(students, marks), start=1
):
    print(f"{number}. {name}: {mark}")


# Expected Output:
# 1. Ali: 85
# 2. Sara: 92
# 3. Ahmed: 78


# ==================================================
# 7. IMPORTANT CONCEPTS
# ==================================================

# zip()       = Combines corresponding items.
# students    = First iterable.
# marks       = Second iterable.
# name        = Student name.
# mark        = Student mark.
# enumerate() = Adds numbering.
# start=1     = Starts numbering from 1.


# ==================================================
# 8. BEST WAY ADVICE
# ==================================================

# 1. Use zip() to combine two or more lists.
# 2. Use meaningful variable names.
# 3. Use f-strings for clean output.
# 4. Remember zip() stops at the shortest iterable
#    by default.
# 5. Use enumerate(zip(...)) if you need numbering.
# 6. Do not confuse enumerate() and zip().


# ==================================================
# 9. FINAL CHALLENGE
# ==================================================

# Task:
# Create three lists:

# students = ["Ali", "Sara", "Ahmed", "Ayesha"]
# marks = [85, 92, 78, 95]
# grades = ["B", "A", "C", "A"]

# Use zip() to print all three together.

# Expected Output:
# Ali: 85 - Grade B
# Sara: 92 - Grade A
# Ahmed: 78 - Grade C
# Ayesha: 95 - Grade A

# Rules:
# 1. Use zip().
# 2. Use meaningful variable names.
# 3. Use an f-string.
# 4. Do not use indexes or range().
