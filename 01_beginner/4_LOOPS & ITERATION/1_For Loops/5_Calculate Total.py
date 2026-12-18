# ============================================================
# TASK 06: CALCULATE TOTAL
# Topic: Iterating through a list + Accumulator pattern
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Set:
#     numbers = [10, 20, 30, 40, 50]
#
# Requirements:
# - Use a for loop to iterate through the list.
# - Calculate the sum of all numbers.
# - Store the result in a variable called total.
# - Print the final total.
#
# Expected output:
# Total: 150


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

for int in numbers:
    print(numbers + 1)


# 3. OUTPUT / ERRORS
# ------------------------------------------------------------

# Attempt 1:
#
# for int in numbers:
#     print(numbers + 1)
#
# Error:
# TypeError: can only concatenate list (not "int") to list
#
#
# Attempt 2:
#
# for int in numbers:
#     print(f"{numbers + 1}")
#
# Error:
# TypeError: can only concatenate list (not "int") to list
#
#
# Attempt 3:
#
# for int in numbers:
#     print(f"{numbers}")
#
# Output:
# [10, 20, 30, 40, 50]
# [10, 20, 30, 40, 50]
# [10, 20, 30, 40, 50]
# [10, 20, 30, 40, 50]
# [10, 20, 30, 40, 50]


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# MISTAKE 1: Using the complete list instead of one item
#
# Original:
#     print(numbers + 1)
#
# Problem:
#     numbers represents the entire list.
#     You tried to add an integer to a list.
#
# Correction:
#     print(num)
#
# Explanation:
#     Use the loop variable to access the current item.
#
# Example:
#     First iteration  -> 10
#     Second iteration -> 20
#     Third iteration  -> 30
#     Fourth iteration -> 40
#     Fifth iteration  -> 50


# MISTAKE 2: Incorrect variable name
#
# Original:
#     for int in numbers:
#
# Problem:
#     int is a built-in Python function.
#     Using it as a variable name hides that built-in.
#
# Correction:
#     for num in numbers:
#
# Explanation:
#     Use meaningful names such as num or number.


# MISTAKE 3: Printing instead of calculating
#
# Original:
#     print(f"{numbers}")
#
# Problem:
#     You printed the entire list in every iteration.
#     You did not calculate a running total.
#
# Correction:
#     total += num
#
# Explanation:
#     Add each current number to the total variable.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total += num

print("Total:", total)


# 6. CORRECT OUTPUT
# ------------------------------------------------------------

# Total: 150


# 7. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Given:
# numbers = [10, 20, 30, 40, 50]
# total = 0
#
# Iteration 1:
# total = 0 + 10
# total = 10
#
# Iteration 2:
# total = 10 + 20
# total = 30
#
# Iteration 3:
# total = 30 + 30
# total = 60
#
# Iteration 4:
# total = 60 + 40
# total = 100
#
# Iteration 5:
# total = 100 + 50
# total = 150
#
# Final result:
# Total: 150


# 8. UNDERSTAND THE ACCUMULATOR PATTERN
# ------------------------------------------------------------

# An accumulator stores and updates a running result.
#
# General structure:
#
# total = 0
#
# for item in collection:
#     total += item
#
# print(total)
#
# IMPORTANT:
# total = 0
#     Initializes the accumulator.
#
# total += num
#     Adds the current item to the accumulator.
#
# print(total)
#     Displays the final result after the loop.


# 9. ALTERNATIVE APPROACH — BUILT-IN sum()
# ------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

total = sum(numbers)

print("Total:", total)


# Output:
# Total: 150
#
# Note:
# sum() is shorter, but the for-loop solution
# is more useful for practising iteration.


# 10. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Use num instead of int as your loop variable.
#
# 2. Remember:
#       numbers = Entire list
#       num = Current item
#
# 3. Initialize total before the loop:
#       total = 0
#
# 4. Update total inside the loop:
#       total += num
#
# 5. Print the final total outside the loop.
#
# 6. Learn the accumulator pattern.
#    It is used for sums, counts and other calculations.
#
# BEST PRACTICE:
#
# numbers = [10, 20, 30, 40, 50]
# total = 0
#
# for num in numbers:
#     total += num
#
# print("Total:", total)


# ============================================================
# FINAL RESULT
# ============================================================
#
# Attempt 1: TypeError (list + integer).
# Attempt 2: TypeError (same underlying mistake).
# Attempt 3: Printed the entire list repeatedly.
#
# Corrected version:
# Successfully calculates the sum: 150.
#
# KEY LESSONS:
# for num in numbers -> Access each list item.
# total = 0          -> Initialize accumulator.
# total += num       -> Update running total.
# sum(numbers)       -> Built-in alternative.
#
# ============================================================