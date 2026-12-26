# ==========================================================
# TASK 1: DEMONSTRATE MUTABILITY
# Topic: List vs Tuple
# ==========================================================

# Create a list and tuple
numbers_list = [10, 20, 30]
numbers_tuple = (10, 20, 30)

# Lists are mutable: change the first element
numbers_list[0] = 99

# Add another element
numbers_list.append(40)

# Display the updated list
print("Updated list:", numbers_list)

# Tuples are immutable.
# The following operation raises TypeError:
#
# numbers_tuple[0] = 99

try:
    numbers_tuple[0] = 99
except TypeError as error:
    print("Tuple modification error:", error)

# Expected:
# Updated list: [99, 20, 30, 40]
# Tuple modification error: 'tuple' object does not support item assignment


# ==========================================================
# TASK 2: CONVERT BETWEEN LISTS AND TUPLES
# Topic: list() and tuple()
# ==========================================================

languages = ["Python", "Java", "SQL", "C++"]

# Convert list into tuple
languages_tuple = tuple(languages)

# Convert tuple back into list
languages_list = list(languages_tuple)

print("Tuple:", languages_tuple)
print("List:", languages_list)

# Expected:
# Tuple: ('Python', 'Java', 'SQL', 'C++')
# List: ['Python', 'Java', 'SQL', 'C++']


# ==========================================================
# TASK 3: COMPARE COLLECTION SIZES
# Topic: sys.getsizeof()
# ==========================================================

import sys

# Create a list of 100 integers
numbers_list = list(range(100))

# Create a tuple containing the same integers
numbers_tuple = tuple(range(100))

# Calculate memory sizes in bytes
list_size = sys.getsizeof(numbers_list)
tuple_size = sys.getsizeof(numbers_tuple)

print("List memory:", list_size, "bytes")
print("Tuple memory:", tuple_size, "bytes")

# Compare the sizes
if list_size > tuple_size:
    print("Tuple occupies less memory.")
elif tuple_size > list_size:
    print("List occupies less memory.")
else:
    print("Both occupy the same memory.")

# Your observed results:
# List: 856 bytes
# Tuple: 848 bytes
#
# Difference: 8 bytes
#
# Note: These values depend on Python implementation
# and the environment.


# ==========================================================
# TASK 4: SELECT THE CORRECT DATA STRUCTURE
# Topic: Practical decision-making
# ==========================================================

# Shopping cart: products can be added and removed.
shopping_cart = ["Milk", "Eggs", "Butter"]

# Add a product
shopping_cart.append("Bread")

# Remove a product
shopping_cart.remove("Bread")

# Coordinates: fixed values
coordinates = (31.5, 74.3)

print("Shopping cart:", shopping_cart)
print("Coordinates:", coordinates)

# Expected:
# Shopping cart: ['Milk', 'Eggs', 'Butter']
# Coordinates: (31.5, 74.3)


# ==========================================================
# TASK 5: USE A TUPLE AS A DICTIONARY KEY
# Topic: Hashability
# ==========================================================

# Create a dictionary with tuple keys
locations = {
    (10, 20): "Office",
    (30, 40): "College"
}

# Retrieve a value using its tuple key
office_location = locations[(10, 20)]

print("Office location:", office_location)

# Expected:
# Office location: Office


# ==========================================================
# TASK 6: UNDERSTAND WHY LISTS CANNOT BE DICTIONARY KEYS
# Topic: Unhashable objects
# ==========================================================

# Create a list
coordinates_list = [10, 20]

# Lists cannot be dictionary keys because they are mutable.
#
# Incorrect:
# locations = {coordinates_list: "Office"}
#
# This raises:
# TypeError: unhashable type: 'list'

# Convert the list into a tuple
coordinates_tuple = tuple(coordinates_list)

# Use the tuple as a dictionary key
locations = {
    coordinates_tuple: "Office"
}

print("Valid dictionary:", locations)

# Expected:
# Valid dictionary: {(10, 20): 'Office'}


# ==========================================================
# FINAL SUMMARY
# ==========================================================

# List:
# Mutable, unhashable, uses []

# Tuple:
# Immutable, hashable when all its elements are
# hashable, uses ()

# list():
# Converts an iterable into a list.

# tuple():
# Converts an iterable into a tuple.

# sys.getsizeof():
# Returns the size of an object in bytes.

# Dictionary:
# Uses hashable objects as keys.

# Tuple dictionary key:
# locations[(10, 20)]

# Dictionary lookup:
# dictionary[key]
# dictionary.get(key)


# =========

# LIST OPERATIONS
my_list.append(40)
my_list.insert(0, 99)
my_list.remove(10)
my_list[0] = 99

# TUPLE OPERATIONS
my_tuple = tuple(my_list)
new_tuple = (99,) + my_tuple

# CONVERSION
list(my_tuple)
tuple(my_list)

# MEMORY
import sys
sys.getsizeof(my_list)
sys.getsizeof(my_tuple)

# DICTIONARY
locations[(10, 20)]
locations.get((10, 20))
locations.keys()
locations.values()
locations.items()

# HASHABILITY CHECK
hash((10, 20))  # Valid
# hash([10, 20])  # TypeError

# =============================

# ==================================================
# TASK 7: DATA SCIENCE DATASET STRUCTURE ANALYZER
# ==================================================

# Set:
#
# features = ["Age", "Salary", "Experience"]
#
# Requirements:
#
# 1. Create a list called features.
# 2. Convert features into a tuple called features_tuple.
# 3. Measure the memory size of both using sys.getsizeof().
# 4. Create a dictionary called feature_codes.
# 5. Use the tuple ("Age", "Salary") as a dictionary key.
# 6. Store "Demographic Features" as its value.
# 7. Retrieve that value using dictionary indexing.
# 8. Try to use the original list as a dictionary key.
# 9. Observe the TypeError.
# 10. Convert the list into a tuple and use it as a valid key.

# Expected key concepts:
#
# features_tuple:
# ('Age', 'Salary', 'Experience')
#
# feature_codes:
# {('Age', 'Salary'): 'Demographic Features',
#  ('Age', 'Salary', 'Experience'): 'All Features'}
#
# Remember:
# A list is mutable and unhashable.
# A tuple of hashable elements is hashable.