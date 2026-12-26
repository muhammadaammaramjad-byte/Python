# ============================================================
# TASK 9: EXTRACT UNIQUE POSITIVE VALUES
# Topic: Filtering + set() + List Comprehension
# ============================================================

# STEP 1: ORIGINAL DATA

numbers = [10, -5, 20, 10, -3, 30, 20, 0]


# STEP 2: FILTER POSITIVE VALUES
# A positive number must be greater than zero.

positive_numbers = [
    number
    for number in numbers
    if number > 0
]

print("Positive numbers:", positive_numbers)


# STEP 3: REMOVE DUPLICATES USING set()
# set() converts a list into a set.
# A set automatically removes duplicate values.

unique_set = set(positive_numbers)

print("Unique set:", unique_set)


# STEP 4: CONVERT THE SET BACK INTO A LIST

unique_positive = list(unique_set)

print("Unique positive values:", unique_positive)


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Positive numbers: [10, 20, 10, 30, 20]
# Unique set: {10, 20, 30}
# Unique positive values: [10, 20, 30]

# NOTE:
# Set ordering is not guaranteed.
# The order of unique_positive may vary.


# ============================================================
# STEP 5: PROFESSIONAL SHORT VERSION
# ============================================================

# You can perform all three operations in one statement.

unique_positive = list(
    set([
        number
        for number in numbers
        if number > 0
    ])
)

print("Final result:", unique_positive)

# Output:
# Final result: [10, 20, 30]


# ============================================================
# STEP 6: UNDERSTAND EACH OPERATION
# ============================================================

# ORIGINAL LIST:
numbers = [10, -5, 20, 10, -3, 30, 20, 0]

# FILTER:
positive_numbers = [number for number in numbers if number > 0]

# Result:
# [10, 20, 10, 30, 20]

# REMOVE DUPLICATES:
unique_set = set(positive_numbers)

# Result:
# {10, 20, 30}

# CONVERT BACK TO LIST:
unique_positive = list(unique_set)

# Result:
# [10, 20, 30]


# ============================================================
# STEP 7: YOUR MISTAKES — EXPLAINED AND CORRECTED
# ============================================================

# MISTAKE 1: Using .set() on an integer

# Incorrect:
# num = [num.set() for num in numbers]

# Problem:
# num inside the comprehension represents an individual integer.
# Integers do not have a .set() method.

# Correct:
positive_numbers = [number for number in numbers if number > 0]
unique_values = set(positive_numbers)


# MISTAKE 2: Again using .set() on an integer

# Incorrect:
# num = [numb.set() for numb in numbers]

# Problem:
# Changing the variable name from num to numb does not solve it.
# The item is still an integer.

# Correct:
unique_values = set(numbers)


# MISTAKE 3: Incorrect list comprehension syntax

# Incorrect:
# num = [numb for numb in numbers set(numb)]

# Problem:
# A list comprehension follows this structure:
#
# [expression for item in iterable if condition]
#
# You cannot simply place set() after the iterable.
# set() should wrap the completed list comprehension.

# Correct:
positive_numbers = [number for number in numbers if number > 0]
unique_values = set(positive_numbers)


# MISTAKE 4: Passing the wrong expression to set()

# Incorrect:
# num = [numb for numb in numbers set(numbers)]

# Problem:
# set(numbers) is a separate operation.
# It does not belong in that position inside the comprehension.

# Correct:
unique_positive = list(
    set(number for number in numbers if number > 0)
)


# ============================================================
# STEP 8: MINI PYTHON HINTS
# ============================================================

# 1. List comprehension:
# Select or transform items.

positive = [x for x in numbers if x > 0]

# 2. set():
# Removes duplicate values.

unique = set(positive)

# 3. list():
# Converts an iterable into a list.

result = list(unique)

# 4. Positive number:
# Greater than zero.

x = 10
print(x > 0)   # True

# 5. Zero is NOT positive.

x = 0
print(x > 0)   # False

# 6. Negative numbers are NOT positive.

x = -5
print(x > 0)   # False

# 7. Sets do not guarantee a particular display order.
# If you need sorted output, use sorted():

sorted_unique = sorted(set(positive))

print(sorted_unique)
# [10, 20, 30]


# ============================================================
# STEP 9: BEST WAY ADVICE
# ============================================================

# Think in three separate operations:
#
# FILTER  → list comprehension
# REMOVE  → set()
# CONVERT → list()
#
# Professional pattern:

result = list(set([x for x in numbers if x > 0]))

# For readable code, prefer separate steps when learning:
#
# positive = [x for x in numbers if x > 0]
# unique = set(positive)
# result = list(unique)

# IMPORTANT:
# set() removes duplicates, but it does not sort values.
# Use sorted() when a predictable ascending order is required.


# ============================================================
# STEP 10: ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK 10: CLEAN UNIQUE PRODUCT PRICES
#
# Topic: Filtering + set() + sorted()
#
# Set:

prices = [500, -100, 1200, 500, 800, 0, 1200, 1500, -50]

# Requirements:
#
# 1. Use list comprehension to select prices greater than zero.
# 2. Convert the filtered list into a set.
# 3. Remove all duplicate prices.
# 4. Convert the set back into a list.
# 5. Sort the final list in ascending order.
# 6. Store the final result in clean_prices.
#
# Expected output:
#
# [500, 800, 1200, 1500]
#
# RULE:
# Use list comprehension, set(), and sorted().
# Do not use a normal for loop.
#
# YOUR TURN:
# Write the solution yourself.
# ============================================================

# 1. Original prices
prices = [500, -100, 1200, 500, 800, 0, 1200, 1500, -50]

# 2. Filter positive prices, remove duplicates, and sort
clean_prices = sorted(set([price for price in prices if price > 0]))

# 3. Display final result
print("Clean prices:", clean_prices)
