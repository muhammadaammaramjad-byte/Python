# ============================================================
# TASK 01: NUMBER SEQUENCE
# Topic: range(n)
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Print numbers from 0 to 9.
#
# Requirements:
# - Use a for loop.
# - Use range(10).
# - Print each number on a separate line.
#
# Expected output:
# 0
# 1
# 2
# ...
# 9


# 2. YOUR FIRST ATTEMPT
# ------------------------------------------------------------

for i in range(9):
    print(i)


# 3. OUTPUT OF FIRST ATTEMPT
# ------------------------------------------------------------

# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# MISTAKE 1: Incorrect range limit
#
# Original:
#     for i in range(9):
#
# Problem:
#     range(9) generates numbers from 0 to 8.
#     It does not include 9.
#
# Correction:
#     for i in range(10):
#
# Explanation:
#     range(n) starts from 0 and stops BEFORE n.


# 5. CORRECTED VERSION
# ------------------------------------------------------------

for i in range(10):
    print(i)


# 6. CORRECT OUTPUT
# ------------------------------------------------------------

# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9


# 7. BEST WAY ADVICE
# ------------------------------------------------------------

# Remember:
# range(5) -> 0, 1, 2, 3, 4
# range(10) -> 0, 1, 2, ..., 9
#
# The stopping number is always excluded.


# ============================================================
# TASK 02: MULTIPLICATION TABLE
# Topic: range(a, b)
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Set:
#     number = 5
#
# Requirements:
# - Use a for loop.
# - Use range(1, 11).
# - Multiply number by each loop value.
# - Display the multiplication table from 1 to 10.
#
# Expected output:
# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15
# ...
# 5 x 10 = 50


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

number = 5

for i in range(11):
    print(number * i)


# 3. OUTPUT OF YOUR ORIGINAL CODE
# ------------------------------------------------------------

# 0
# 5
# 10
# 15
# 20
# 25
# 30
# 35
# 40
# 45
# 50


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# MISTAKE 1: Incorrect multiplication symbol
#
# Your attempt:
#     print(number, * , i)
#
# Problem:
#     * is an arithmetic multiplication operator.
#     It cannot be used like that inside print().
#
# Correction:
#     print(number * i)


# MISTAKE 2: Incorrect use of unpacking operator
#
# Your attempt:
#     print(number, * i)
#
# Problem:
#     * before an argument is used for iterable unpacking.
#     An integer is not an iterable.
#
# Correction:
#     print(number * i)


# MISTAKE 3: Incorrect starting value
#
# Original:
#     for i in range(11):
#
# Problem:
#     range(11) starts at 0.
#     Therefore, your table starts with 5 x 0 = 0.
#
# Correction:
#     for i in range(1, 11):
#
# Explanation:
#     range(start, stop) includes start
#     but excludes stop.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

number = 5

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")


# 6. CORRECT OUTPUT
# ------------------------------------------------------------

# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15
# 5 x 4 = 20
# 5 x 5 = 25
# 5 x 6 = 30
# 5 x 7 = 35
# 5 x 8 = 40
# 5 x 9 = 45
# 5 x 10 = 50


# 7. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Given:
#     number = 5
#
# Loop:
#     for i in range(1, 11):
#
# Iterations:
#
#     i = 1 -> 5 * 1 = 5
#     i = 2 -> 5 * 2 = 10
#     i = 3 -> 5 * 3 = 15
#     ...
#     i = 10 -> 5 * 10 = 50
#
# Python repeats the loop 10 times.


# 8. UNDERSTAND range()
# ------------------------------------------------------------

# range(stop)
#     range(10)
#     0, 1, 2, ..., 9
#
# range(start, stop)
#     range(1, 11)
#     1, 2, 3, ..., 10
#
# range(start, stop, step)
#     range(1, 11, 2)
#     1, 3, 5, 7, 9


# 9. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Always identify the required starting number.
#
# 2. Remember that range() excludes the stop value.
#
# 3. Use f-strings to create readable output.
#
# 4. Use meaningful variable names.
#
# 5. Understand the difference:
#
#    print(number * i)
#    Prints only the multiplication result.
#
#    print(f"{number} x {i} = {number * i}")
#    Prints the complete multiplication equation.
#
# BEST PRACTICE:
# Use range(1, 11) when the table must start at 1
# and end at 10.


# ============================================================
# FINAL RESULTS
# ============================================================
#
# TASK 01:
# First attempt: Incorrect range limit.
# Second attempt: Correct!
#
# TASK 02:
# First attempt: SyntaxError (invalid star expression).
# Second attempt: TypeError (integer unpacking).
# Third attempt: Multiplication logic correct, but
#               starting at zero was not required.
# Improved version: Correct multiplication table.
#
# ============================================================
# KEY LESSONS
# ============================================================
#
# range(n)       -> Starts at 0.
# range(a, b)    -> Starts at a, stops before b.
# range(a, b, s) -> Uses step s.
#
# for loop       -> Repeats code for each value.
# *              -> Multiplication operator.
# f-string       -> Formats readable output.
#
# ============================================================