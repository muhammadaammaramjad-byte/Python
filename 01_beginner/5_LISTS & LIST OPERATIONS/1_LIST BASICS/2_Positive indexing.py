
# ============================================================
# TASK 2: ACCESS ITEMS USING POSITIVE INDEXING
# Topic: Lists + positive indexing
# ============================================================

# 1. CREATE A LIST
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

# 2. ACCESS THE FIRST ITEM
print(fruits[0])

# 3. ACCESS THE SECOND ITEM
print(fruits[1])

# 4. ACCESS THE THIRD ITEM
print(fruits[2])

# 5. ACCESS THE LAST ITEM USING POSITIVE INDEXING
print(fruits[4])


# ============================================================
# EXPECTED OUTPUT
# ============================================================
#
# Apple
# Banana
# Mango
# Grapes
#
#
# ============================================================
# UNDERSTANDING POSITIVE INDEXING
# ============================================================
#
# Positive indexing starts from 0.
#
# List:
# fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
#
# Index:       0         1        2         3         4
# Value:     Apple     Banana   Mango     Orange    Grapes
#
# fruits[0] -> Apple
# fruits[1] -> Banana
# fruits[2] -> Mango
# fruits[3] -> Orange
# fruits[4] -> Grapes
#
#
# ============================================================
# IMPORTANT CONCEPTS
# ============================================================
#
# 1. Indexing:
#    Accesses an individual item using its position.
#
# 2. Positive indexing:
#    Starts counting from 0, moving left to right.
#
# 3. First index:
#    Always 0 in a non-empty Python list.
#
# 4. Last index:
#    len(fruits) - 1
#
# 5. List length:
#    len(fruits) returns 5.
#
#
# ============================================================
# MISTAKES TO AVOID
# ============================================================
#
# MISTAKE 1:
# Using fruits[1] to access the first item.
#
# CORRECTION:
# Use fruits[0].
#
# MISTAKE 2:
# Assuming the last index equals the list length.
#
# CORRECTION:
# Last index = len(fruits) - 1
#
# For this list:
# 5 - 1 = 4
#
# MISTAKE 3:
# Accessing an index outside the list.
#
# Example:
# fruits[5]
#
# This produces:
# IndexError: list index out of range
#
#
# ============================================================
# BEST PRACTICE
# ============================================================
#
# Use:
# fruits[0]                 # First item
# fruits[1]                 # Second item
# fruits[2]                 # Third item
# fruits[len(fruits) - 1]   # Last item
#
# Remember:
# Positive indexing starts at 0.
#
#
# ============================================================
# EXTRA PRACTICE
# ============================================================
#
# Create a list:
#
# cities = ["Lahore", "Karachi", "Islamabad",
#           "Multan", "Bahawalpur"]
#
# Print:
# 1. First city
# 2. Third city
# 3. Fifth city
#
# Try solving it yourself!
#
# ============================================================
