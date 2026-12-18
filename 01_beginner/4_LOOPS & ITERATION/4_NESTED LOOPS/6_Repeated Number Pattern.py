# ============================================================
# TASK 8: REPEATED NUMBER PATTERN
# Topic: Nested loops + outer loop value
# ============================================================

# STEP 1: OUTER LOOP
# Controls 5 rows.

for i in range(1, 6):

    # STEP 2: INNER LOOP
    # Repeats the current row number i times.

    for j in range(i):

        # Print the outer-loop value.
        print(i, end=" ")

    # Move to the next row.
    print()


# ============================================================
# EXPECTED OUTPUT:
# ============================================================

# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5


# ============================================================
# STEP-BY-STEP EXECUTION
# ============================================================

# ROW 1:
# i = 1
# range(i) = range(1)
# Inner loop repeats 1 time.
# Output: 1
#
# ROW 2:
# i = 2
# range(i) = range(2)
# Inner loop repeats 2 times.
# Output: 2 2
#
# ROW 3:
# i = 3
# range(i) = range(3)
# Inner loop repeats 3 times.
# Output: 3 3 3
#
# ROW 4:
# i = 4
# range(i) = range(4)
# Inner loop repeats 4 times.
# Output: 4 4 4 4
#
# ROW 5:
# i = 5
# range(i) = range(5)
# Inner loop repeats 5 times.
# Output: 5 5 5 5 5


# ============================================================
# UNDERSTANDING i AND j
# ============================================================

for i in range(1, 4):
    for j in range(i):
        print(f"i={i}, j={j}")
    print()

# OUTPUT:
#
# i=1, j=0
#
# i=2, j=0
# i=2, j=1
#
# i=3, j=0
# i=3, j=1
# i=3, j=2
#
# NOTICE:
# i stays the same during one inner-loop execution.
# j changes with every inner-loop repetition.


# ============================================================
# MISTAKES SECTION
# ============================================================

# MISTAKE 1: PRINTING j INSTEAD OF i

# YOUR CODE:
#
# for i in range(1, 6):
#     for j in range(i):
#         print(j, end="")
#     print()
#
# YOUR OUTPUT:
#
# 0
# 01
# 012
# 0123
# 01234
#
# WHY IS THIS WRONG?
#
# j starts from 0 because range(i) starts from 0.
# Therefore, you get increasing inner-loop values.
#
# CORRECTED:
#
# for i in range(1, 6):
#     for j in range(i):
#         print(i, end=" ")
#     print()
#
# Now the row number repeats.


# MISTAKE 2: FORGETTING THE NEW LINE

# If you remove the final print():
#
# for i in range(1, 4):
#     for j in range(i):
#         print(i, end=" ")
#
# OUTPUT:
# 1 2 2 3 3 3
#
# WHY?
# All numbers are printed on the same line.
#
# CORRECTED:
# Add print() outside the inner loop.
# This finishes each row.


# MISTAKE 3: CONFUSING LOOP RESPONSIBILITIES
#
# Outer loop:
# Controls which number is repeated.
#
# Inner loop:
# Controls how many times that number is repeated.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Ask yourself two questions:
#
# 1. WHICH number should I print?
#    Answer: i
#
# 2. HOW MANY TIMES should I print it?
#    Answer: range(i)
#
# This is the key logic:
#
# for i in range(1, 6):
#     for j in range(i):
#         print(i, end=" ")
#     print()


# ============================================================
# ONE NEW PRACTICE TASK
# ============================================================

# TASK 9: REPEATED EVEN NUMBER PATTERN
#
# Requirements:
#
# 1. Use nested loops.
# 2. Print 5 rows.
# 3. Each row should repeat its even number.
# 4. Use the outer-loop value to determine the number.
#
# EXPECTED OUTPUT:
#
# 2
# 4 4
# 6 6 6
# 8 8 8 8
# 10 10 10 10 10
#
# HINT:
# Outer loop: range(1, 6)
# Number to print: i * 2
# Inner loop: range(i)
#
# Write the code yourself.
# ============================================================

# OUTER LOOP: Controls 5 rows.
for i in range(1, 6):

    # Generate the even number for the current row.
    even_number = i * 2

    # INNER LOOP: Repeats the even number.
    for j in range(i):
        print(even_number, end=" ")

    # Move to the next row.
    print()
