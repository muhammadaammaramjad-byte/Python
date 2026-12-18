# ============================================================
# TASK: GUESS THE NUMBER
# Topic: while True + if-elif-else + break
# ============================================================


# 1. SET THE SECRET NUMBER
secret_number = 7


# 2. START THE LOOP
while True:

    # 3. ASK USER TO GUESS
    user = int(input("Guess: "))

    # 4. CHECK THE GUESS

    if user < secret_number:

        # GUESS IS TOO LOW
        print("Too low!")

    elif user > secret_number:

        # GUESS IS TOO HIGH
        print("Too high!")

    else:

        # GUESS IS CORRECT
        print("Correct!")

        # STOP THE LOOP
        break


# ============================================================
# OUTPUT
# ============================================================

# Guess: 4
# Too low!

# Guess: 9
# Too high!

# Guess: 7
# Correct!


# ============================================================
# 3. UNDERSTANDING: HOW DOES THIS CODE WORK?
# ============================================================

# SECRET NUMBER:
secret_number = 7

# The correct answer is 7.
# The user must guess this number.


# WHILE TRUE:
while True:

# Creates a loop that keeps running.
# It stops only when break executes.


# USER INPUT:
user = int(input("Guess: "))

# input() receives a string.
# int() converts it into an integer.


# IF CONDITION:
if user < secret_number:

# Example:
# user = 4
# 4 < 7 is TRUE.
# Output: Too low!


# ELIF CONDITION:
elif user > secret_number:

# Example:
# user = 9
# 9 > 7 is TRUE.
# Output: Too high!


# ELSE CONDITION:
else:

# Executes when neither condition is TRUE.
# Therefore, user == secret_number.
# Output: Correct!


# BREAK:
break

# Immediately terminates the while loop.


# ============================================================
# 4. LOOP EXECUTION: STEP BY STEP
# ============================================================

# Attempt | Guess | Condition       | Output
# -----------------------------------------------
#    1    |   4   | 4 < 7           | Too low!
#    2    |   9   | 9 > 7           | Too high!
#    3    |   7   | 7 == 7          | Correct!
#
# Loop stops after attempt 3.


# ============================================================
# 5. MISTAKES SECTION
# ============================================================


# MISTAKE 1: FORGETTING BREAK
#
# Your original code:
#
# else:
#     print("Correct")
#
# Problem:
# The loop continues even after the correct answer.
#
# Correct:
#
# else:
#     print("Correct!")
#     break


# MISTAKE 2: CONFUSING GREATER THAN AND LESS THAN
#
# Too low:
# user < secret_number
#
# Too high:
# user > secret_number
#
# Correct:
# Keep these conditions in the correct order.


# MISTAKE 3: FORGETTING int()
#
# Incorrect:
#
# user = input("Guess: ")
#
# Problem:
# input() returns a string.
# Comparing it with an integer causes a TypeError.
#
# Correct:
#
# user = int(input("Guess: "))


# MISTAKE 4: USING SEPARATE IF STATEMENTS
#
# Less suitable:
#
# if user < secret_number:
#     print("Too low!")
#
# if user > secret_number:
#     print("Too high!")
#
# if user == secret_number:
#     print("Correct!")
#
# Better:
#
# if user < secret_number:
#     print("Too low!")
# elif user > secret_number:
#     print("Too high!")
# else:
#     print("Correct!")
#     break
#
# Why?
# if-elif-else checks one connected set of conditions.
# Only one branch executes per iteration.


# ============================================================
# 6. BEST WAY ADVICE
# ============================================================

# Understand this pattern:
#
# while True:
#
#     user = int(input("Guess: "))
#
#     if condition_1:
#         print("Message 1")
#
#     elif condition_2:
#         print("Message 2")
#
#     else:
#         print("Success!")
#         break
#
#
# REMEMBER:
#
# while True = Repeat continuously.
# if         = Check the first condition.
# elif       = Check another condition.
# else       = Execute when all previous conditions are false.
# break      = Stop the loop.
#
#
# EXECUTION FLOW:
#
#       Start
#         |
#         v
#     Enter guess
#         |
#         v
#     Compare with 7
#         |
#     +---+---+
#     |       |
#  Too low  Too high
#     |       |
#     +---+---+
#         |
#      Correct
#         |
#         v
#       break
#         |
#        End


# ============================================================
# 7. ONLY ONE PRACTICE TASK
# ============================================================

# TASK: PASSWORD LENGTH GUESS
#
# Topic: while True + if-elif-else + break
#
# Requirements:
#
# 1. Set secret_number = 15.
# 2. Ask the user to guess the number.
# 3. If the guess is below 15:
#       Print "Too low!"
# 4. If the guess is above 15:
#       Print "Too high!"
# 5. If the guess is 15:
#       Print "You guessed it!"
#       Stop the loop using break.
#
# Expected output:
#
# Guess: 10
# Too low!
#
# Guess: 20
# Too high!
#
# Guess: 15
# You guessed it!
#
# IMPORTANT:
# Write the complete code yourself.
# Do not copy the previous solution.
# ============================================================

# TASK: NUMBER GUESSING GAME

secret_number = 15

while True:
    user = int(input("Guess: "))

    if user < secret_number:
        print("Too low!")

    elif user > secret_number:
        print("Too high!")

    else:
        print("You guessed it!")
        break
