# ============================================================
# PYTHON DAY 4: NESTED LOOPS — PATTERN PRACTICE
# ============================================================


# ------------------------------------------------------------
# TASK 1: PRINT ROW AND COLUMN VALUES
# ------------------------------------------------------------

for i in range(3):
    for j in range(3):
        print(i, j)

# OUTPUT:
# 0 0
# 0 1
# 0 2
# 1 0
# 1 1
# 1 2
# 2 0
# 2 1
# 2 2

# EXPLANATION:
# Outer loop controls i.
# Inner loop controls j.
#
# First outer iteration: i = 0
# Inner loop: j = 0, 1, 2
#
# Second outer iteration: i = 1
# Inner loop: j = 0, 1, 2
#
# Third outer iteration: i = 2
# Inner loop: j = 0, 1, 2
#
# IMPORTANT:
# print(i, j) moves to a new line after every pair.


# ------------------------------------------------------------
# TASK 2: SQUARE STAR PATTERN
# ------------------------------------------------------------

for i in range(5):
    for j in range(5):
        print("*", end="")
    print()

# OUTPUT:
# *****
# *****
# *****
# *****
# *****

# EXPLANATION:
# Outer loop = 5 rows.
# Inner loop = 5 stars in each row.
#
# Total stars = 5 * 5 = 25.
#
# print("*", end="") keeps stars on the same line.
# print() moves to the next row.


# ------------------------------------------------------------
# TASK 3: DECREASING STAR TRIANGLE
# ------------------------------------------------------------

for i in range(5, 0, -1):
    for j in range(i):
        print("*", end="")
    print()

# OUTPUT:
# *****
# ****
# ***
# **
# *

# EXPLANATION:
# range(5, 0, -1) generates:
# 5, 4, 3, 2, 1
#
# i = 5 -> 5 stars
# i = 4 -> 4 stars
# i = 3 -> 3 stars
# i = 2 -> 2 stars
# i = 1 -> 1 star
#
# range(i) repeats the inner loop i times.


# ------------------------------------------------------------
# TASK 4: RIGHT-ALIGNED INCREASING STAR TRIANGLE
# ------------------------------------------------------------

for i in range(1, 6):

    # Print spaces first
    for j in range(5 - i):
        print(" ", end="")

    # Print stars second
    for j in range(i):
        print("*", end="")

    # Move to next row
    print()

# OUTPUT:
#     *
#    **
#   ***
#  ****
# *****

# EXPLANATION:
# This pattern uses TWO inner loops.
#
# First inner loop = spaces.
# Second inner loop = stars.
#
# Row 1:
# Spaces = 5 - 1 = 4
# Stars  = 1
#
# Row 2:
# Spaces = 5 - 2 = 3
# Stars  = 2
#
# Row 3:
# Spaces = 5 - 3 = 2
# Stars  = 3
#
# Row 4:
# Spaces = 5 - 4 = 1
# Stars  = 4
#
# Row 5:
# Spaces = 5 - 5 = 0
# Stars  = 5


# ------------------------------------------------------------
# TASK 5: RIGHT-ALIGNED DECREASING STAR TRIANGLE
# ------------------------------------------------------------

for i in range(5, 0, -1):

    # Print spaces first
    for j in range(5 - i):
        print(" ", end="")

    # Print stars second
    for j in range(i):
        print("*", end="")

    print()

# OUTPUT:
# *****
#  ****
#   ***
#    **
#     *

# EXPLANATION:
# range(5, 0, -1) generates:
# 5, 4, 3, 2, 1
#
# Row 1:
# Spaces = 5 - 5 = 0
# Stars  = 5
#
# Row 2:
# Spaces = 5 - 4 = 1
# Stars  = 4
#
# Row 3:
# Spaces = 5 - 3 = 2
# Stars  = 3
#
# Row 4:
# Spaces = 5 - 2 = 3
# Stars  = 2
#
# Row 5:
# Spaces = 5 - 1 = 4
# Stars  = 1


# ------------------------------------------------------------
# TASK 6: INCREASING NUMBER TRIANGLE
# ------------------------------------------------------------

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# OUTPUT:
# 1
# 12
# 123
# 1234
# 12345

# EXPLANATION:
# range(1, i + 1) generates numbers from 1 to i.
#
# i = 1 -> j = 1
# i = 2 -> j = 1, 2
# i = 3 -> j = 1, 2, 3
# i = 4 -> j = 1, 2, 3, 4
# i = 5 -> j = 1, 2, 3, 4, 5
#
# i controls how many numbers appear in each row.
# j controls which numbers are printed.


# ------------------------------------------------------------
# TASK 7: MULTIPLICATION TABLE GRID
# ------------------------------------------------------------

for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end=" ")
    print()

# OUTPUT:
# 1 2 3 4 5
# 2 4 6 8 10
# 3 6 9 12 15
# 4 8 12 16 20
# 5 10 15 20 25

# EXPLANATION:
# i = row number.
# j = column number.
# i * j = multiplication result.
#
# First row:
# 1*1, 1*2, 1*3, 1*4, 1*5
#
# Second row:
# 2*1, 2*2, 2*3, 2*4, 2*5
#
# Total calculations = 5 * 5 = 25.


# ============================================================
# MISTAKES SECTION
# ============================================================

# MISTAKE 1: SIX STARS IN THE FIRST ROW
#
# YOUR CODE:
#
# for i in range(6, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     print()
#
# OUTPUT:
# ******
# *****
# ****
# ***
# **
# *
#
# WHY?
# range(6, 0, -1) starts at 6.
# Therefore, the first row contains 6 stars.
#
# CORRECTED:
#
# for i in range(5, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     print()
#
# OUTPUT:
# *****
# ****
# ***
# **
# *


# MISTAKE 2: EXTRA REPL PROMPT
#
# YOUR INPUT:
# >>> >>> for i in range(1, 6):
#
# WHY?
# >>> is the Python interactive shell prompt.
# You should not type it as part of your Python code.
#
# CORRECT:
# >>> for i in range(1, 6):
#
# In a .py file, write only:
# for i in range(1, 6):


# MISTAKE 3: UNDERSTANDING SPACES AND STARS
#
# CORRECT ORDER:
#
# for i in range(1, 6):
#     for j in range(5 - i):
#         print(" ", end="")
#
#     for j in range(i):
#         print("*", end="")
#
#     print()
#
# WHY?
# Spaces must be printed before stars.
# If you reverse the two loops, the alignment changes.


# MISTAKE 4: UNDERSTANDING THE RANGE STOP VALUE
#
# range(1, 6) -> 1, 2, 3, 4, 5
# range(5, 0, -1) -> 5, 4, 3, 2, 1
# range(1, i + 1) -> 1 up to i
# range(i) -> 0 up to i - 1
#
# Remember:
# The stop value is excluded.


# ============================================================
# BEST WAY TO THINK ABOUT NESTED LOOPS
# ============================================================

# 1. OUTER LOOP:
#    Controls how many rows you print.
#
# 2. FIRST INNER LOOP:
#    Can print spaces.
#
# 3. SECOND INNER LOOP:
#    Can print stars or numbers.
#
# 4. end="":
#    Keeps output on the same line.
#
# 5. print():
#    Moves output to the next line.
#
# 6. INDENTATION:
#    Determines which loop controls each statement.
#
# 7. TRACE YOUR CODE:
#    Write down i, j, spaces, and stars for each row.
#
# EXAMPLE:
#
# for i in range(1, 4):
#     for j in range(3 - i):
#         print(" ", end="")
#     for j in range(i):
#         print("*", end="")
#     print()
#
# Row 1 -> 2 spaces + 1 star
# Row 2 -> 1 space  + 2 stars
# Row 3 -> 0 spaces + 3 stars


# ============================================================
# ONLY ONE NEW PRACTICE TASK
# ============================================================

# TASK: PYRAMID STAR PATTERN
#
# Topic:
# Nested loops + spaces + stars + range()
#
# REQUIREMENTS:
#
# 1. Use an outer loop with range(1, 6).
# 2. Use one inner loop to print spaces.
# 3. Use another inner loop to print stars.
# 4. Use print() to move to the next row.
#
# EXPECTED OUTPUT:
#
#     *
#    ***
#   *****
#  *******
# *********
#
# HINT:
#
# Spaces = 5 - i
# Stars  = 2 * i - 1
#
# Write the complete code yourself.
# Do not copy a solution.
# ============================================================

for i in range(1, 6):

    # Print leading spaces
    for j in range(5 - i):
        print(" ", end="")

    # Print pyramid stars
    for j in range(2 * i - 1):
        print("*", end="")

    # Move to the next row
    print()

# =============================================================

# Outer loop: Controls rows (1 to 5)
for i in range(1, 6):

    # 1. Print leading spaces
    for j in range(5 - i):
        print(" ", end="")

    # 2. Print increasing stars
    for j in range(i):
        print("*", end="")

    # 3. Print additional stars
    for z in range(1, i):
        print("*", end="")

    # 4. Move to the next row
    print()
