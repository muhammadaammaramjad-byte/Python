
# ============================================================
# TASK 6: EXTRACT NAMES WITH A SPECIFIC LENGTH
# Topic: len() + List Comprehension + Filtering
# Difficulty: Beginner to Intermediate
# ============================================================

# REQUIREMENTS:
#
# 1. Create a list named names.
# 2. Use list comprehension.
# 3. Select names with more than 4 characters.
# 4. Store the selected names in long_names.
# 5. Print the result.


# ------------------------------------------------------------
# SOLUTION
# ------------------------------------------------------------

names = ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"]

# Filter names containing more than 4 characters.
long_names = [name for name in names if len(name) > 4]

# Display the filtered list.
print(long_names)


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# ['Ahmed', 'Usman', 'Ayesha']


# ------------------------------------------------------------
# UNDERSTANDING LIST COMPREHENSION
# ------------------------------------------------------------

# General structure:
#
# new_list = [expression for item in iterable if condition]
#
# Breakdown:
#
# name       -> Current item.
# for name   -> Loop through each name.
# in names   -> Get items from the names list.
# if         -> Check a condition.
# len(name)  -> Count characters in the current name.
# > 4        -> Keep names longer than 4 characters.
#
# Complete expression:
#
# long_names = [name for name in names if len(name) > 4]


# ------------------------------------------------------------
# UNDERSTANDING THE LOOP STEP BY STEP
# ------------------------------------------------------------

# Original list:
#
# names = ["Ali", "Ahmed", "Sara", "Usman", "Ayesha"]
#
# Python checks each name:

# Ali
# len("Ali") = 3
# 3 > 4 -> False
# Excluded.

# Ahmed
# len("Ahmed") = 5
# 5 > 4 -> True
# Included.

# Sara
# len("Sara") = 4
# 4 > 4 -> False
# Excluded.

# Usman
# len("Usman") = 5
# 5 > 4 -> True
# Included.

# Ayesha
# len("Ayesha") = 6
# 6 > 4 -> True
# Included.


# ------------------------------------------------------------
# HOW THE NEW LIST IS BUILT
# ------------------------------------------------------------

# Initially:
#
# long_names = []
#
# After checking each name:
#
# Ahmed  -> ["Ahmed"]
# Usman  -> ["Ahmed", "Usman"]
# Ayesha -> ["Ahmed", "Usman", "Ayesha"]
#
# Final result:
#
# ['Ahmed', 'Usman', 'Ayesha']


# ------------------------------------------------------------
# UNDERSTANDING YOUR ORIGINAL CODE
# ------------------------------------------------------------

# Your attempt:
#
# num = [name for name in names if len(name) > 4]
#
# This is CORRECT!
#
# You successfully:
# 1. Used list comprehension.
# 2. Used len() to count characters.
# 3. Applied the filtering condition.
#
# Your variable name was:
# num
#
# But the task specifically requires:
# long_names
#
# Also, your final REPL expression:
#
# num
#
# Should display the resulting list in the Python REPL.
#
# In a Python script, use:
#
# print(num)


# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------

# Mistake 1: Using >= instead of >.
#
# long_names = [name for name in names if len(name) >= 4]
#
# Problem:
# This also includes "Sara", which has exactly 4 characters.
#
# Correction:
# len(name) > 4


# Mistake 2: Checking the length of the entire list.
#
# long_names = [name for name in names if len(names) > 4]
#
# Problem:
# len(names) checks the number of names, not
# the number of characters in each name.
#
# Correction:
# len(name) > 4


# Mistake 3: Using the wrong output variable.
#
# num = [name for name in names if len(name) > 4]
#
# Problem:
# The task requires the variable long_names.
#
# Correction:
# long_names = [name for name in names if len(name) > 4]


# Mistake 4: Forgetting the filtering condition.
#
# long_names = [name for name in names]
#
# Problem:
# This copies every name instead of filtering.
#
# Correction:
# Add:
# if len(name) > 4


# ------------------------------------------------------------
# SAME TASK USING A NORMAL FOR LOOP
# ------------------------------------------------------------

# This is an alternative way to understand
# what list comprehension does.

long_names_loop = []

for name in names:
    if len(name) > 4:
        long_names_loop.append(name)

print(long_names_loop)

# Output:
# ['Ahmed', 'Usman', 'Ayesha']


# ------------------------------------------------------------
# LIST COMPREHENSION VS NORMAL FOR LOOP
# ------------------------------------------------------------

# List comprehension:
#
# long_names = [name for name in names if len(name) > 4]
#
# Normal loop:
#
# long_names = []
# for name in names:
#     if len(name) > 4:
#         long_names.append(name)
#
# Both produce the same result.
#
# List comprehension is shorter.
# A normal loop can be easier to understand
# when the logic becomes more complicated.


# ------------------------------------------------------------
# BEST PRACTICE
# ------------------------------------------------------------

# Remember the three main parts:
#
# 1. EXPRESSION:
#    name
#    What should be added to the new list?
#
# 2. ITERATION:
#    for name in names
#    Where do the items come from?
#
# 3. CONDITION:
#    if len(name) > 4
#    Which items should be selected?
#
# Use meaningful variable names:
#
# long_names  -> Better than num.
# even_numbers -> Better than result.
# passing_marks -> Better than data.


# ------------------------------------------------------------
# PROFESSIONAL TESTING TASK
# ------------------------------------------------------------

# Create:
#
employees = [
    "Ali",
    "Muhammad",
    "Sara",
    "Alexander",
    "Usman",
    "Noor"
]
#
# REQUIREMENTS:
#
# 1. Use list comprehension.
# 2. Select names with at least 6 characters.
# 3. Convert each selected name to uppercase.
# 4. Store the results in selected_names.
# 5. Print the new list.
#
# HINT:
#
# len(name) >= 6
# name.upper()
#
# EXPECTED OUTPUT:
#
# ['MUHAMMAD', 'ALEXANDER']
# ============================================================

# ============================================================
# TASK: FILTER AND CONVERT EMPLOYEE NAMES
# Topics: List comprehension + len() + upper()
# ============================================================

employees = [
    "Ali",
    "Muhammad",
    "Sara",
    "Alexander",
    "Usman",
    "Noor"
]

# Filter names with 6 or more characters
# Convert selected names to uppercase
num = [
    name.upper()
    for name in employees
    if len(name) >= 6
]

print("Selected employees:", num)
