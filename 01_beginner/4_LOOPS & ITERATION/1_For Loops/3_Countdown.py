# ============================================================
# TASK 04: COUNTDOWN
# Topic: range(start, stop, step)
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Print numbers from 10 down to 1.
#
# Requirements:
# - Use a for loop.
# - Use range(10, 0, -1).
# - Print each number on a separate line.
# - After the loop finishes, print "Time's up!"
#
# Expected output:
# 10
# 9
# 8
# ...
# 2
# 1
# Time's up!


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

a = 1
a = 10
b = 1

for i in range(a, b, -1):
    print(i, "Time's up!")


# 3. OUTPUT OF YOUR ORIGINAL CODE
# ------------------------------------------------------------

# 10 Time's up!
# 9 Time's up!
# 8 Time's up!
# 7 Time's up!
# 6 Time's up!
# 5 Time's up!
# 4 Time's up!
# 3 Time's up!
# 2 Time's up!


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# MISTAKE 1: Unnecessary variable assignment
#
# Original:
#     a = 1
#     a = 10
#
# Problem:
#     You assigned 1 to a, then immediately replaced it
#     with 10.
#
# Correction:
#     start = 10
#
# Explanation:
#     The first assignment has no effect on the final result.


# MISTAKE 2: Incorrect stop value
#
# Original:
#     b = 1
#     range(a, b, -1)
#
# Problem:
#     range() excludes its stop value.
#     Therefore, the countdown stops at 2.
#
# Correction:
#     range(10, 0, -1)
#
# Explanation:
#     Use 0 as the stop value to include 1.


# MISTAKE 3: Incorrect print placement
#
# Original:
#     for i in range(a, b, -1):
#         print(i, "Time's up!")
#
# Problem:
#     "Time's up!" prints during every loop iteration.
#
# Requirement:
#     Print it only AFTER the countdown finishes.
#
# Correction:
#     for i in range(10, 0, -1):
#         print(i)
#
#     print("Time's up!")
#
# Explanation:
#     The print statement must be outside the loop.
#     Keep it unindented.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

for number in range(10, 0, -1):
    print(number)

print("Time's up!")


# 6. CORRECT OUTPUT
# ------------------------------------------------------------

# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1
# Time's up!


# 7. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# range(10, 0, -1)
#
# start = 10
# stop  = 0 (excluded)
# step  = -1
#
# Iterations:
#
# number = 10
# number = 9
# number = 8
# number = 7
# number = 6
# number = 5
# number = 4
# number = 3
# number = 2
# number = 1
#
# Next value would be 0.
# But 0 is excluded.
# Therefore, the loop stops.
#
# After the loop:
# print("Time's up!")
#
# This statement executes only once.


# 8. UNDERSTAND NEGATIVE STEP
# ------------------------------------------------------------

# Positive step:
# range(1, 6, 1)
# Output: 1, 2, 3, 4, 5
#
# Negative step:
# range(5, 0, -1)
# Output: 5, 4, 3, 2, 1
#
# Important:
# - Positive step = Counting forward.
# - Negative step = Counting backward.


# 9. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Use a negative step for countdowns.
#
# 2. Remember that the stop value is excluded.
#
# 3. Use meaningful variable names.
#    number is clearer than i for this example.
#
# 4. Understand indentation:
#
#    for number in range(10, 0, -1):
#        print(number)
#
#    print("Time's up!")
#
# 5. Statements inside the loop repeat.
#    Statements outside the loop run after it finishes.
#
# SHORT VERSION:
#
# for number in range(10, 0, -1):
#     print(number)
# print("Time's up!")
#
# This is the cleanest solution for this task.


# ============================================================
# FINAL RESULT
# ============================================================
#
# Original attempt:
# - Unnecessary variable reassignment.
# - Incorrect stop value (1 excluded).
# - "Time's up!" placed inside the loop.
#
# Corrected version:
# - Counts from 10 down to 1.
# - Prints "Time's up!" once after the loop.
#
# KEY LESSON:
# range(10, 0, -1)
# Counts backward from 10 to 1.
#
# Indentation determines whether code runs
# inside or outside the loop.
# ============================================================