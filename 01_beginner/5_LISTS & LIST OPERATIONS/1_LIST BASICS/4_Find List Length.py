
# ============================================================
# TASK 4: FIND LIST LENGTH
# Topic: len() + List + Variables
# Difficulty: Beginner
# ============================================================

# REQUIREMENTS:
#
# 1. Create a list named students.
# 2. Find the total number of students using len().
# 3. Store the result in total_students.
# 4. Print the result using a descriptive message.
#
# ------------------------------------------------------------
# SOLUTION
# ------------------------------------------------------------

students = ["Ali", "Sara", "Ahmed", "Ayesha", "Usman"]

# Find the number of items in the list.
total_students = len(students)

# Display the result.
print("Total students:", total_students)


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# Total students: 5


# ------------------------------------------------------------
# UNDERSTANDING len()
# ------------------------------------------------------------

# len() returns the number of items in a collection.
#
# Example:
#
# len(students)
# Result: 5
#
# The list contains five names:
# 1. Ali
# 2. Sara
# 3. Ahmed
# 4. Ayesha
# 5. Usman
#
# Therefore:
# total_students = 5


# ------------------------------------------------------------
# UNDERSTANDING YOUR ORIGINAL CODE
# ------------------------------------------------------------

# Your first approach:
#
# print(len(students))
#
# Output:
# 5
#
# Correct, but it does not store the result in
# the required variable total_students.
#
# Your second approach:
#
# print("Total students:", len(students))
#
# Output:
# Total students: 5
#
# Also correct output, but it still does not store
# the result in total_students.


# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------

# Mistake 1: Using an undefined variable.
#
# print(total_students)
#
# Problem:
# total_students has not been created yet.
#
# Correction:
# total_students = len(students)
# print(total_students)


# Mistake 2: Counting manually.
#
# total_students = 5
#
# Problem:
# This works for this list, but it will not
# automatically update if the list changes.
#
# Better:
# total_students = len(students)


# Mistake 3: Using the wrong variable name.
#
# total_student = len(students)
#
# Problem:
# The task specifically requires total_students.
#
# Correction:
# total_students = len(students)


# ------------------------------------------------------------
# BEST PRACTICE
# ------------------------------------------------------------

# Use len() instead of manually counting list items.
# Store the result when you need to reuse it.

# Example:
#
# students.append("Hassan")
# total_students = len(students)
# print("Total students:", total_students)
#
# Output:
# Total students: 6


# ------------------------------------------------------------
# EXTRA PRACTICE
# ------------------------------------------------------------

# Task:
# Create a list called fruits containing:
# ["Apple", "Banana", "Mango", "Orange"]
#
# Requirements:
# 1. Find its length using len().
# 2. Store the result in total_fruits.
# 3. Print:
#    Total fruits: 4
