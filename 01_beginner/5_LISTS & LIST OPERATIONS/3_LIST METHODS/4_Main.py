
# ============================================================
# ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK: PRODUCT INVENTORY ANALYZER
#
# Scenario:
# You are working with a small product inventory.
# Your job is to search, count, sort, and safely copy data.
#
# GIVEN DATA:

products = [
    "Laptop", "Mouse", "Keyboard",
    "Mouse", "Monitor", "Mouse",
    "Tablet", "Laptop"
]

# REQUIREMENTS:
#
# 1. Set target = "Mouse".
#
# 2. Check whether target exists using in.
#
# 3. If it exists:
#    - Find its first position using index().
#    - Count its occurrences using count().
#
# 4. Create a new sorted list using sorted().
#    Do not modify the original products list.
#
# 5. Create a shallow copy using copy().
#
# 6. Add "Webcam" to the copied list using append().
#
# 7. Print:
#    - Original inventory.
#    - First position of Mouse.
#    - Number of Mouse products.
#    - Sorted inventory.
#    - Updated copied inventory.
#
# EXPECTED OUTPUT:
#
# Original inventory:
# ['Laptop', 'Mouse', 'Keyboard', 'Mouse',
#  'Monitor', 'Mouse', 'Tablet', 'Laptop']
#
# First position of Mouse: 1
# Mouse occurrences: 3
#
# Sorted inventory:
# ['Keyboard', 'Laptop', 'Laptop', 'Monitor',
#  'Mouse', 'Mouse', 'Mouse', 'Tablet']
#
# Updated copied inventory:
# ['Laptop', 'Mouse', 'Keyboard', 'Mouse',
#  'Monitor', 'Mouse', 'Tablet', 'Laptop', 'Webcam']
#
# IMPORTANT TESTING CONDITIONS:
#
# - Do not use count() as a standalone function.
# - Do not use sort() when creating the sorted list.
# - Do not modify the original inventory.
# - Use a condition before calling index().
# - Complete the task using the given methods.
#
# YOUR GOAL:
# Write the complete solution independently.
# ============================================================