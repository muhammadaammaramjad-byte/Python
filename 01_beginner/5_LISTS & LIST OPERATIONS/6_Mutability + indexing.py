
# ============================================================
# TASK 6: UPDATE LIST ITEMS
# Topic: Mutability + Indexing + Assignment
# Difficulty: Beginner
# ============================================================

# REQUIREMENTS:
#
# 1. Create a list named colors.
# 2. Change "Blue" to "Black".
# 3. Change "Yellow" to "White".
# 4. Print the updated list.


# ------------------------------------------------------------
# SOLUTION
# ------------------------------------------------------------

colors = ["Red", "Blue", "Green", "Yellow"]

# Update "Blue" to "Black".
colors[1] = "Black"

# Update "Yellow" to "White".
colors[3] = "White"

# Display the updated list.
print(colors)


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# ['Red', 'Black', 'Green', 'White']


# ------------------------------------------------------------
# UNDERSTANDING LIST INDEXING
# ------------------------------------------------------------

# Original list:
#
# Index:    0       1        2        3
# Value:   Red     Blue    Green    Yellow
#
# colors[0] = "Red"
# colors[1] = "Blue"
# colors[2] = "Green"
# colors[3] = "Yellow"
#
# Python list indexing starts at 0.


# ------------------------------------------------------------
# UNDERSTANDING LIST MUTABILITY
# ------------------------------------------------------------

# A list is MUTABLE.
#
# Mutable means:
# You can change its existing items after creating it.
#
# Example:
#
# colors[1] = "Black"
#
# Before:
# ["Red", "Blue", "Green", "Yellow"]
#
# After:
# ["Red", "Black", "Green", "Yellow"]
#
# The original list is updated directly.
# You do not need to create a new list.


# ------------------------------------------------------------
# UNDERSTANDING ASSIGNMENT
# ------------------------------------------------------------

# General syntax:
#
# list_name[index] = new_value
#
# Examples:
#
# colors[0] = "Orange"
# colors[1] = "Black"
# colors[2] = "Purple"
#
# Assignment replaces the value at the specified index.


# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------

# Mistake 1: Using the wrong index.
#
# colors[2] = "Black"
#
# Problem:
# Index 2 refers to "Green", not "Blue".
#
# Correction:
# colors[1] = "Black"


# Mistake 2: Using parentheses instead of square brackets.
#
# colors(1) = "Black"
#
# Problem:
# Lists use square brackets for indexing.
#
# Correction:
# colors[1] = "Black"


# Mistake 3: Using comparison instead of assignment.
#
# colors[1] == "Black"
#
# Problem:
# == checks equality. It does not update the list.
#
# Correction:
# colors[1] = "Black"


# Mistake 4: Using an index outside the list.
#
# colors[4] = "White"
#
# Problem:
# The valid indexes are 0, 1, 2, and 3.
# Index 4 does not exist.
#
# Correction:
# colors[3] = "White"


# ------------------------------------------------------------
# BEST PRACTICE
# ------------------------------------------------------------

# 1. Check the list before updating it.
# 2. Remember that indexing starts at 0.
# 3. Use = to replace an existing item.
# 4. Use print() to verify the updated list.
#
# Example:
#
# print(colors)
# print(colors[1])


# ------------------------------------------------------------
# EXTRA PRACTICE
# ------------------------------------------------------------

# Create:
# animals = ["Cat", "Dog", "Rabbit", "Horse"]
#
# Requirements:
# 1. Change "Dog" to "Lion".
# 2. Change "Horse" to "Tiger".
# 3. Print the updated list.
#
# Expected output:
# ['Cat', 'Lion', 'Rabbit', 'Tiger']
