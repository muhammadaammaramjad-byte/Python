
# ============================================================
# TASK: VALIDATE USER INPUT
# Topic: while True + if/else + break + input()
# ============================================================

# 1. START INFINITE LOOP
while True:

    # 2. GET USER INPUT
    num = int(input("Enter a number (1-10): "))

    # 3. VALIDATE INPUT
    if 1 <= num <= 10:

        # 4. ACCEPT VALID INPUT
        print(f"Valid number: {num}")

        # 5. STOP THE LOOP
        break

    else:

        # 6. REJECT INVALID INPUT
        print("Invalid number! Try again.")


# ============================================================
# EXPECTED OUTPUT 1: INVALID INPUT
# ============================================================

# Enter a number (1-10): 77
# Invalid number! Try again.
#
# Enter a number (1-10): 25
# Invalid number! Try again.
#
# Enter a number (1-10): 7
# Valid number: 7


# ============================================================
# EXPECTED OUTPUT 2: VALID INPUT
# ============================================================

# Enter a number (1-10): 5
# Valid number: 5


# ============================================================
# 2. YOUR FIRST VERSION
# ============================================================

# while True:
#     num = int(input("enter a number....."))
#
#     if 1 <= num <= 10:
#         print(f"user num is {num}")
#     else:
#         print("try again")

# PROBLEM:
#
# You forgot break.
#
# Even after entering a valid number,
# the loop continues asking for another number.
#
# CORRECTION:
#
# if 1 <= num <= 10:
#     print(f"Valid number: {num}")
#     break


# ============================================================
# 3. YOUR SECOND VERSION
# ============================================================

# while True:
#     num = int(input("enter a number....."))
#
#     if 1 <= num <= 10:
#         print(f"user num is {num}")
#         break
#     else:
#         print("try again")

# RESULT:
# Completely correct!


# ============================================================
# 4. MISTAKES EXPLAINED & CORRECTED
# ============================================================

# MISTAKE 1: MISSING BREAK

# Without break:
#
# while True:
#     print("Hello")
#
# This loop never stops automatically.
#
# CORRECTION:
#
# Use break when your required condition is met.


# MISTAKE 2: UNDERSTANDING WHILE TRUE

# while True:
#     print("Running")
#
# True means the loop condition is always True.
# It continues until something stops it.
#
# Common stopping statements:
# break
# return
# An external interruption


# MISTAKE 3: UNDERSTANDING THE RANGE CONDITION

# Your code:
1 <= num <= 10

# This is correct Python.
#
# It means:
# num must be greater than or equal to 1
# AND
# num must be less than or equal to 10.
#
# Valid:   1, 5, 7, 10
# Invalid: 0, 11, 77, -5


# MISTAKE 4: KEYBOARD INTERRUPT

# You received:
# KeyboardInterrupt
#
# Why?
# You interrupted the running input operation.
#
# This is not a mistake in your validation logic.
# It commonly happens when you stop a running program
# manually, for example with Ctrl+C.


# ============================================================
# 5. UNDERSTAND BREAK WITH A SIMPLE EXAMPLE
# ============================================================

count = 1

while True:

    print(count)

    if count == 5:
        break

    count += 1

# OUTPUT:
#
# 1
# 2
# 3
# 4
# 5
#
# When count becomes 5:
# break stops the entire loop.


# ============================================================
# 6. BEST WAY ADVICE
# ============================================================

# Remember these three patterns:

# A. INFINITE LOOP
while True:
    pass

# B. CONDITION
if 1 <= num <= 10:
    print("Valid")

# C. STOP LOOP
# break

# IMPORTANT:
#
# while True -> Keep running.
# if         -> Check a condition.
# break      -> Exit the loop.
#
# Think:
# Start -> Ask -> Check -> Accept/Reject -> Repeat or Stop.


# ============================================================
# 7. BONUS: HANDLE NON-NUMERIC INPUT
# ============================================================

# Your current code works for integers.
# But what if someone enters "hello"?
#
# int("hello") causes ValueError.
#
# This improved version handles that situation.

# while True:

#     user_input = input("Enter a number (1-10): ")

#     if not user_input.isdigit():
#         print("Please enter a whole number.")
#         continue

#     num = int(user_input)

#     if 1 <= num <= 10:
#         print(f"Valid number: {num}")
#         break

#     else:
#         print("Number must be between 1 and 10.")


# ============================================================
# 8. NEW PRACTICE TASK
# TASK: PASSWORD VALIDATION
# Topic: while True + if + break
# ============================================================

# REQUIREMENTS:
#
# 1. Set the correct password:
#    correct_password = "python123"
#
# 2. Use while True.
#
# 3. Ask the user to enter a password.
#
# 4. If the password is correct:
#       Print "Login successful!"
#       Stop the loop using break.
#
# 5. Otherwise:
#       Print "Incorrect password! Try again."
#
# EXPECTED OUTPUT:
#
# Enter password: hello
# Incorrect password! Try again.
#
# Enter password: python
# Incorrect password! Try again.
#
# Enter password: python123
# Login successful!
#
# YOUR CHALLENGE:
# Write the solution yourself.
# Use only while True + if/else + break.
# ============================================================


# TASK: PASSWORD VALIDATION
# Topic: while True + if/else + break

# 1. Set correct password
correct_password = "python123"

# 2. Start an infinite loop
while True:

    # 3. Ask user for password
    user_password = input("Enter password: ")

    # 4. Compare entered password with correct password
    if user_password == correct_password:
        print("Login successful!")
        break

    else:
        print("Incorrect password! Try again.")


# ============================================================


# Enter password: hello
# Incorrect password! Try again.

# Enter password: python
# Incorrect password! Try again.

# Enter password: python123
# Login successful!
# ============================================================