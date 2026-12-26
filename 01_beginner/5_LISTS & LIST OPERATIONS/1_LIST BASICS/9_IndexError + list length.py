
# ============================================================
# TASK 9: HANDLE AN INVALID INDEX
# Topic: IndexError + len() + Conditional Statements
# Difficulty: Beginner
# ============================================================

# REQUIREMENTS:
#
# 1. Create a list named numbers.
# 2. Set index = 5.
# 3. Check whether index is a valid list index.
# 4. Use len() to check the list boundary.
# 5. If valid, print the item at that index.
# 6. Otherwise, print "Invalid index!".


# ------------------------------------------------------------
# SOLUTION
# ------------------------------------------------------------

numbers = [10, 20, 30]
index = 5

if 0 <= index < len(numbers):
    print("Item:", numbers[index])
else:
    print("Invalid index!")


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# Invalid index!


# ------------------------------------------------------------
# UNDERSTANDING len() AND LIST BOUNDARIES
# ------------------------------------------------------------

# List:
# numbers = [10, 20, 30]
#
# Positive indexes:
#
# Index:    0    1    2
# Value:   10   20   30
#
# len(numbers) returns 3.
#
# Important:
# The number of items is 3.
# But the valid positive indexes are 0, 1, and 2.
#
# Therefore:
#
# First valid index = 0
# Last valid index  = len(numbers) - 1
#
# Last valid index = 3 - 1 = 2
#
# index = 5 is outside the valid range.


# ------------------------------------------------------------
# UNDERSTANDING THE CONDITION
# ------------------------------------------------------------

# if 0 <= index < len(numbers):
#
# This checks TWO things:
#
# 1. index >= 0
#    The index must not be negative.
#
# 2. index < len(numbers)
#    The index must be smaller than the list length.
#
# Both conditions must be True.
#
# For this task:
#
# 0 <= 5 < 3
#
# Result: False
#
# Therefore, Python executes the else block.


# ------------------------------------------------------------
# UNDERSTANDING YOUR ORIGINAL ATTEMPTS
# ------------------------------------------------------------

# ATTEMPT 1:
#
# index == len(numbers)
#
# Result:
# False
#
# Problem:
# You checked whether index is EQUAL to the list length.
#
# But an invalid index can be:
# - Greater than or equal to the list length.
# - Less than zero.
#
# Better:
# 0 <= index < len(numbers)


# ATTEMPT 2:
#
# if index == len(numbers):
#     print("Invalid index")
#
# Problem:
# This only catches an index exactly equal to 3.
# It does not catch index = 5 or index = -1.
#
# Correction:
# if index < 0 or index >= len(numbers):
#     print("Invalid index!")


# ATTEMPT 3:
#
# i == len(numbers)
#
# Error:
# NameError: name 'i' is not defined
#
# Problem:
# You used i without defining it.
#
# Correction:
# Use the variable you already created:
# index


# ATTEMPT 4:
#
# box == len(numbers)
#
# Error:
# NameError: name 'box' is not defined
#
# Problem:
# You tried to use box before assigning a value.
#
# Later, you correctly created:
# box = len(numbers)
#
# However, you do not need an extra variable here.
#
# Simpler:
# len(numbers)


# ATTEMPT 5:
#
# if index == box:
#     print("Invalid index")
# else:
#     print("try again")
#
# Problem:
# Your condition only checks equality.
# Also, "try again" does not tell the user whether
# the index is valid or display the item.
#
# Better:
# if 0 <= index < len(numbers):
#     print("Item:", numbers[index])
# else:
#     print("Invalid index!")


# ------------------------------------------------------------
# ALTERNATIVE SOLUTION: USING OR
# ------------------------------------------------------------

# You can also write the condition this way:

# if index < 0 or index >= len(numbers):
#     print("Invalid index!")
# else:
#     print("Item:", numbers[index])
#
# Both approaches are correct.
#
# First approach checks whether the index is valid.
# Second approach checks whether the index is invalid.


# ------------------------------------------------------------
# TEST DIFFERENT INDEX VALUES
# ------------------------------------------------------------

# Example 1:
# index = 0
# Valid
# Output: Item: 10
#
# Example 2:
# index = 2
# Valid
# Output: Item: 30
#
# Example 3:
# index = 5
# Invalid
# Output: Invalid index!
#
# Example 4:
# index = -1
# Invalid under this task's positive-index rule.
# Output: Invalid index!


# ------------------------------------------------------------
# IMPORTANT: INDEXERROR
# ------------------------------------------------------------

# If you directly write:
#
# print(numbers[5])
#
# Python raises:
# IndexError: list index out of range
#
# Why?
# Because index 5 does not exist in this list.
#
# Checking the index before accessing it prevents
# this error in our program.


# ------------------------------------------------------------
# BEST PRACTICE
# ------------------------------------------------------------

# Always check an index before accessing a list item
# when the index comes from user input or another variable.
#
# Remember:
#
# len(numbers)          -> Number of items
# len(numbers) - 1      -> Last positive index
# 0 <= index < len(numbers) -> Valid positive index


# ------------------------------------------------------------
# EXTRA PRACTICE
# ------------------------------------------------------------

# Create:
# fruits = ["Apple", "Banana", "Mango", "Orange"]
# index = 2
#
# REQUIREMENTS:
#
# 1. Check whether index is valid.
# 2. Use len() in your condition.
# 3. If valid, print the fruit.
# 4. Otherwise, print "Invalid index!".
#
# Expected output:
# Fruit: Mango


# ============================================================

# 1. CREATE A LIST
fruits = ["Apple", "Banana", "Mango", "Orange"]

# 2. SET THE INDEX
index = 2

# 3. CHECK WHETHER THE INDEX IS VALID
if 0 <= index < len(fruits):

    # Access and print the fruit at the given index.
    print("Fruit:", fruits[index])

else:
    # Handle an invalid index.
    print("Invalid index!")
