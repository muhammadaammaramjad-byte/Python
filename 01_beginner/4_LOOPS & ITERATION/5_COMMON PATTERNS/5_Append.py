
# ============================================================
# TASK 5: BUILD A NEW LIST
# Topic: Building collections + for loop + if + append()
# ============================================================

# 1. ORIGINAL LIST
numbers = [2, 5, 8, 11, 14, 17, 20]

# 2. CREATE AN EMPTY LIST
even_numbers = []

# 3. CHECK EACH NUMBER
for num in numbers:

    # Check whether the number is even.
    if num % 2 == 0:

        # Add the even number to the new list.
        even_numbers.append(num)

# 4. DISPLAY THE NEW LIST
print("Even numbers:", even_numbers)


# ============================================================
# EXPECTED OUTPUT
# ============================================================
#
# Even numbers: [2, 8, 14, 20]
#
#
# ============================================================
# HOW THE CODE WORKS
# ============================================================
#
# STEP 1: CREATE AN EMPTY LIST
#
# even_numbers = []
#
# This creates an empty list where we will store
# the even numbers.
#
#
# STEP 2: LOOP THROUGH THE ORIGINAL LIST
#
# for num in numbers:
#
# The loop selects one number at a time.
#
#
# STEP 3: CHECK THE CONDITION
#
# if num % 2 == 0:
#
# The modulo operator (%) returns the remainder.
#
# If the remainder is 0, the number is even.
#
# Examples:
# 2 % 2 = 0  -> Even
# 5 % 2 = 1  -> Odd
# 8 % 2 = 0  -> Even
#
#
# STEP 4: ADD VALUES USING APPEND()
#
# even_numbers.append(num)
#
# append() adds the current number to the end
# of the new list.
#
#
# STEP 5: DISPLAY THE RESULT
#
# print("Even numbers:", even_numbers)
#
# Displays the completed list after the loop finishes.
#
#
# ============================================================
# STEP-BY-STEP EXECUTION
# ============================================================
#
# Original number    Condition       New list
# -----------------------------------------------
# 2                  Even            [2]
# 5                  Odd             [2]
# 8                  Even            [2, 8]
# 11                 Odd             [2, 8]
# 14                 Even            [2, 8, 14]
# 17                 Odd             [2, 8, 14]
# 20                 Even            [2, 8, 14, 20]
#
#
# ============================================================
# MISTAKES IN THE ORIGINAL CODE
# ============================================================
#
# MISTAKE 1: PRINTING INSTEAD OF BUILDING A LIST
#
# Your code:
#
# if num % 2 == 0:
#     print("Even numbers:", num)
#
# This prints each even number separately.
# It does not create a new list.
#
# Correction:
#
# even_numbers.append(num)
#
#
# MISTAKE 2: MISSING EMPTY LIST
#
# You must create the new list before the loop:
#
# even_numbers = []
#
#
# MISTAKE 3: PRINTING INSIDE THE LOOP
#
# To display the completed collection, print
# the new list after the loop.
#
#
# ============================================================
# IMPORTANT PYTHON CONCEPTS
# ============================================================
#
# []:
# Creates an empty list.
#
# for:
# Iterates through the original list.
#
# if:
# Checks whether a number meets a condition.
#
# %:
# Calculates the remainder.
#
# ==:
# Checks whether two values are equal.
#
# append():
# Adds one item to the end of a list.
#
#
# ============================================================
# COUNTER vs ACCUMULATOR vs LIST BUILDING
# ============================================================
#
# COUNTER:
# count = 0
# count += 1
#
# Counts how many times something happens.
#
# ACCUMULATOR:
# total = 0
# total += num
#
# Adds numerical values together.
#
# LIST BUILDING:
# even_numbers = []
# even_numbers.append(num)
#
# Collects selected values into a new list.
#
#
# ============================================================
# BEST PRACTICE
# ============================================================
#
# numbers = [2, 5, 8, 11, 14, 17, 20]
# even_numbers = []
#
# for num in numbers:
#     if num % 2 == 0:
#         even_numbers.append(num)
#
# print(even_numbers)
#
# REMEMBER:
#
# Create -> Loop -> Check -> Append -> Display
#
#
# ============================================================
# EXTRA CHALLENGE
# ============================================================
#
# Build a new list containing only odd numbers.
#
# Expected output:
# Odd numbers: [5, 11, 17]
#
# HINT:
# if num % 2 != 0:
#
# Try solving it yourself!
#
# ============================================================
