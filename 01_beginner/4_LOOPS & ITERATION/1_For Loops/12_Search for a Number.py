
# ==================================================
# TASK 14: Search for a Number
# Topic: for loop + if-else
# ==================================================

numbers = [10, 25, 30, 45, 50]
search_number = 30

# Goal:
# Check whether search_number exists in the list.
#
# Expected output:
# Number found: 30


# ==================================================
# 1. YOUR MISTAKE
# ==================================================

# Your code:
#
# for num in numbers:
#     if num += 1:
#         search_number
#
# Error:
# SyntaxError: invalid syntax


# Mistake 1:
# You used += inside an if condition.
#
# Incorrect:
# if num += 1:
#
# Why?
# += is an assignment operator.
# It adds a value and updates a variable.
# It does not check a condition.
#
# Correct:
# if num == search_number:
#
# == compares two values.
# It returns True or False.


# Mistake 2:
# You wrote search_number without print().
#
# Incorrect:
#     search_number
#
# Correct:
#     print(search_number)
#
# print() displays a value on the screen.


# ==================================================
# 2. POLISHED SOLUTION — USING FOR LOOP + IF-ELSE
# ==================================================

numbers = [10, 25, 30, 45, 50]
search_number = 30

found = False

for num in numbers:
    if num == search_number:
        print(f"Number found: {num}")
        found = True
        break

if not found:
    print(f"Number not found: {search_number}")


# ==================================================
# 3. EXPECTED OUTPUT
# ==================================================

# Number found: 30


# ==================================================
# 4. UNDERSTANDING THE CODE
# ==================================================

# found = False
# Initially, assume the number is not found.

# for num in numbers:
# Checks each number in the list, one by one.

# if num == search_number:
# Compares the current number with the target.

# print(...)
# Displays the number when a match is found.

# found = True
# Records that the number exists.

# break
# Stops the loop immediately after finding the number.

# if not found:
# Runs only when the loop finishes without finding a match.


# ==================================================
# 5. STEP-BY-STEP EXECUTION
# ==================================================

# search_number = 30
#
# Loop 1: num = 10
# 10 == 30 -> False
#
# Loop 2: num = 25
# 25 == 30 -> False
#
# Loop 3: num = 30
# 30 == 30 -> True
#
# Output: Number found: 30
# found = True
# break stops the loop.
#
# Numbers 45 and 50 are not checked.


# ==================================================
# 6. IMPORTANT CONCEPTS
# ==================================================

# =       Assignment operator
# ==      Equality comparison
# +=      Add and assign
# if      Checks a condition
# else    Runs when the if condition is False
# break   Stops the loop
# not     Reverses True/False


# ==================================================
# 7. ALTERNATIVE — WITHOUT A FOR LOOP
# ==================================================

# Python has an 'in' operator for membership checking.

# if search_number in numbers:
#     print(f"Number found: {search_number}")
# else:
#     print(f"Number not found: {search_number}")

# This is shorter, but your task is to practise
# searching with a loop, so use the first solution.


# ==================================================
# 8. BEST WAY ADVICE
# ==================================================

# 1. Use == when comparing two values.
# 2. Use = when assigning a value.
# 3. Use += when updating a variable.
# 4. Use break when you no longer need to search.
# 5. Use a Boolean variable like found to remember
#    whether a match was found.


# ==================================================
# 9. FINAL CHALLENGE
# ==================================================

# Task 15: Count Occurrences of a Number
# Topic: for loop + if + counter
#
# Set:
# numbers = [10, 20, 30, 20, 40, 20, 50]
# search_number = 20
#
# Count how many times search_number appears.
#
# Expected output:
# Number 20 appears: 3 times
#
# Rules:
# 1. Use a for loop.
# 2. Use an if condition.
# 3. Use a counter variable.
# 4. Do not use .count().

# ==================================================
numbers = [10, 20, 30, 20, 40, 20, 50]

search_number = 20
count = 0

for num in numbers:
    if num == search_number:
        print(f"Number found: {num}")
        count += 1

print(f"Number {search_number} appears: {count} times")

# ==================================================

# Number found: 20
# Number found: 20
# Number found: 20
# Total occurrences: 3

# ==================================================