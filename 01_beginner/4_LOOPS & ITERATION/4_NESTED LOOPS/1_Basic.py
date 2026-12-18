# ============================================================
# PYTHON DAY 4: NESTED LOOPS
# Topics:
# 1. Loop inside a loop
# 2. print() and end=""
# 3. Square pattern
# 4. Triangle pattern
# 5. Row and column values
# 6. Multiplication table
# ============================================================


# ------------------------------------------------------------
# 1. BASIC NESTED LOOP
# ------------------------------------------------------------

for i in range(3):
    for j in range(3):
        print("*", end="")
    print()

# OUTPUT:
# ***
# ***
# ***
#
# EXPLANATION:
# Outer loop (i) = controls rows.
# Inner loop (j) = controls columns.
#
# i = 0 -> inner loop prints *** 
# i = 1 -> inner loop prints ***
# i = 2 -> inner loop prints ***
#
# print("*", end="") keeps printing on the same line.
# print() moves to the next line after each row.


# ------------------------------------------------------------
# 2. UNDERSTANDING i AND j
# ------------------------------------------------------------

for i in range(3):
    for j in range(3):
        print(i, j, end=" | ")
    print()

# OUTPUT:
# 0 0 | 0 1 | 0 2 |
# 1 0 | 1 1 | 1 2 |
# 2 0 | 2 1 | 2 2 |
#
# EXPLANATION:
# i = row number
# j = column number
#
# First row:
# i = 0, j = 0
# i = 0, j = 1
# i = 0, j = 2
#
# Second row:
# i = 1, j = 0
# i = 1, j = 1
# i = 1, j = 2


# ------------------------------------------------------------
# 3. range() AND COLON
# ------------------------------------------------------------

for i in range(1, 5):
    print(i)

# OUTPUT:
# 1
# 2
# 3
# 4
#
# IMPORTANT:
# range(1, 5) starts at 1 and stops before 5.
#
# Every for statement must end with a colon (:).
#
# WRONG:
# for i in range(1, 5)
#
# CORRECT:
# for i in range(1, 5):


# ------------------------------------------------------------
# 4. UNDERSTANDING range(i)
# ------------------------------------------------------------

for i in range(1, 5):
    for j in range(i):
        print(j, end=" ")
    print()

# OUTPUT:
# 0
# 0 1
# 0 1 2
# 0 1 2 3
#
# EXPLANATION:
# When i = 1, range(i) = range(1)
# j prints: 0
#
# When i = 2, range(i) = range(2)
# j prints: 0 1
#
# When i = 3, range(i) = range(3)
# j prints: 0 1 2
#
# When i = 4, range(i) = range(4)
# j prints: 0 1 2 3


# ------------------------------------------------------------
# 5. TRIANGLE PATTERN
# ------------------------------------------------------------

for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()

# OUTPUT:
# *
# **
# ***
# ****
#
# EXPLANATION:
# Outer loop controls the number of rows.
# Inner loop controls the number of stars.
#
# Row 1 -> 1 star
# Row 2 -> 2 stars
# Row 3 -> 3 stars
# Row 4 -> 4 stars


# ------------------------------------------------------------
# 6. TRIANGLE WITH EXTRA STAR
# ------------------------------------------------------------

for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print("*")

# OUTPUT:
# **
# ***
# ****
# *****
#
# EXPLANATION:
# The inner loop prints i stars.
# print("*") prints one additional star.
#
# Therefore:
# Row 1 -> 1 + 1 = 2 stars
# Row 2 -> 2 + 1 = 3 stars
# Row 3 -> 3 + 1 = 4 stars
# Row 4 -> 4 + 1 = 5 stars


# ------------------------------------------------------------
# 7. PRINTING NEW LINES INSIDE THE INNER LOOP
# ------------------------------------------------------------

for i in range(1, 5):
    for j in range(i):
        print()
    print("*", end="")

# OUTPUT:
#
# *
#
#
# *
#
#
#
# *
#
#
#
#
# *
#
# EXPLANATION:
# print() inside the inner loop creates a new line
# for every inner-loop iteration.
#
# This is why the output has many blank lines.
#
# Compare:
# print()       -> moves to a new line.
# print("*")    -> prints star, then moves to a new line.
# print("*", end="") -> prints star without moving to a new line.


# ------------------------------------------------------------
# 8. EMPTY PRINT WITH end=""
# ------------------------------------------------------------

for i in range(1, 5):
    for j in range(i):
        print(end="")
    print("*", end="")

# OUTPUT:
# ****
#
# EXPLANATION:
# print(end="") prints no visible character.
# The inner loop repeats, but nothing appears.
#
# The outer loop prints one star each time.
# Four outer-loop iterations = four stars.
#
# There is no automatic new line because end="" is used.


# ------------------------------------------------------------
# 9. PRINTING j VALUES AND A STAR
# ------------------------------------------------------------

for i in range(1, 5):
    for j in range(i):
        print(j)
    print("*", end="")

# OUTPUT:
# 0
# *
# 0
# 1
# *
# 0
# 1
# 2
# *
# 0
# 1
# 2
# 3
# *

# EXPLANATION:
# print(j) creates a new line after every number.
# print("*", end="") prints a star on the current line.
#
# Notice that the star does not automatically move
# to a new line after it is printed.


# ------------------------------------------------------------
# 10. ROW AND COLUMN TABLE
# ------------------------------------------------------------

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j, end="\t")
    print()

# OUTPUT:
# 1 1    1 2    1 3
# 2 1    2 2    2 3
# 3 1    3 2    3 3
#
# EXPLANATION:
# \t inserts a tab space.
# i represents the row.
# j represents the column.
#
# There are 3 rows and 3 columns.


# ------------------------------------------------------------
# 11. MULTIPLICATION TABLE USING NESTED LOOPS
# ------------------------------------------------------------

for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end="\t")
    print()

# OUTPUT:
# 1    2    3
# 2    4    6
# 3    6    9
#
# EXPLANATION:
# i = 1:
# 1*1 = 1
# 1*2 = 2
# 1*3 = 3
#
# i = 2:
# 2*1 = 2
# 2*2 = 4
# 2*3 = 6
#
# i = 3:
# 3*1 = 3
# 3*2 = 6
# 3*3 = 9


# ------------------------------------------------------------
# 12. PRINTING i AND j WITHOUT end
# ------------------------------------------------------------

for i in range(1, 5):
    for j in range(1, 5):
        print(i, j)

# OUTPUT:
# 1 1
# 1 2
# 1 3
# 1 4
# 2 1
# 2 2
# 2 3
# 2 4
# 3 1
# 3 2
# 3 3
# 3 4
# 4 1
# 4 2
# 4 3
# 4 4
#
# EXPLANATION:
# print(i, j) automatically moves to a new line.
# Therefore, every pair appears on a separate line.


# ------------------------------------------------------------
# 13. PRINTING i AND j IN A TABLE
# ------------------------------------------------------------

for i in range(1, 5):
    for j in range(1, 5):
        print(i, j, end="\t")
    print()

# OUTPUT:
# 1 1    1 2    1 3    1 4
# 2 1    2 2    2 3    2 4
# 3 1    3 2    3 3    3 4
# 4 1    4 2    4 3    4 4
#
# EXPLANATION:
# end="\t" keeps pairs on the same line.
# print() after the inner loop moves to the next row.


# ============================================================
# MISTAKES SECTION: WHAT TO IMPROVE
# ============================================================

# MISTAKE 1: FORGOT THE COLON
#
# WRONG:
# for i in range(1, 5)
#
# CORRECT:
# for i in range(1, 5):
#
# WHY?
# Python requires a colon at the end of a for statement.


# MISTAKE 2: PRINTING j ON A NEW LINE
#
# YOUR CODE:
# for i in range(1, 5):
#     for j in range(i):
#         print(j)
#     print(i)
#
# WHY THE OUTPUT WAS UNEXPECTED:
# print(j) creates a new line for every j.
# print(i) also creates a new line.
#
# CORRECTION:
# for i in range(1, 5):
#     for j in range(i):
#         print(j, end=" ")
#     print()
#
# Now the j values appear together on each row.


# MISTAKE 3: EXTRA STAR
#
# YOUR CODE:
# for i in range(1, 5):
#     for j in range(i):
#         print("*", end="")
#     print("*")
#
# WHY?
# You print i stars inside the inner loop.
# Then you print one extra star outside it.
#
# CORRECTION:
# for i in range(1, 5):
#     for j in range(i):
#         print("*", end="")
#     print()
#
# Now each row has exactly i stars.


# MISTAKE 4: EMPTY INNER LOOP OUTPUT
#
# YOUR CODE:
# for i in range(1, 5):
#     for j in range(i):
#         print(end="")
#     print("*", end="")
#
# WHY?
# print(end="") does not display anything.
# The inner loop repeats, but produces no visible output.
#
# CORRECTION:
# for i in range(1, 5):
#     for j in range(i):
#         print("*", end="")
#     print()
#
# Now the inner loop prints the stars.


# MISTAKE 5: NEW LINE IN THE WRONG PLACE
#
# WRONG FOR A NORMAL TRIANGLE:
# for i in range(1, 5):
#     for j in range(i):
#         print()
#     print("*", end="")
#
# WHY?
# print() is inside the inner loop.
# It creates a new line during every repetition.
#
# CORRECTION:
# for i in range(1, 5):
#     for j in range(i):
#         print("*", end="")
#     print()
#
# Put print() OUTSIDE the inner loop to finish each row.


# ============================================================
# BEST WAY TO THINK ABOUT NESTED LOOPS
# ============================================================

# RULE 1:
# Outer loop = rows.
#
# RULE 2:
# Inner loop = columns or repeated work in each row.
#
# RULE 3:
# print("*", end="") = stay on the same line.
#
# RULE 4:
# print() = move to the next line.
#
# RULE 5:
# range(1, 5) = 1, 2, 3, 4.
#
# RULE 6:
# range(i) = repeats i times, starting from 0.
#
# RULE 7:
# Indentation determines which loop controls a statement.
#
# IMPORTANT:
# For every outer-loop iteration, the entire inner loop
# completes before the outer loop moves to its next iteration.


# ============================================================
# ONE PRACTICE TASK
# ============================================================

# TASK: NUMBER TRIANGLE
#
# Topic:
# Nested loops + range() + print() + end=""
#
# Requirements:
#
# 1. Use an outer for loop with range(1, 6).
# 2. Use an inner for loop with range(1, i + 1).
# 3. Print j values on the same line.
# 4. After the inner loop, move to a new line.
#
# EXPECTED OUTPUT:
#
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
#
# YOUR GOAL:
# Write the code yourself.
# Do not copy the solution.
# Understand how i controls the rows
# and j controls the numbers in each row.
# ============================================================


# ============================================================
# TASK: NUMBER TRIANGLE
# Topic: Nested for loops + range() + print() + end=""
# ============================================================

# Requirements:
#
# 1. Outer loop controls the rows.
# 2. Inner loop controls the numbers in each row.
# 3. Print numbers on the same line using end=" ".
# 4. Move to a new line after each row.
#
# Expected output:
#
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5


for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
