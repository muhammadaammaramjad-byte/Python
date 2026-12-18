
# ==================================================
# TASK 12: FIND THE LARGEST NUMBER
# Topic: Loop + comparison
# ==================================================


# 1. ORIGINAL CODE

numbers = [12, 45, 8, 67, 23, 90, 34]

high = numbers[0]

for numbers > highs:
    print(numbers)

total = 0

for num in numbers:
    total += num

if num > high:
    high = numbers

print(high)


# ==================================================
# 2. MISTAKES SECTION
# ==================================================

# Mistake 1: Incorrect for loop syntax.
#
# Incorrect:
# for numbers > highs:
#
# Problem:
# A for loop needs an iterable and a loop variable.
#
# Correct:
# for num in numbers:
#
# Explanation:
# num receives one number from the list
# during each iteration.


# Mistake 2: Incorrect variable name.
#
# Incorrect:
# highs
#
# Problem:
# You initialized a variable called high,
# but used highs in your comparison.
#
# Correct:
# high
#
# Remember:
# Variable names must match exactly.


# Mistake 3: Using the complete list instead of an item.
#
# Incorrect:
# high = numbers
#
# Problem:
# numbers represents the complete list.
#
# Correct:
# high = num
#
# Explanation:
# num represents the current individual number.


# Mistake 4: Comparison outside the loop.
#
# Incorrect:
# for num in numbers:
#     total += num
#
# if num > high:
#     high = numbers
#
# Problem:
# The comparison happens only after the loop.
# Only the last number is checked.
#
# Correct:
# Put the comparison inside the loop.


# Mistake 5: Using max() incorrectly.
#
# Incorrect:
# print(list(max(numbers)))
#
# Error:
# TypeError: 'int' object is not iterable
#
# Explanation:
# max(numbers) already returns an integer.
# list() is unnecessary.
#
# Correct:
# print(max(numbers))
#
# However, this task specifically asks you
# to practise finding the maximum using a loop.


# ==================================================
# 3. POLISHED VERSION (BEST)
# Using a for loop + if condition
# ==================================================

numbers = [12, 45, 8, 67, 23, 90, 34]

highest = numbers[0]

for num in numbers:
    if num > highest:
        highest = num

print(f"Largest number: {highest}")


# Expected Output:
#
# Largest number: 90


# ==================================================
# 4. UNDERSTANDING THE LOOP
# ==================================================

# Initial value:
# highest = 12
#
# Current number     Highest
# --------------------------
# 12                 12
# 45                 45
# 8                  45
# 67                 67
# 23                 67
# 90                 90
# 34                 90
#
# Final highest value = 90


# ==================================================
# 5. HOW THE CODE WORKS
# ==================================================

# numbers = Complete list.
#
# highest = numbers[0]
# Stores the first number as the initial maximum.
#
# for num in numbers:
# Visits every number in the list.
#
# if num > highest:
# Checks whether the current number is larger.
#
# highest = num
# Updates the largest number.
#
# print(highest)
# Displays the final largest number.


# ==================================================
# 6. ALTERNATIVE METHOD (BUILT-IN FUNCTION)
# ==================================================

numbers = [12, 45, 8, 67, 23, 90, 34]

highest = max(numbers)

print(f"Largest number: {highest}")


# Output:
# Largest number: 90
#
# Advice:
# max() is convenient in real projects.
# Use the loop method when practising logic.


# ==================================================
# 7. IMPORTANT CONCEPTS
# ==================================================

# numbers       = Complete list.
# num           = Current individual number.
# numbers[0]    = First item in the list.
# highest       = Current largest value.
# num > highest = Comparison.
# highest = num = Updates the maximum.
# max()         = Built-in maximum function.


# ==================================================
# 8. BEST WAY ADVICE
# ==================================================

# 1. Use singular names for loop variables.
# 2. Initialize highest with the first list item.
# 3. Put comparisons inside the loop.
# 4. Update highest only when a bigger number appears.
# 5. Do not overwrite your original list.
# 6. Avoid max() when the exercise requires loop logic.
# 7. Remember: max() returns a number, not a list.


# ==================================================
# 9. FINAL CHALLENGE
# ==================================================

# Task 13: Find the Smallest Number
#
# Set:
# numbers = [12, 45, 8, 67, 23, 90, 34]
#
# Requirements:
# 1. Use a for loop.
# 2. Use an if condition.
# 3. Find the smallest number.
# 4. Print the result.
#
# Expected Output:
#
# Smallest number: 8
#
# Rules:
# - Do not use min().
# - Do not use sorted().
# - Use numbers[0] for initialization.
# - Use meaningful variable names.
# ==================================================
numbers = [12, 45, 8, 67, 23, 90, 34]

low = numbers[0]
highest = numbers[0]

for num in numbers:
    if num > highest:
        highest = num

    if num < low:
        low = num

print("Numbers:", numbers)
print("Largest:", highest)
print("Smallest:", low)

# ==================================================

# Numbers: [12, 45, 8, 67, 23, 90, 34]
# Largest: 90
# Smallest: 8