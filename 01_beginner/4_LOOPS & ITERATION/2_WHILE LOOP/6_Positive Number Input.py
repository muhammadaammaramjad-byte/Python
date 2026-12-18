# ============================================================
# TASK: POSITIVE NUMBER INPUT
# Topic: while loop + condition + input() + int()
# ============================================================


# ============================================================
# 1. YOUR FIRST ATTEMPT
# ============================================================

while True:
    user = input("Enter a number: ")

    if user <= 0:
        print("Valid positive number!")
        break


# PROBLEM:
#
# input() returns a string, not an integer.
#
# user = input("Enter a number: ")
#
# If the user enters 5:
# user = "5"       # str
#
# But you are comparing:
# "5" <= 0
#
# Python cannot directly compare a string with an integer.
#
# ERROR:
# TypeError: '<=' not supported between instances
# of 'str' and 'int'


# ============================================================
# 2. CORRECT SOLUTION
# ============================================================

while True:

    # STEP 1: GET USER INPUT
    user = input("Enter a number: ")

    # STEP 2: CONVERT STRING INTO INTEGER
    user = int(user)

    # STEP 3: CHECK THE CONDITION
    if user > 0:

        # STEP 4: POSITIVE NUMBER FOUND
        print("Valid positive number!")

        # STEP 5: STOP THE LOOP
        break


# ============================================================
# 3. OUTPUT
# ============================================================

# Enter a number: -5
# Enter a number: 0
# Enter a number: 8
# Valid positive number!


# ============================================================
# 4. HOW DOES THIS CODE WORK?
# ============================================================

# FIRST INPUT:
#
# User enters -5
# int("-5") converts it into -5
#
# Is -5 > 0?
# FALSE
#
# Loop repeats.


# SECOND INPUT:
#
# User enters 0
# int("0") converts it into 0
#
# Is 0 > 0?
# FALSE
#
# Loop repeats.


# THIRD INPUT:
#
# User enters 8
# int("8") converts it into 8
#
# Is 8 > 0?
# TRUE
#
# Print "Valid positive number!"
# break stops the loop.


# ============================================================
# 5. ALTERNATIVE SOLUTION USING WHILE CONDITION
# ============================================================

# This approach directly uses a condition-driven while loop.

user = int(input("Enter a number: "))

while user <= 0:

    user = int(input("Enter a positive number: "))

print("Valid positive number!")


# OUTPUT:
#
# Enter a number: -5
# Enter a positive number: 0
# Enter a positive number: 8
# Valid positive number!


# ============================================================
# 6. MISTAKES SECTION
# ============================================================


# MISTAKE 1: FORGETTING int()
#
# Incorrect:
#
# user = input("Enter a number: ")
# if user <= 0:
#
# Problem:
# input() returns str.
#
# Correct:
#
# user = int(input("Enter a number: "))


# MISTAKE 2: WRONG CONDITION
#
# Incorrect:
#
# if user <= 0:
#     print("Valid positive number!")
#     break
#
# Problem:
# This accepts zero and negative numbers.
#
# Correct:
#
# if user > 0:
#     print("Valid positive number!")
#     break


# MISTAKE 3: PRINTING SUCCESS FOR INVALID INPUT
#
# Incorrect:
#
# while True:
#     user = int(input("Enter a number: "))
#     print("Valid positive number!")
#
# Problem:
# It prints success even for negative numbers and zero.
#
# Correct:
#
# while True:
#     user = int(input("Enter a number: "))
#
#     if user > 0:
#         print("Valid positive number!")
#         break


# MISTAKE 4: FORGETTING TO ASK AGAIN
#
# Incorrect:
#
# user = int(input("Enter a number: "))
#
# while user <= 0:
#     print("Try again!")
#
# Problem:
# user never changes.
# The loop becomes infinite if the first number is invalid.
#
# Correct:
#
# user = int(input("Enter a number: "))
#
# while user <= 0:
#     user = int(input("Enter a number: "))


# ============================================================
# 7. BEST WAY ADVICE
# ============================================================

# Remember these three concepts:
#
# input()      -> receives a string.
# int()        -> converts a string into an integer.
# while        -> repeats while the condition is TRUE.
#
# EXECUTION FLOW:
#
# Start
#   |
#   v
# Get input
#   |
#   v
# Convert using int()
#   |
#   v
# Is number > 0?
#   |
#   +---- YES ---> Print success ---> Stop
#   |
#   +---- NO ----> Ask again --------> Repeat
#
#
# BEST PRACTICE:
#
# For this task, understand both approaches:
#
# while True + if + break
# while condition
#
# Both are valid. The second approach is especially useful
# when you already know the condition that should stop repetition.


# ============================================================
# 8. ONLY ONE PRACTICE TASK
# ============================================================

# TASK: POSITIVE NUMBER SUM
#
# Topic: while loop + int() + accumulator
#
# Requirements:
#
# 1. Ask the user to enter a positive number.
# 2. If the number is negative or zero, ask again.
# 3. Keep accepting positive numbers.
# 4. Stop when the user enters 0.
# 5. Calculate the sum of all positive numbers entered.
#
# Expected output:
#
# Enter a number: 5
# Enter a number: 10
# Enter a number: -3
# Enter a number: 7
# Enter a number: 0
#
# Total sum: 22
#
# Hint:
# total = 0
# Use while True and break.
#
# Write the complete code yourself.
# ============================================================

# TASK: POSITIVE NUMBER SUM

total = 0

while True:
    user = int(input("Enter a number: "))

    if user > 0:
        total += user

    elif user == 0:
        break

    else:
        print("Negative numbers are not accepted.")

print(f"Total sum: {total}")
