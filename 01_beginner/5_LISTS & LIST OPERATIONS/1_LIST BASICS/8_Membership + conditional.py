
# ============================================================
# TASK 8: CHECK ITEMS BEFORE ACCESSING
# Topic: Membership + Conditional Statements + if/else
# Difficulty: Beginner
# ============================================================

# REQUIREMENTS:
#
# 1. Create a products list.
# 2. Set target = "Keyboard".
# 3. Check whether target exists in products.
# 4. If it exists, print "Product available!".
# 5. Otherwise, print "Product not available!".


# ------------------------------------------------------------
# SOLUTION
# ------------------------------------------------------------

products = ["Laptop", "Mouse", "Keyboard", "Monitor"]

target = "Keyboard"

if target in products:
    print("Product available!")
else:
    print("Product not available!")


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# Product available!


# ------------------------------------------------------------
# UNDERSTANDING MEMBERSHIP + CONDITIONAL
# ------------------------------------------------------------

# Step 1: Create the list.
#
# products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
#
# Step 2: Set the item we want to search for.
#
# target = "Keyboard"
#
# Step 3: Check whether the target exists.
#
# target in products
#
# Result:
# True
#
# Step 4: Python evaluates the condition.
#
# if target in products:
#     print("Product available!")
#
# Because the condition is True, Python executes
# the if block.
#
# Otherwise, Python executes the else block.


# ------------------------------------------------------------
# UNDERSTANDING if / else
# ------------------------------------------------------------

# General structure:
#
# if condition:
#     statement_if_true
# else:
#     statement_if_false
#
# Example:
#
# if "Laptop" in products:
#     print("Product available!")
# else:
#     print("Product not available!")
#
# Output:
# Product available!


# ------------------------------------------------------------
# UNDERSTANDING YOUR ORIGINAL ATTEMPTS
# ------------------------------------------------------------

# ATTEMPT 1:
#
# if target == products:
#     print("Product available!")
#
# Problem:
# == compares two values for equality.
#
# Here, you are comparing:
# "Keyboard" == ["Laptop", "Mouse", "Keyboard", "Monitor"]
#
# A string is not equal to the entire list.
#
# Correction:
# if target in products:


# ATTEMPT 2:
#
# if target == len(products):
#     print("Product available!")
#
# Problem:
# len(products) returns 4.
#
# You are comparing:
# "Keyboard" == 4
#
# This checks equality between a string and an integer.
# It does not search for a product.
#
# Correction:
# if target in products:


# ATTEMPT 3:
#
# if target in products:
#     print("Product available!")
# else:
#     print("Product not available!")
#
# This is the correct solution.


# ------------------------------------------------------------
# UNDERSTANDING YOUR SYNTAX ERROR
# ------------------------------------------------------------

# Your first print statement had an unfinished string:
#
# print("Product available!)
#
# Problem:
# You opened the string with a double quotation mark
# but did not close it.
#
# Correction:
# print("Product available!")
#
# Always close quotation marks and parentheses.


# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------

# Mistake 1: Using == instead of in.
#
# target == products
#
# == checks equality.
# in checks membership.


# Mistake 2: Using len() for membership.
#
# target == len(products)
#
# len() counts items.
# It does not search for a specific item.


# Mistake 3: Forgetting the colon.
#
# if target in products:
#
# A colon is required after the if condition.


# Mistake 4: Incorrect indentation.
#
# if target in products:
# print("Product available!")
#
# Problem:
# The print statement must be indented inside the if block.
#
# Correction:
# if target in products:
#     print("Product available!")


# ------------------------------------------------------------
# TEST BOTH CONDITIONS
# ------------------------------------------------------------

# Test 1: Product exists.
#
# target = "Keyboard"
#
# Output:
# Product available!
#
# Test 2: Product does not exist.
#
# target = "Biology"
#
# Output:
# Product not available!


# ------------------------------------------------------------
# BEST PRACTICE
# ------------------------------------------------------------

# Use "in" to search for an item in a list.
# Use if/else to make a decision based on the result.
#
# This pattern is useful for:
# - Product availability.
# - Username validation.
# - Checking available subjects.
# - Searching customer records.
# - Checking whether an item exists before accessing it.


# ------------------------------------------------------------
# EXTRA PRACTICE
# ------------------------------------------------------------

# Create:
# available_courses = ["Python", "SQL", "Statistics", "Excel"]
# requested_course = "SQL"
#
# REQUIREMENTS:
#
# 1. Check whether requested_course exists.
# 2. If it exists, print "Course available!".
# 3. Otherwise, print "Course not available!".
#
# Expected output:
# Course available!
