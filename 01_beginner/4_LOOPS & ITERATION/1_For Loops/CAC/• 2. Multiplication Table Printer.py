
# ============================================================
# TASK: MULTIPLICATION TABLE
# Topic: for loop + range() + arithmetic
# ============================================================

# 1. SET MULTIPLICATION NUMBER
number = 6

# 2. LOOP FROM 1 TO 10
for i in range(1, 11):

    # 3. CALCULATE AND DISPLAY RESULT
    result = number * i

    print(f"{number} x {i} = {result}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# 6 x 1 = 6
# 6 x 2 = 12
# 6 x 3 = 18
# 6 x 4 = 24
# 6 x 5 = 30
# 6 x 6 = 36
# 6 x 7 = 42
# 6 x 8 = 48
# 6 x 9 = 54
# 6 x 10 = 60


# ============================================================
# 4. YOUR ORIGINAL CODE
# ============================================================

number = 6

for i in range(1, 11):
    print(f" {number} x {i} = {number * i}")

# RESULT:
# Your original code is completely correct!


# ============================================================
# 5. MISTAKES EXPLAINED & CORRECTED
# ============================================================

# No logical mistakes.
# Only a few improvements are possible.

# IMPROVEMENT 1: EXTRA SPACE

# Your code:
print(f" {number} x {i} = {number * i}")

# Better:
print(f"{number} x {i} = {number * i}")

# Why?
# The original f-string contains an unnecessary
# space before the multiplication number.


# IMPROVEMENT 2: CALCULATE SEPARATELY

# Your code:
print(f"{number} x {i} = {number * i}")

# Alternative:
result = number * i
print(f"{number} x {i} = {result}")

# Why?
# Separating calculation and display makes
# your code easier to read and debug.


# IMPROVEMENT 3: RANGE

# Your code:
range(1, 11)

# This is CORRECT!
#
# Remember:
# range(start, stop)
#
# The starting number is included.
# The stopping number is excluded.
#
# range(1, 11) = 1, 2, 3, ... 10


# ============================================================
# 6. UNDERSTAND THE LOOP
# ============================================================

number = 6

for i in range(1, 11):

    result = number * i

    print(f"{number} x {i} = {result}")

# Execution:
#
# First iteration:
# i = 1
# result = 6 * 1 = 6
#
# Second iteration:
# i = 2
# result = 6 * 2 = 12
#
# Third iteration:
# i = 3
# result = 6 * 3 = 18
#
# ...
#
# Last iteration:
# i = 10
# result = 6 * 10 = 60


# ============================================================
# 7. BEST WAY ADVICE
# ============================================================

# Remember these concepts:

# A. range()
for i in range(1, 11):
    print(i)

# B. MULTIPLICATION
result = 6 * 5

# C. F-STRING
name = "Python"
print(f"I am learning {name}.")

# D. SEPARATE CALCULATION
number = 6
i = 5

result = number * i

print(f"{number} x {i} = {result}")

# IMPORTANT:
# range()       -> Controls repetitions.
# *             -> Performs multiplication.
# f-string      -> Displays formatted output.
# result        -> Stores calculated value.


# ============================================================
# 8. NEW PRACTICE TASK
# TASK: MULTIPLICATION TABLE GENERATOR
# Topic: for + range() + input() + arithmetic
# ============================================================

# REQUIREMENTS:
#
# 1. Ask the user to enter a number.
# 2. Convert the input into an integer.
# 3. Generate its multiplication table.
# 4. Print the table from 1 to 20.
# 5. Use a for loop.
# 6. Use an f-string.
#
# EXPECTED EXAMPLE:
#
# Enter a number: 7
#
# 7 x 1 = 7
# 7 x 2 = 14
# 7 x 3 = 21
# ...
# 7 x 20 = 140
#
# YOUR CHALLENGE:
# Write the code yourself.
# Don't copy the previous solution directly.
# ============================================================


# TASK: MULTIPLICATION TABLE GENERATOR
# Topic: for + range() + input() + arithmetic

# 1. Ask user for a number
number = int(input("Enter a number: "))

# 2. Generate multiplication table from 1 to 20
for i in range(1, 21):

    # 3. Calculate result
    result = number * i

    # 4. Display result
    print(f"{number} x {i} = {result}")
