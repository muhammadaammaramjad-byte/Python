# ============================================================
# TASK 1: CREATE DIFFERENT LISTS
# Topic: List creation + list() + range()
# ============================================================


# 1. CREATE AN EMPTY LIST

empty_list = []


# 2. CREATE A LIST OF INTEGERS

numbers = [10, 20, 30, 40, 50]


# 3. CREATE A MIXED LIST

mixed_list = [25, "Python", True, 3.14]


# 4. CREATE A LIST OF LETTERS

letters = list("Python")


# 5. CREATE A LIST USING range()

range_numbers = list(range(5))


# 6. PRINT ALL FIVE LISTS

print(empty_list)
print(numbers)
print(mixed_list)
print(letters)
print(range_numbers)


# ============================================================
# EXPECTED OUTPUT:
# ============================================================

# []
# [10, 20, 30, 40, 50]
# [25, 'Python', True, 3.14]
# ['P', 'y', 't', 'h', 'o', 'n']
# [0, 1, 2, 3, 4]


# ============================================================
# UNDERSTANDING EACH CONCEPT
# ============================================================

# 1. EMPTY LIST
#
# empty_list = []
#
# Creates a list containing zero elements.
#
# Output: []


# 2. LIST OF INTEGERS
#
# numbers = [10, 20, 30, 40, 50]
#
# Stores five integer values.
#
# Each value has an index:
#
# Index:   0   1   2   3   4
# Value:  10  20  30  40  50


# 3. MIXED LIST
#
# mixed_list = [25, "Python", True, 3.14]
#
# A Python list can contain different data types.
#
# 25     -> int
# Python -> str
# True   -> bool
# 3.14   -> float


# 4. list("Python")
#
# letters = list("Python")
#
# The list() constructor converts an iterable
# into a list.
#
# "Python" is a string containing six characters.
#
# Output:
# ['P', 'y', 't', 'h', 'o', 'n']


# 5. list(range(5))
#
# range(5) generates:
# 0, 1, 2, 3, 4
#
# list() converts those values into a list.
#
# Output:
# [0, 1, 2, 3, 4]


# ============================================================
# MISTAKES SECTION
# ============================================================

# MISTAKE 1: USING AN UNNECESSARY EMPTY LIST

# YOUR CODE:
lists = []

# WHY?
# You created a list called lists,
# but never used it.
#
# CORRECTED:
empty_list = []

# This directly fulfils requirement 1.


# MISTAKE 2: USING A TUPLE INSTEAD OF A LIST

# YOUR CODE:
num = (0, 1, 2, 3, 4)

# WHY?
# Parentheses with comma-separated values create a tuple.
#
# OUTPUT:
# (0, 1, 2, 3, 4)
#
# CORRECTED:
range_numbers = list(range(5))

# OUTPUT:
# [0, 1, 2, 3, 4]


# MISTAKE 3: USING A LOOP AND append() UNNECESSARILY

# YOUR CODE:
empty = []

for i in num:
    empty.append(i)

print(empty)

# WHY?
# This works, but it creates a list manually
# from an existing tuple.
#
# For this task, list(range(5)) is simpler.
#
# CORRECTED:
range_numbers = list(range(5))


# MISTAKE 4: VARIABLE NAMES DO NOT MATCH THE TASK

# YOUR CODE:
items = [10, 20, 30, 40, 50]
mix = [25, "python", True, 3.14]
language = list("python")
num = (0, 1, 2, 3, 4)

# WHY?
# These names work, but the task specifies
# particular names for clarity.
#
# BETTER:
numbers = [10, 20, 30, 40, 50]
mixed_list = [25, "Python", True, 3.14]
letters = list("Python")
range_numbers = list(range(5))


# MISTAKE 5: PYTHON VS python
#
# "Python" and "python" are different strings.
#
# Python is case-sensitive.
#
# The expected output uses:
# ['P', 'y', 't', 'h', 'o', 'n']
#
# Therefore, use:
# list("Python")


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Remember these five important patterns:
#
# 1. Empty list:
#    my_list = []
#
# 2. Direct list creation:
#    my_list = [10, 20, 30]
#
# 3. Mixed list:
#    my_list = [10, "Python", True, 3.14]
#
# 4. String conversion:
#    my_list = list("Python")
#
# 5. Range conversion:
#    my_list = list(range(5))
#
# IMPORTANT:
# list() converts an iterable into a list.
#
# Examples:
# list("ABC")       -> ['A', 'B', 'C']
# list(range(3))    -> [0, 1, 2]
# list((10, 20))    -> [10, 20]


# ============================================================
# ONE NEW PRACTICE TASK
# ============================================================

# TASK 2: CREATE LISTS USING DIFFERENT METHODS
#
# Requirements:
#
# 1. Create an empty list called cities.
# 2. Create a list called temperatures with:
#    25, 30, 35, 40.
# 3. Create a mixed list called information containing:
#    "Ali", 20, True, 85.5.
# 4. Create a list of letters using list("DATA").
# 5. Create a list using list(range(2, 8)).
# 6. Print all five lists.
#
# EXPECTED OUTPUT:
#
# []
# [25, 30, 35, 40]
# ['Ali', 20, True, 85.5]
# ['D', 'A', 'T', 'A']
# [2, 3, 4, 5, 6, 7]
#
# Write the code yourself.
# ============================================================