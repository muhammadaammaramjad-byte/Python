# ============================================================
# TASK: GROUP PRODUCTS BY CATEGORY
# Topic: Dictionary Grouping + Nested Dictionaries
# ============================================================

# STEP 1: Create product records.
products = [
    {"name": "Laptop", "category": "Electronics"},
    {"name": "Shirt", "category": "Clothing"},
    {"name": "Mouse", "category": "Electronics"},
    {"name": "Jeans", "category": "Clothing"},
    {"name": "Book", "category": "Education"}
]

# STEP 2: Create an empty dictionary.
grouped_products = {}

# STEP 3: Iterate through product dictionaries.
for product in products:

    # STEP 4: Extract values using dictionary keys.
    name = product["name"]
    category = product["category"]

    # STEP 5: Group product names by category.
    grouped_products.setdefault(category, []).append(name)

# STEP 6: Print the final result.
print("Grouped Products:")
print(grouped_products)

# STEP 7: Display each category separately.
print("\nCategory Details:")

for category, product_names in grouped_products.items():
    print(f"{category}: {product_names}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Grouped Products:
# {
#     'Electronics': ['Laptop', 'Mouse'],
#     'Clothing': ['Shirt', 'Jeans'],
#     'Education': ['Book']
# }
#
# Category Details:
# Electronics: ['Laptop', 'Mouse']
# Clothing: ['Shirt', 'Jeans']
# Education: ['Book']


# ============================================================
# HOW PYTHON WORKS INTERNALLY: STEP BY STEP
# ============================================================

# STEP 1: UNDERSTAND THE DATA STRUCTURE
#
# products is a list.
# Each item inside the list is a dictionary.
#
# products[0] gives:
# {"name": "Laptop", "category": "Electronics"}
#
# products[0]["name"] gives:
# "Laptop"
#
# products[0]["category"] gives:
# "Electronics"


# STEP 2: ITERATE THROUGH THE LIST
#
# for product in products:
#
# Python assigns one dictionary at a time to product.
#
# ITERATION 1:
# product = {"name": "Laptop", "category": "Electronics"}
#
# ITERATION 2:
# product = {"name": "Shirt", "category": "Clothing"}
#
# ITERATION 3:
# product = {"name": "Mouse", "category": "Electronics"}
#
# ITERATION 4:
# product = {"name": "Jeans", "category": "Clothing"}
#
# ITERATION 5:
# product = {"name": "Book", "category": "Education"}


# STEP 3: EXTRACT THE VALUES
#
# name = product["name"]
# category = product["category"]
#
# For the first iteration:
# name = "Laptop"
# category = "Electronics"
#
# Python uses the dictionary key to retrieve its value.


# STEP 4: GROUP THE PRODUCTS
#
# grouped_products.setdefault(category, []).append(name)
#
# FIRST ITERATION:
#
# category = "Electronics"
# name = "Laptop"
#
# "Electronics" does not exist.
# setdefault() creates an empty list.
#
# {'Electronics': []}
#
# append("Laptop") adds the name.
#
# {'Electronics': ['Laptop']}
#
# SECOND ITERATION:
#
# category = "Clothing"
# name = "Shirt"
#
# "Clothing" does not exist.
# Python creates a new list and appends "Shirt".
#
# {
#     'Electronics': ['Laptop'],
#     'Clothing': ['Shirt']
# }
#
# THIRD ITERATION:
#
# category = "Electronics"
# name = "Mouse"
#
# "Electronics" already exists.
# setdefault() returns its existing list.
# append("Mouse") adds another product.
#
# {
#     'Electronics': ['Laptop', 'Mouse'],
#     'Clothing': ['Shirt']
# }
#
# FOURTH ITERATION:
#
# category = "Clothing"
# name = "Jeans"
#
# "Clothing" already exists.
# append("Jeans") adds another product.
#
# FIFTH ITERATION:
#
# category = "Education"
# name = "Book"
#
# "Education" does not exist.
# Python creates a new list and adds "Book".
#
# FINAL DICTIONARY:
#
# {
#     'Electronics': ['Laptop', 'Mouse'],
#     'Clothing': ['Shirt', 'Jeans'],
#     'Education': ['Book']
# }


# ============================================================
# YOUR MISTAKE: REASONS AND CORRECTED VERSIONS
# ============================================================

# MISTAKE 1: INCORRECT TUPLE UNPACKING
#
# Your code:
#
# group = {}
#
# for key, value in products:
#     group.setdefault(key, []).append(value)
#
# OUTPUT:
#
# {'name': ['category', 'category', 'category',
#           'category', 'category']}
#
# WHY DID THIS HAPPEN?
#
# You expected each product to contain two values
# that Python could unpack directly.
#
# But each product is a dictionary.
#
# When Python iterates over a dictionary directly,
# it iterates over its KEYS, not its values.
#
# For example:
#
# product = {"name": "Laptop", "category": "Electronics"}
#
# for item in product:
#     print(item)
#
# OUTPUT:
# name
# category
#
# Therefore, this line:
#
# for key, value in products:
#
# Unpacks the two dictionary keys:
# key = "name"
# value = "category"
#
# This explains your unexpected result.
#
# CORRECT VERSION 1: ACCESS DICTIONARY KEYS
#
# for product in products:
#     name = product["name"]
#     category = product["category"]
#     grouped_products.setdefault(category, []).append(name)
#
# CORRECT VERSION 2: USE .values() FOR UNPACKING
#
# for name, category in (product.values() for product in products):
#     grouped_products.setdefault(category, []).append(name)
#
# VERSION 1 IS RECOMMENDED:
# It is more explicit and easier to understand.


# MISTAKE 2: CONFUSING A LIST OF DICTIONARIES
#             WITH A LIST OF TUPLES
#
# LIST OF TUPLES:
#
# employees = [
#     ("Ali", "IT"),
#     ("Sara", "HR")
# ]
#
# Correct iteration:
#
# for name, department in employees:
#     print(name, department)
#
# LIST OF DICTIONARIES:
#
# products = [
#     {"name": "Laptop", "category": "Electronics"},
#     {"name": "Shirt", "category": "Clothing"}
# ]
#
# Correct iteration:
#
# for product in products:
#     print(product["name"], product["category"])
#
# IMPORTANT:
# Identify the structure of each item before choosing
# your loop syntax.


# ============================================================
# MINI HINTS: PYTHON LANGUAGE MECHANICS
# ============================================================

# HINT 1: CHECK THE DATA TYPE
#
# print(type(products))
# print(type(products[0]))
#
# OUTPUT:
# <class 'list'>
# <class 'dict'>
#
# This tells you:
# products is a list.
# products[0] is a dictionary.


# HINT 2: INSPECT DICTIONARY KEYS
#
# print(products[0].keys())
#
# OUTPUT:
# dict_keys(['name', 'category'])
#
# The keys are "name" and "category".


# HINT 3: ACCESS VALUES
#
# print(products[0]["name"])
# print(products[0]["category"])
#
# OUTPUT:
# Laptop
# Electronics


# HINT 4: SAFE DICTIONARY ACCESS
#
# print(products[0].get("name"))
# print(products[0].get("price", 0))
#
# OUTPUT:
# Laptop
# 0
#
# get() returns a default if the key is missing.
# It does not insert that key.


# HINT 5: UNDERSTAND setdefault()
#
# grouped = {}
#
# grouped.setdefault("Electronics", [])
#
# print(grouped)
#
# OUTPUT:
# {'Electronics': []}
#
# setdefault() creates the missing key and returns its value.


# HINT 6: UNDERSTAND append()
#
# grouped["Electronics"].append("Laptop")
#
# print(grouped)
#
# OUTPUT:
# {'Electronics': ['Laptop']}
#
# append() modifies the list stored inside the dictionary.


# HINT 7: INSPECT GROUPS
#
# for category, names in grouped_products.items():
#     print(category, names)
#
# .items() returns key-value pairs.
# Python unpacks each pair into two variables.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Before writing a loop, ask yourself:
#
# 1. What is the outer collection?
#    Here: a list.
#
# 2. What does each item contain?
#    Here: a dictionary.
#
# 3. Which values do I need?
#    Here: name and category.
#
# 4. Which value identifies the group?
#    Here: category.
#
# 5. What should each group store?
#    Here: product names in a list.
#
# FINAL PATTERN:
#
# for record in records:
#     value = record["value"]
#     group = record["group"]
#     result.setdefault(group, []).append(value)
#
# This pattern can organize:
# - Products by category.
# - Employees by department.
# - Students by course.
# - Transactions by month.
# - Customers by city.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK: STUDENT PERFORMANCE GROUPING
# Topic: List of Dictionaries + Dictionary Grouping
# ============================================================

students = [
    {"name": "Ali", "course": "Python", "grade": "A"},
    {"name": "Sara", "course": "SQL", "grade": "B"},
    {"name": "Ahmed", "course": "Python", "grade": "A"},
    {"name": "Ayesha", "course": "SQL", "grade": "A"},
    {"name": "Hamza", "course": "Statistics", "grade": "B"},
    {"name": "Usman", "course": "Python", "grade": "B"}
]

# REQUIREMENTS:
#
# 1. Create an empty dictionary called student_groups.
#
# 2. Iterate through the students list.
#
# 3. Read each student's name and course.
#
# 4. Group student names by course.
#
# 5. Use setdefault() and append().
#
# 6. Print the final grouped dictionary.
#
# 7. Use .items() to print each course and its students.
#
# 8. Print the number of students in each course.
#
# 9. Print the total number of unique courses.
#
# RULES:
# - Use a for loop.
# - Access dictionary values using their keys.
# - Use setdefault().
# - Use append().
# - Do not use collections.defaultdict.
# - Do not manually create the course lists.
#
# GOAL:
# Understand how to process a list of dictionaries
# and organize records using a dictionary.
#
# ============================================================