
# ============================================================
# TOPIC: CALCULATE TOTAL
# CONCEPTS: while loop + accumulator + increment
# LEVEL: BEGINNER
# ============================================================


# ============================================================
# 1. POLISHED VERSION
# ============================================================

count = 1
total = 0

while count <= 10:
    total += count
    count += 1

print("Total:", total)


# ============================================================
# 2. EXPECTED OUTPUT
# ============================================================

# Total: 55


# ============================================================
# 3. UNDERSTANDING THE LOGIC
# ============================================================

# STEP 1: INITIALIZE VARIABLES

count = 1
total = 0

# count = 1
# Starts the counting process from 1.
#
# total = 0
# Stores the running sum.
# It starts at zero because nothing has been added yet.


# STEP 2: START THE WHILE LOOP

while count <= 10:

    # STEP 3: ADD CURRENT NUMBER TO TOTAL

    total += count

    # STEP 4: INCREASE THE COUNTER

    count += 1


# STEP 5: DISPLAY FINAL RESULT

print("Total:", total)


# ============================================================
# 4. HOW THE ACCUMULATOR WORKS
# ============================================================

# An accumulator stores and updates a running result.
#
# total += count
#
# This is the same as:
#
# total = total + count
#
# Each loop adds the current number to total.


# STEP-BY-STEP CALCULATION:
#
# count    total
# ----------------
# 1        1
# 2        3
# 3        6
# 4        10
# 5        15
# 6        21
# 7        28
# 8        36
# 9        45
# 10       55
#
# FINAL TOTAL = 55


# ============================================================
# 5. MISTAKES — EXPLAINED AND CORRECTED
# ============================================================


# MISTAKE 1: USING A SEMICOLON INSTEAD OF A COLON

# YOUR CODE:
#
# while count < 10;
#
# ERROR:
# SyntaxError: invalid syntax
#
# WHY?
# Python requires a colon (:) at the end of a while statement.
#
# CORRECT:
#
# while count < 10:
#     print(count)


# ------------------------------------------------------------
# MISTAKE 2: USING count < 10
# ------------------------------------------------------------

# YOUR CODE:
#
# count = 1
# total = 0
#
# while count < 10:
#     total += count
#     count += 1
#
# print(total)
#
# OUTPUT:
# 45
#
# WHY?
# The condition count < 10 allows numbers 1 through 9.
# When count becomes 10, the condition is False.
# Therefore, 10 is never added.


# CORRECT VERSION 1:

count = 1
total = 0

while count <= 10:
    total += count
    count += 1

print("Total:", total)


# CORRECT VERSION 2:

count = 1
total = 0

while count < 11:
    total += count
    count += 1

print("Total:", total)

# Both versions produce 55.


# ------------------------------------------------------------
# MISTAKE 3: REUSING VARIABLES WITHOUT RESETTING THEM
# ------------------------------------------------------------

# YOUR SECOND ATTEMPT:
#
# while count < 11:
#     total += count
#     count += 1
#
# WHY DID THIS WORK?
#
# After your first loop:
# count = 10
# total = 45
#
# Your second loop continued from those values.
#
# It added 10 to the existing total:
# 45 + 10 = 55
#
# IMPORTANT:
# The second loop did not calculate the entire sum again.
# It continued the previous calculation.


# CORRECT WAY TO START A FRESH CALCULATION:

count = 1
total = 0

while count <= 10:
    total += count
    count += 1

print("Total:", total)


# ============================================================
# 6. BEST-WAY ADVICE
# ============================================================

# 1. Initialize your accumulator before the loop.
#
#    total = 0
#
# 2. Add the current value inside the loop.
#
#    total += count
#
# 3. Update the counter inside the loop.
#
#    count += 1
#
# 4. Choose the correct stopping condition.
#
#    count <= 10
#
# 5. Print the final result AFTER the loop.
#
# 6. Reset variables when starting a fresh calculation.
#
# PROFESSIONAL HABIT:
# Keep these responsibilities separate:
#
# count  → controls the loop.
# total  → stores the accumulated result.


# ============================================================
# 7. PRACTICE TASKS
# ============================================================


# TASK 1: SUM FROM 1 TO 20
#
# Requirements:
# 1. Start count = 1.
# 2. Start total = 0.
# 3. Use a while loop.
# 4. Add numbers from 1 to 20.
# 5. Print the final total.
#
# Expected output:
# Total: 210
count = 1
total = 0

while count <= 20:
    total += count
    count += 1

print("Total:", total)

# TASK 2: SUM OF EVEN NUMBERS
#
# Requirements:
# 1. Start count = 1.
# 2. Start total = 0.
# 3. Check numbers from 1 to 20.
# 4. Add only even numbers.
# 5. Print the final total.
#
# Expected output:
# Total: 110
count = 1
total = 0

while count <= 20:

    if count % 2 == 0:
        total += count

    count += 1

print("Total:", total)

# TASK 3: SUM OF ODD NUMBERS
#
# Requirements:
# 1. Start count = 1.
# 2. Start total = 0.
# 3. Check numbers from 1 to 20.
# 4. Add only odd numbers.
# 5. Print the final total.
#
# Expected output:
# Total: 100
count = 1
total = 0

while count <= 20:

    if count % 2 != 0:
        total += count

    count += 1

print("Total:", total)

# TASK 4: MULTIPLICATION ACCUMULATOR
#
# Requirements:
# 1. Start count = 1.
# 2. Start total = 0.
# 3. Use a while loop.
# 4. Add count * 5 to total.
# 5. Repeat until count reaches 10.
# 6. Print the final total.
#
# Expected output:
# Total: 275
# TASK 4: MULTIPLICATION ACCUMULATOR
# Topic: while + multiplication + accumulator

count = 1
total = 0

while count <= 10:

    total += count * 5

    count += 1

print("Total:", total)

# ============================================================
# FINAL CONCEPT
# ============================================================

# ACCUMULATOR:
# A variable that stores a running result.
#
# total = 0
# total += count
#
# COUNTER:
# A variable that controls repetition.
#
# count = 1
# count += 1
#
# REMEMBER:
# The counter controls the loop.
# The accumulator stores the result.
# ============================================================
