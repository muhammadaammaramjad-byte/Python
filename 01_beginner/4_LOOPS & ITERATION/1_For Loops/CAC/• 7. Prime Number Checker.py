
# ============================================================
# TASK: PRIME NUMBER CHECKER
# Topic: while True + for loop + if + break + is_prime
# ============================================================

# 1. POLISHED VERSION
# ------------------------------------------------------------

while True:

    # STEP 1: GET USER INPUT
    num = int(input("Enter a number: "))

    # STEP 2: ASSUME THE NUMBER IS PRIME
    is_prime = True

    # STEP 3: CHECK IF THE NUMBER IS GREATER THAN 1
    if num > 1:

        # STEP 4: CHECK POSSIBLE DIVISORS
        for i in range(2, num):

            # STEP 5: CHECK IF num IS DIVISIBLE BY i
            if num % i == 0:

                # STEP 6: NUMBER IS NOT PRIME
                is_prime = False
                break

        # STEP 7: DISPLAY RESULT
        if is_prime:
            print(f"{num} is a Prime Number.")
        else:
            print(f"{num} is NOT a Prime Number.")

        break

    else:
        print(f"{num} is NOT a Prime Number.")
        print("Please enter a number greater than 1.")
        
        # Ask for input again (while loop continues)


# ============================================================
# 2. OUTPUT
# ============================================================

# Example 1:
#
# Enter a number: 7
# 7 is a Prime Number.
#
#
# Example 2:
#
# Enter a number: 10
# 10 is NOT a Prime Number.
#
#
# Example 3:
#
# Enter a number: 1
# 1 is NOT a Prime Number.
# Please enter a number greater than 1.
# Enter a number: 13
# 13 is a Prime Number.


# ============================================================
# 3. YOUR MISTAKES — EXPLAINED AND CORRECTED
# ============================================================

# MISTAKE 1: WRONG VARIABLE NAME
# ------------------------------------------------------------
#
# Your code:
#
# num = int(input("enter a number....."))
#
# for i in range(2, number):
#
# Problem:
# You created a variable named 'num'.
# But you used 'number' inside range().
#
# Python doesn't know what 'number' means.
# Therefore, it raises:
#
# NameError: name 'number' is not defined
#
# CORRECT:
#
# for i in range(2, num):
#
# Remember:
# Variable names must match exactly.


# MISTAKE 2: PRINTING THE BOOLEAN VALUE DIRECTLY
# ------------------------------------------------------------
#
# Your code:
#
# print(f"your num is {num}: {is_prime}")
#
# Output:
# your num is 7: True
#
# Problem:
# True and False are technically correct,
# but beginners and users understand the result
# more clearly as Prime or NOT Prime.
#
# CORRECT:
#
# if is_prime:
#     print(f"{num} is a Prime Number.")
# else:
#     print(f"{num} is NOT a Prime Number.")


# MISTAKE 3: BREAK POSITION
# ------------------------------------------------------------
#
# Your code:
#
# if num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             is_prime = False
#             break
#
#     print(f"your num is {num}: {is_prime}")
#     break
#
# Explanation:
#
# The first break belongs to the FOR loop.
# It stops checking divisors when a divisor is found.
#
# The second break belongs to the WHILE loop.
# It stops asking for another number.
#
# Both breaks have different jobs.
#
# In the polished version, the second break
# is intentionally outside the for loop.


# MISTAKE 4: NOT UNDERSTANDING NUMBERS BELOW 2
# ------------------------------------------------------------
#
# Prime numbers must be greater than 1.
#
# Examples:
#
#  -5 = NOT PRIME
#   0 = NOT PRIME
#   1 = NOT PRIME
#   2 = PRIME
#   3 = PRIME
#
# Your original code handles this condition correctly.
# However, printing a clearer message is better.


# ============================================================
# 4. HOW THE PRIME NUMBER LOGIC WORKS
# ============================================================

# Suppose:
#
# num = 7
# is_prime = True
#
# Python checks:
#
# i = 2  -> 7 % 2 = 1  -> Not divisible
# i = 3  -> 7 % 3 = 1  -> Not divisible
# i = 4  -> 7 % 4 = 3  -> Not divisible
# i = 5  -> 7 % 5 = 2  -> Not divisible
# i = 6  -> 7 % 6 = 1  -> Not divisible
#
# No divisor found.
#
# is_prime remains True.
#
# RESULT:
# 7 is a Prime Number.
#
#
# Now suppose:
#
# num = 10
# is_prime = True
#
# Python checks:
#
# i = 2  -> 10 % 2 = 0
#
# A divisor is found!
#
# is_prime = False
# break
#
# Python stops checking immediately.
#
# RESULT:
# 10 is NOT a Prime Number.


# ============================================================
# 5. BEST WAY ADVICE
# ============================================================

# 1. Use meaningful and consistent variable names.
#    num should remain num everywhere.
#
# 2. Initialize is_prime = True before checking divisors.
#
# 3. Use num % i == 0 to find a divisor.
#
# 4. Use is_prime = False when a divisor is found.
#
# 5. Use break to stop unnecessary checking.
#
# 6. Understand indentation:
#    - break inside FOR stops FOR.
#    - break inside WHILE stops WHILE.
#
# 7. You can optimize the loop:
#
#    for i in range(2, int(num ** 0.5) + 1):
#
#    Why?
#    You only need to check divisors up to
#    the square root of the number.
#
#    For now, learn the basic version first.


# ============================================================
# 6. YOUR NEXT PRACTICE TASK
# ============================================================

# TASK: PRIME NUMBER VALIDATION (LEVEL 2)
#
# Requirements:
#
# 1. Use while True.
#
# 2. Ask the user to enter a number.
#
# 3. If the number is less than 2:
#       Print "Invalid number. Try again."
#       Ask for another number.
#
# 4. If the number is prime:
#       Print "Prime Number!"
#       Stop the while loop using break.
#
# 5. If the number is not prime:
#       Print "Not a Prime Number!"
#       Stop the while loop using break.
#
# 6. Use:
#       is_prime = True
#       for loop
#       if condition
#       num % i == 0
#       break
#
# TEST YOUR CODE:
#
# Input: 1  -> Invalid, try again
# Input: 7  -> Prime Number!
#
# Input: 0  -> Invalid, try again
# Input: 12 -> Not a Prime Number!
#
# ============================================================
# IMPORTANT:
# First understand the logic.
# Then write the code yourself without copying.
# ============================================================

# ============================================================
# TASK: PRIME NUMBER VALIDATION (LEVEL 2)
# Topics: while True + continue + for loop + if + break
# ============================================================

while True:

    # STEP 1: GET USER INPUT
    num = int(input("Enter your number: "))

    # STEP 2: VALIDATE INPUT
    if num < 2:
        print("Invalid number. Try again.")
        continue

    # STEP 3: ASSUME NUMBER IS PRIME
    is_prime = True

    # STEP 4: CHECK POSSIBLE DIVISORS
    for i in range(2, num):

        # STEP 5: CHECK DIVISIBILITY
        if num % i == 0:
            is_prime = False
            break

    # STEP 6: DISPLAY RESULT
    if is_prime:
        print("Prime Number!")
    else:
        print("Not a Prime Number!")

    # STEP 7: STOP THE WHILE LOOP
    break
# ============================================================

# Enter your number: 1
# Invalid number. Try again.

# Enter your number: 7
# Prime Number!