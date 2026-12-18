# ============================================================
# TASK 6: COORDINATE COMBINATIONS
# Topic: Nested loops + lists + values
# ============================================================

# STEP 1: CREATE TWO LISTS

letters = ["A", "B", "C"]
numbers = [1, 2, 3]


# STEP 2: USE NESTED LOOPS

for letter in letters:

    # Inner loop: visit every number
    for number in numbers:

        # Combine letter and number
        print(f"{letter}{number}")


# ============================================================
# EXPECTED OUTPUT:
# ============================================================

# A1
# A2
# A3
# B1
# B2
# B3
# C1
# C2
# C3


# ============================================================
# HOW DOES THIS CODE WORK?
# ============================================================

# OUTER LOOP:
# for letter in letters:
#
# First iteration: letter = "A"
# Second iteration: letter = "B"
# Third iteration: letter = "C"
#
#
# INNER LOOP:
# for number in numbers:
#
# For every letter, the inner loop visits:
# 1, 2, 3
#
#
# EXECUTION TRACE:
#
# letter = "A"
#     number = 1 -> A1
#     number = 2 -> A2
#     number = 3 -> A3
#
# letter = "B"
#     number = 1 -> B1
#     number = 2 -> B2
#     number = 3 -> B3
#
# letter = "C"
#     number = 1 -> C1
#     number = 2 -> C2
#     number = 3 -> C3
#
#
# TOTAL COMBINATIONS:
# 3 letters × 3 numbers = 9 combinations


# ============================================================
# MISTAKES SECTION
# ============================================================

# MISTAKE 1: EXTRA SPACE BETWEEN VALUES

# YOUR CODE:
print("A", 1)

# OUTPUT:
# A 1

# WHY?
# print() automatically separates multiple arguments
# with a space by default.

# CORRECTED:
print("A", end="")
print(1)

# OUTPUT:
# A1

# BETTER APPROACH:
print(f"A{1}")

# OUTPUT:
# A1


# MISTAKE 2: USING THE WRONG LOOP ORDER

# If you reverse the loops:

for number in numbers:
    for letter in letters:
        print(f"{letter}{number}")

# OUTPUT:
# A1
# B1
# C1
# A2
# B2
# C2
# A3
# B3
# C3

# WHY?
# The outer loop now controls numbers.
# The inner loop visits all letters for each number.
#
# Your original loop order is correct for the
# expected output.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Use meaningful variable names:
#    letter instead of i
#    number instead of j
#
# 2. Outer loop controls the main group.
#
# 3. Inner loop completes all combinations
#    for the current outer-loop value.
#
# 4. Use f-strings to combine values:
#    print(f"{letter}{number}")
#
# 5. Calculate total combinations:
#    len(letters) * len(numbers)
#
# 6. Nested loops can produce many combinations.
#    If each list has n items, the work grows
#    approximately as the product of list lengths.


# ============================================================
# ONE NEW PRACTICE TASK
# ============================================================

# TASK 7: COLOR AND NUMBER COMBINATIONS
#
# Set:
#
# colors = ["Red", "Green", "Blue"]
# numbers = [1, 2]
#
# REQUIREMENTS:
#
# 1. Use nested loops.
# 2. Combine every color with every number.
# 3. Print combinations using f-strings.
# 4. Print the total number of combinations.
#
# EXPECTED OUTPUT:
#
# Red-1
# Red-2
# Green-1
# Green-2
# Blue-1
# Blue-2
#
# Total combinations: 6
#
# Complete the code yourself.
# ============================================================


# ============================================================
# TASK 7: COLOR AND NUMBER COMBINATIONS
# Topic: Nested loops + f-strings + counter
# ============================================================

# 1. DATA
colors = ["Red", "Green", "Blue"]
numbers = [1, 2]

# 2. INITIALIZE COUNTER
total_combinations = 0

# 3. GENERATE ALL COMBINATIONS
for color in colors:
    for number in numbers:

        print(f"{color}-{number}")

        # Count each combination
        total_combinations += 1

# 4. DISPLAY TOTAL
print("Total combinations:", total_combinations)

