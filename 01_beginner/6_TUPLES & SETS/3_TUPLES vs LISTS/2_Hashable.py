# ==================================================
# TASK 7: IDENTIFY HASHABLE TUPLES
# Topic: Tuple Hashability
# ==================================================

# STEP 1: Create three different tuples

# Tuple containing integers
numbers = (10, 20, 30)

# Tuple containing strings
languages = ("Python", "Java", "SQL")

# Tuple containing a list
mixed_data = (12, "Nam", [1, 2, 3])


# STEP 2: Check hashability of integer tuple

numbers_hash = hash(numbers)

print("Integer tuple:", numbers)
print("Integer tuple hash:", numbers_hash)


# STEP 3: Check hashability of string tuple

languages_hash = hash(languages)

print("\nString tuple:", languages)
print("String tuple hash:", languages_hash)


# STEP 4: Check hashability of mixed tuple

try:
    mixed_hash = hash(mixed_data)
    print("\nMixed tuple hash:", mixed_hash)

except TypeError as error:
    print("\nMixed tuple error:", error)


# ==================================================
# EXPECTED BEHAVIOR
# ==================================================

# Integer tuple: hashable
# String tuple: hashable
# Mixed tuple: TypeError
#
# Note:
# Hash values can vary between Python processes.
# Exact hash numbers are not fixed.


# ==================================================
# 2. UNDERSTAND THE INTERNAL STRUCTURE
# ==================================================

# Tuple 1:
numbers = (10, 20, 30)

# Every element is hashable:
#
# 10 -> hashable
# 20 -> hashable
# 30 -> hashable
#
# Therefore, the complete tuple is hashable.


# Tuple 2:
languages = ("Python", "Java", "SQL")

# Every element is hashable:
#
# "Python" -> hashable
# "Java"   -> hashable
# "SQL"    -> hashable
#
# Therefore, the complete tuple is hashable.


# Tuple 3:
mixed_data = (12, "Nam", [1, 2, 3])

# Elements:
#
# 12        -> hashable
# "Nam"     -> hashable
# [1, 2, 3] -> unhashable
#
# One unhashable element makes the complete
# tuple unhashable.


# ==================================================
# 3. YOUR MISTAKES: EXPLAINED AND CORRECTED
# ==================================================

# MISTAKE 1: Using first(la)

# Your code:
#
# first(la)
#
# Error:
# TypeError: 'int' object is not callable
#
# Why?
# first contains the integer 12.
# Parentheses attempt to call something like a function.
#
# Correct:
print(first)
print(la)


# MISTAKE 2: Checking individual elements
# instead of checking complete tuples.

# Your code:
#
# hash(first)
# hash(mind)
# hash(la)
#
# These checks test individual elements.
#
# Better:
hash(numbers)
hash(languages)

# This checks complete tuples.


# MISTAKE 3: Assuming every tuple is hashable.

# Incorrect assumption:
#
# Every tuple can be used as a dictionary key.
#
# Correct:
#
# A tuple is hashable only when all its
# elements are hashable.
#
# Example:
#
# (10, 20, 30)       -> hashable
# ("Ali", "Sara")    -> hashable
# (10, [20, 30])     -> unhashable


# ==================================================
# 4. MINI HINTS
# ==================================================

# Check an integer:
hash(100)

# Check a string:
hash("Python")

# Check a tuple:
hash((10, 20, 30))

# Check a list:
# hash([10, 20, 30])  # TypeError

# Check a tuple containing a list:
# hash((10, [20, 30]))  # TypeError

# Remember:
# hash() returns an integer when the object
# is hashable.


# ==================================================
# 5. BEST WAY ADVICE
# ==================================================

# Before using a tuple as a dictionary key:
#
# 1. Check every element inside the tuple.
# 2. Make sure each element is hashable.
# 3. Then use the tuple as a dictionary key.
#
# Hashable elements:
# int, str, float, bool, and many immutable objects.
#
# Common unhashable elements:
# list, dict, and set.


# ==================================================
# 6. PROFESSIONAL TESTING TASK
# ==================================================

# TASK: HASHABILITY CLASSIFICATION ANALYZER
#
# Create these tuples:
#
# data_a = (100, 200, 300)
# data_b = ("Ali", "Sara", "Ahmed")
# data_c = (10, (20, 30), 40)
# data_d = (10, [20, 30], 40)
#
# Requirements:
#
# 1. Check hashability of all four tuples.
# 2. Use hash() for each tuple.
# 3. Use try/except to handle errors.
# 4. Print whether each tuple is hashable.
# 5. Explain why data_d fails.
#
# Expected behavior:
#
# data_a: Hashable
# data_b: Hashable
# data_c: Hashable
# data_d: Unhashable
#
# Hint:
# A tuple inside another tuple can be hashable
# when all its own elements are hashable.