# ============================================================
# TASK 03: EVEN NUMBERS
# Topic: range(start, stop, step)
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Print all even numbers from 2 to 20 (inclusive).
#
# Requirements:
# - Use a for loop.
# - Use range(start, stop, step).
# - Start counting from 2.
# - Increase by 2 each time.
# - Include 20 in the output.
#
# Expected output:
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


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

a = 2
b = 20

for i in range(a, b, 2):
    print(i)


# 3. OUTPUT OF FIRST ATTEMPT
# ------------------------------------------------------------

# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# MISTAKE 1: Missing colon (:)
#
# Your attempt:
#     for i in range(a, b, 2)
#
# Error:
#     SyntaxError: expected ':'
#
# Problem:
#     Python requires a colon at the end of a for statement.
#
# Correction:
#     for i in range(a, b, 2):
#
# Explanation:
#     The colon tells Python that the loop body starts next.


# MISTAKE 2: Incorrect stop value
#
# Your first attempt:
#     b = 20
#     range(a, b, 2)
#
# Problem:
#     range() excludes the stop value.
#     Therefore, 20 is not included.
#
# Correction:
#     b = 21
#     range(a, b, 2)
#
# Explanation:
#     The stop value must be greater than 20
#     to include 20 in the sequence.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

start = 2
stop = 21
step = 2

for number in range(start, stop, step):
    print(number)


# 6. OUTPUT
# ------------------------------------------------------------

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


# 7. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# range(2, 21, 2)
#
# start = 2
# stop  = 21 (excluded)
# step  = 2
#
# Iterations:
#
# i = 2
# i = 4
# i = 6
# i = 8
# i = 10
# i = 12
# i = 14
# i = 16
# i = 18
# i = 20
#
# Next value would be 22.
# 22 is greater than the stop value.
# Therefore, the loop stops.


# 8. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Remember the range() structure:
#
#    range(start, stop, step)
#
# 2. Start = First number.
#
# 3. Stop = Boundary that is excluded.
#
# 4. Step = Amount added each iteration.
#
# 5. To include 20, use 21 as the stop value.
#
# 6. Meaningful variable names improve readability.
#
# SHORT VERSION:
#
# for number in range(2, 21, 2):
#     print(number)
#
# This is also completely correct.


# ============================================================
# FINAL RESULT
# ============================================================
#
# First attempt: SyntaxError (missing colon).
# Second attempt: Correct loop, but 20 excluded.
# Third attempt: Correct output.
#
# Status: Successfully completed.
#
# KEY LESSON:
# range(2, 21, 2)
# Starts at 2, increases by 2, stops before 21.
# ============================================================