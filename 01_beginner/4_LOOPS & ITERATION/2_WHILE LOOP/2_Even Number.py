
# ============================================================
# TOPIC: EVEN NUMBER COUNTER
# CONCEPTS: while + if + increment + counter
# LEVEL: BEGINNER
# ============================================================


# ============================================================
# 1. POLISHED VERSION — RECOMMENDED APPROACH
# ============================================================

count = 1
even_count = 0

while count <= 20:

    if count % 2 == 0:
        print(count)
        even_count += 1

    count += 1

print("Total even numbers:", even_count)


# ============================================================
# 2. EXPECTED OUTPUT
# ============================================================

# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20
# Total even numbers: 10


# ============================================================
# 3. UNDERSTANDING THE LOGIC
# ============================================================

# STEP 1: INITIALIZE VARIABLES

count = 1
even_count = 0

# count:
# Stores the current number being checked.
#
# even_count:
# Stores how many even numbers have been found.


# STEP 2: CHECK NUMBERS FROM 1 TO 20

while count <= 20:

    # STEP 3: CHECK WHETHER THE NUMBER IS EVEN

    if count % 2 == 0:

        print(count)

        # STEP 4: INCREASE THE EVEN NUMBER COUNTER

        even_count += 1

    # STEP 5: MOVE TO THE NEXT NUMBER

    count += 1


# STEP 6: DISPLAY THE FINAL COUNT

print("Total even numbers:", even_count)


# ============================================================
# 4. IMPORTANT CONCEPT — MODULO OPERATOR (%)
# ============================================================

# % gives the remainder after division.

print(4 % 2)  # 0 → Even
print(5 % 2)  # 1 → Odd
print(8 % 2)  # 0 → Even
print(9 % 2)  # 1 → Odd

# RULE:
#
# number % 2 == 0  → Even number
# number % 2 != 0  → Odd number


# ============================================================
# 5. YOUR FIRST ATTEMPT — MISTAKES
# ============================================================

# YOUR CODE:

# count = 1
# even_count = 0
#
# while count < 20:
#     print(count)
#     count += 2

# MISTAKE 1:
# You started from 1 and increased by 2.
#
# This produces odd numbers:
# 1, 3, 5, 7, 9, ...
#
# CORRECTION:
# Start from 1 and increase by 1.
# Use an if statement to identify even numbers.


# MISTAKE 2:
# You did not use an if statement.
#
# The requirement was to print only even numbers.
#
# CORRECTION:
# if count % 2 == 0:
#     print(count)


# MISTAKE 3:
# You created even_count but never updated it.
#
# CORRECTION:
# even_count += 1
#
# Put this inside the if block so it increases
# only when an even number is found.


# MISTAKE 4:
# You used count < 20.
#
# This condition excludes 20.
#
# CORRECTION:
# Use count <= 20 to include 20.


# ============================================================
# 6. YOUR SECOND ATTEMPT — REVIEW
# ============================================================

count = 2
even_count = 20

while count < even_count:
    print(count)
    count += 2

print("This is limit:", even_count)

# YOUR SECOND ATTEMPT IS VALID FOR PRINTING EVEN NUMBERS
# FROM 2 TO 18.
#
# However, there are two improvements:
#
# 1. even_count is not actually counting anything.
#    You assigned it the value 20, so it represents
#    the upper limit, not the number of even values.
#
# 2. Your condition count < even_count excludes 20.
#    Use count <= 20 if you want to include 20.
#
# BETTER VARIABLE NAMES:
#
# limit = 20
# count = 2
# even_count = 0


# ============================================================
# 7. ALTERNATIVE VERSION — MORE EFFICIENT FOR THIS TASK
# ============================================================

# Because we already know that even numbers increase by 2,
# we can skip the if statement.

count = 2
even_count = 0

while count <= 20:

    print(count)
    even_count += 1

    count += 2

print("Total even numbers:", even_count)

# OUTPUT:
#
# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20
# Total even numbers: 10


# ============================================================
# 8. WHICH APPROACH SHOULD YOU USE?
# ============================================================

# APPROACH 1:
#
# count = 1
# while count <= 20:
#     if count % 2 == 0:
#         print(count)
#     count += 1
#
# Best for:
# Learning conditions and checking even/odd numbers.
#
#
# APPROACH 2:
#
# count = 2
# while count <= 20:
#     print(count)
#     count += 2
#
# Best for:
# Generating even numbers directly without checking
# every number.


# ============================================================
# 9. BEST-WAY ADVICE
# ============================================================

# 1. Understand the requirement before writing code.
#
# 2. Separate these three responsibilities:
#
#    count       → current number
#    if          → checks whether it is even
#    even_count  → counts how many even numbers are found
#
# 3. Update the main counter outside the if block.
#    Otherwise, odd numbers could cause an infinite loop.
#
# 4. Update even_count only inside the if block.
#
# 5. Use <= when the final limit must be included.
#
# 6. Choose direct counting by 2 when you already know
#    you only need even numbers.


# ============================================================
# 10. PRACTICE TASKS
# ============================================================

# TASK 1: ODD NUMBER COUNTER
#
# Requirements:
# 1. Start count = 1.
# 2. Check numbers from 1 to 20.
# 3. Print only odd numbers.
# 4. Count how many odd numbers exist.
#
# Expected output:
# 1, 3, 5, 7, 9, 11, 13, 15, 17, 19
# Total odd numbers: 10
# ============
# TASK 1: ODD NUMBER COUNTER
# Topic: while + if + modulo + increment

count = 1
odd_counter = 0

while count <= 20:

    if count % 2 != 0:
        print(count)
        odd_counter += 1

    count += 1

print("Total odd numbers:", odd_counter)
# ============

# TASK 2: MULTIPLES OF 5
#
# Requirements:
# 1. Start count = 1.
# 2. Check numbers from 1 to 50.
# 3. Print numbers divisible by 5.
# 4. Count how many multiples of 5 exist.
#
# Expected output:
# 5, 10, 15, 20, 25, 30, 35, 40, 45, 50
# Total multiples: 10
# ============
# TASK 2: MULTIPLES OF 5
# Topic: while + if + modulo + counter

count = 1
total = 0

while count <= 50:

    if count % 5 == 0:
        print(count)
        total += 1

    count += 1

print("Total multiples:", total)
# ============
# TASK 2: MULTIPLES OF 5
# Topic: while + increment by 5

count = 5
num = 50
total = 0

while count <= num:

    print(count)
    total += 1
    count += 5

print("Total multiples:", total)
# ============

# TASK 3: EVEN NUMBER SUM
#
# Requirements:
# 1. Start count = 1.
# 2. Check numbers from 1 to 20.
# 3. Find only even numbers.
# 4. Add them to total = 0.
# 5. Print the final sum.
#
# Expected output:
# Total even sum: 110
# ============
# TASK 3: EVEN NUMBER SUM
# Topic: while + if + modulo + accumulator

count = 1
total = 0

while count <= 20:

    if count % 2 == 0:
        total += count

    count += 1

print("Total even sum:", total)
# ============

# ============================================================
# FINAL CONCEPT
# ============================================================

# while       → repeats while a condition is True.
# if          → makes a decision.
# %           → checks the remainder.
# += 1        → increases a counter.
# even_count  → tracks how many even numbers are found.
#
# REMEMBER:
# A number counter and a result counter have different jobs.
# ============================================================
