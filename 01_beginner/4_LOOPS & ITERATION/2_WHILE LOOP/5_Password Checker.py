# ============================================================
# TASK: PASSWORD CHECKER
# Topic: while True + if/else + break
# ============================================================


# 1. SET THE CORRECT PASSWORD
correct_password = "python123"


# 2. CREATE AN INFINITE LOOP
while True:

    # 3. ASK USER FOR PASSWORD
    user = input("Enter a password: ")

    # 4. CHECK THE PASSWORD
    if user == correct_password:

        # 5. CORRECT PASSWORD
        print("Access granted!")

        # 6. STOP THE LOOP
        break

    # 7. INCORRECT PASSWORD
    print("Incorrect password. Try again.")


# ============================================================
# OUTPUT 1: CORRECT PASSWORD
# ============================================================

# Enter a password: python123
# Access granted!


# ============================================================
# OUTPUT 2: INCORRECT PASSWORD FIRST
# ============================================================

# Enter a password: hello
# Incorrect password. Try again.

# Enter a password: 123456
# Incorrect password. Try again.

# Enter a password: python123
# Access granted!

# ============================================================
# PASSWORD VALIDATION
# Topic: for + range + if + break

correct_password = "python123"

for attempt in range(3):

    user = input("Enter your password: ")

    if user == correct_password:
        print("Access granted!")
        break

    print("Incorrect password!")

else:
    print("Access denied! Too many attempts.")
# ============================================================
# UNDERSTANDING: HOW DOES THIS CODE WORK?
# ============================================================

# STEP 1: correct_password = "python123"
#
# Stores the correct password.
#
# STEP 2: while True
#
# Creates an infinite loop.
# It continues running until something stops it.
#
# STEP 3: input()
#
# Asks the user to enter a password.
#
# STEP 4: if user == correct_password
#
# Compares the entered password with the correct password.
#
# TRUE:
#     Print "Access granted!"
#     break stops the loop.
#
# FALSE:
#     Print "Incorrect password. Try again."
#     Loop repeats and asks for another password.
#
# STEP 5: break
#
# Immediately terminates the nearest enclosing loop.


# ============================================================
# MISTAKES SECTION
# ============================================================


# MISTAKE 1: INCORRECT INDENTATION
#
# Incorrect:
#
# while True:
#     user = input("Enter password: ")
#
#     if user == correct_password:
#         print("Access granted!")
#         break
#
# print("Incorrect password. Try again.")
#
# PROBLEM:
# The incorrect-password message is outside the loop.
# It executes after the loop finishes, even when
# the password is correct.
#
# Correct:
#
# while True:
#     user = input("Enter password: ")
#
#     if user == correct_password:
#         print("Access granted!")
#         break
#
#     print("Incorrect password. Try again.")
#
# The message is inside the loop but outside the if block.


# MISTAKE 2: FORGETTING BREAK
#
# Incorrect:
#
# if user == correct_password:
#     print("Access granted!")
#
# PROBLEM:
# The loop never stops after a correct password.
#
# Correct:
#
# if user == correct_password:
#     print("Access granted!")
#     break


# MISTAKE 3: USING = INSTEAD OF ==
#
# Incorrect:
#
# if user = correct_password:
#
# PROBLEM:
# = assigns a value.
# == compares two values.
#
# Correct:
#
# if user == correct_password:


# MISTAKE 4: WRONG SPELLING
#
# Incorrect:
#
# print("invorrect password try again")
#
# Correct:
#
# print("Incorrect password. Try again.")
#
# Remember:
# Correct spelling and capitalization make output professional.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Understand this pattern:
#
# while True:
#     user_input = input("Enter something: ")
#
#     if condition:
#         print("Success!")
#         break
#
#     print("Try again.")
#
#
# REMEMBER:
#
# while True  = Keep repeating.
# if          = Check a condition.
# break       = Immediately stop the loop.
# Indentation = Controls which statements belong together.
#
# EXECUTION FLOW:
#
# Start
#   |
#   v
# Ask for password
#   |
#   v
# Check password
#   |
#   +---- Correct ----> Access granted! ---> break
#   |
#   +---- Incorrect --> Try again ----------> Repeat


# ============================================================
# TASK: PASSWORD ATTEMPT COUNTER
# Topic: while True + break + counter + if/else
# ============================================================

# Requirements:
#
# 1. Set correct_password = "python123".
# 2. Set attempts = 0.
# 3. Use while True.
# 4. Ask the user to enter a password.
# 5. Increase attempts by 1 after every entry.
# 6. If the password is correct:
#       Print "Access granted!"
#       Print the total number of attempts.
#       Stop the loop using break.
# 7. Otherwise:
#       Print "Incorrect password. Try again."
#
# Expected output:
#
# Enter a password: hello
# Incorrect password. Try again.
#
# Enter a password: 123456
# Incorrect password. Try again.
#
# Enter a password: python123
# Access granted!
# Total attempts: 3
#
# Write the code yourself!
# ============================================================

# ============================================================
# TASK: PASSWORD ATTEMPT COUNTER
# Topic: while True + break + counter + if/else
# ============================================================

correct_password = "python123"
attempts = 0

while True:

    user = input("Enter a password: ")

    attempts += 1

    if user == correct_password:
        print("Access granted!")
        print(f"Total attempts: {attempts}")
        break

    else:
        print("Incorrect password. Try again.")

# ====================


# Password Attempt Counter

correct_password = "python123"
attempts = 0

while attempts < 3:
    user = input("Enter your password: ")
    attempts += 1

    if user == correct_password:
        print("Access granted!")
        break
    else:
        print("Incorrect password. Try again.")
        print(f"Your attempts: {attempts}")

print("Program finished.")
