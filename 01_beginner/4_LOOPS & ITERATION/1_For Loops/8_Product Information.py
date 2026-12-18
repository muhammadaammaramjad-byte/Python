
# ==================================================
# TASK 9: PRODUCT INFORMATION
# Topic: Dictionary + items()
# ==================================================


# 1. ORIGINAL CODE

product = {
    "name": "laptop",
    "price": 75000,
    "quantity": 3
}

for key, value in product.items():
    print(key, value)


# ==================================================
# 2. MISTAKES / IMPROVEMENTS SECTION
# ==================================================

# Your original code has NO functional errors.
#
# Improvement 1: Use an f-string.
#
# Original:
# print(key, value)
#
# Better:
# print(f"{key}: {value}")
#
# Why?
# The expected output requires a colon between
# each dictionary key and value.
#
#
# Improvement 2: Match the capitalization.
#
# Original:
# "name": "laptop"
#
# Expected:
# "name": "Laptop"
#
# Python strings are case-sensitive.
# Use "Laptop" to match the expected output.
#
#
# Improvement 3: Use readable formatting.
#
# Write the dictionary across multiple lines
# to make it easier to read and maintain.


# ==================================================
# 3. POLISHED VERSION (BEST)
# ==================================================

product = {
    "name": "Laptop",
    "price": 75000,
    "quantity": 3
}

for key, value in product.items():
    print(f"{key}: {value}")


# Expected Output:
# name: Laptop
# price: 75000
# quantity: 3


# ==================================================
# 4. UNDERSTANDING items()
# ==================================================

# items() returns dictionary key-value pairs.

print(list(product.items()))


# Output:
# [
#     ('name', 'Laptop'),
#     ('price', 75000),
#     ('quantity', 3)
# ]


# ==================================================
# 5. HOW THE FOR LOOP WORKS
# ==================================================

for key, value in product.items():

    # key stores the dictionary key.
    # value stores the corresponding dictionary value.

    print(f"{key}: {value}")


# ==================================================
# 6. OTHER DICTIONARY LOOP METHODS
# ==================================================

# Method 1: Get only keys (default behavior).
for key in product:
    print(key)


# Method 2: Get only values.
for value in product.values():
    print(value)


# Method 3: Get keys and values together (BEST).
for key, value in product.items():
    print(f"{key}: {value}")


# ==================================================
# 7. IMPORTANT CONCEPTS
# ==================================================

# product          = Dictionary
# product.items() = Returns key-value pairs.
# product.keys()  = Returns dictionary keys.
# product.values()= Returns dictionary values.
# key             = Current dictionary key.
# value           = Corresponding dictionary value.
# f-string        = Formats output using variables.


# ==================================================
# 8. BEST WAY ADVICE
# ==================================================

# 1. Use .items() when you need keys AND values.
# 2. Use .keys() when you only need keys.
# 3. Use .values() when you only need values.
# 4. Use meaningful variable names.
# 5. Use f-strings for clean output.
# 6. Use consistent capitalization.
# 7. Avoid unnecessary indexes when working with
#    dictionaries.


# ==================================================
# 9. FINAL CHALLENGE
# ==================================================

# Task: Employee Information
#
# Create a dictionary:

# employee = {
#     "name": "Ahmed",
#     "age": 22,
#     "department": "Data Science",
#     "salary": 50000
# }

# Use .items() and a for loop to print
# every key and value.

# Expected Output:
#
# name: Ahmed
# age: 22
# department: Data Science
# salary: 50000
#
# Rules:
# 1. Use .items().
# 2. Use a for loop.
# 3. Use an f-string.
# 4. Do not access individual keys manually.
