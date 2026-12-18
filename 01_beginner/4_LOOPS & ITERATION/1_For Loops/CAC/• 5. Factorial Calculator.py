
# ============================================================
# TASK: CALCULATE FACTORIAL
# Topic: while loop + accumulator + multiplication
# ============================================================

# 1. INITIALIZE VARIABLES
number = 5
factorial = 1

# 2. WHILE LOOP
while number > 0:

    # 3. MULTIPLY ACCUMULATOR BY CURRENT NUMBER
    factorial *= number

    # 4. DECREASE COUNTER
    number -= 1

# 5. DISPLAY FINAL RESULT
print(f"Factorial: {factorial}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Factorial: 120


# ============================================================
# 6. YOUR ORIGINAL CODE
# ============================================================

number = 5
factorial = 1

while number > 0:
    factorial = factorial * number
    number = number - 1
    print(factorial)
    print(number)

# YOUR OUTPUT:
#
# 5
# 4
# 20
# 3
# 60
# 2
# 120
# 1
# 120
# 0

# RESULT:
# Your calculation is correct.
# However, you printed intermediate values
# during every loop iteration.


# ============================================================
# 7. MISTAKES EXPLAINED & CORRECTED
# ============================================================

# MISTAKE 1: PRINTING INSIDE THE LOOP

# Your code:
while number > 0:
    factorial *= number
    number -= 1
    print(factorial)

# Problem:
# This prints the factorial after every multiplication.
#
# Correction:
# Put print() AFTER the loop.
#
# while number > 0:
#     factorial *= number
#     number -= 1
#
# print(factorial)


# MISTAKE 2: REUSING MODIFIED VARIABLES

# After your first loop:
#
# number = 0
# factorial = 120
#
# Then you executed:
#
# while number > 0:
#     factorial *= number
#     number -= 1
#
# Problem:
# number is already 0.
# Therefore, number > 0 is False.
# The loop does not execute again.
#
# Correction:
# Reset your variables before starting again.
#
# number = 5
# factorial = 1


# MISTAKE 3: UNDERSTANDING THE SHORTCUT OPERATORS

# LONG VERSION:
factorial = factorial * number
number = number - 1

# SHORT VERSION:
factorial *= number
number -= 1

# Both versions perform exactly the same operations.


# ============================================================
# 8. STEP-BY-STEP EXECUTION
# ============================================================

# Initial values:
#
# number = 5
# factorial = 1
#
# Iteration    Calculation       Factorial
# -----------------------------------------
# 1            1 * 5             5
# 2            5 * 4             20
# 3            20 * 3            60
# 4            60 * 2            120
# 5            120 * 1           120
#
# After iteration 5:
#
# number = 0
#
# Condition:
# number > 0
#
# 0 > 0 = False
#
# Loop stops.
#
# Final factorial = 120


# ============================================================
# 9. UNDERSTAND FACTORIAL
# ============================================================

# Factorial means multiplying a positive integer
# by all positive integers below it down to 1.

# Examples:
#
# 1! = 1
#
# 2! = 2 * 1 = 2
#
# 3! = 3 * 2 * 1 = 6
#
# 4! = 4 * 3 * 2 * 1 = 24
#
# 5! = 5 * 4 * 3 * 2 * 1 = 120
#
# IMPORTANT:
# 0! = 1


# ============================================================
# 10. BEST WAY ADVICE
# ============================================================

# Remember these four concepts:

# A. INITIALIZATION
factorial = 1

# B. MULTIPLICATION ACCUMULATOR
factorial *= number

# C. DECREMENTING COUNTER
number -= 1

# D. STOPPING CONDITION
while number > 0:

    pass

# IMPORTANT:
#
# Sum accumulator:
# total = 0
# total += number
#
# Multiplication accumulator:
# factorial = 1
# factorial *= number
#
# Why start factorial at 1?
# Because multiplying by 0 would make
# the entire result zero.


# ============================================================
# 11. NEW PRACTICE TASK
# TASK: CALCULATE FACTORIAL USING USER INPUT
# Topic: input() + int() + while + accumulator
# ============================================================

# REQUIREMENTS:
#
# 1. Ask the user to enter a number.
# 2. Convert the input into an integer.
# 3. Initialize factorial = 1.
# 4. Use a while loop.
# 5. Calculate the factorial.
# 6. Print the final result AFTER the loop.
#
# EXPECTED EXAMPLE:
#
# Enter a number: 6
# Factorial: 720
#
# YOUR CHALLENGE:
# Write the solution yourself.
#
# BONUS:
# What should happen if the user enters 0?
# Remember: 0! = 1.
# ============================================================

# TASK: CALCULATE FACTORIAL USING USER INPUT
# Topic: input() + int() + while + accumulator

# 1. Get user input
num = int(input("Enter a number: "))

# 2. Initialize accumulator
factorial = 1

# 3. Store original number
original_num = num

# 4. Calculate factorial
while num > 1:
    factorial *= num
    num -= 1

# 5. Display final result
print(f"Enter a number: {original_num}")
print(f"Factorial: {factorial}")
# ============================================================
# Enter a number: 7
# Enter a number: 7
# Factorial: 5040
# ============================================================