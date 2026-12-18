# ============================================================
# TASK: LIMITED LOGIN ATTEMPTS
# Topic: while loop + counter + break + if-else
# ============================================================


# 1. INITIAL VALUES
correct_password = "admin123"
attempts = 0
max_attempts = 3


# 2. START THE LOOP
while attempts < max_attempts:

    # 3. ASK FOR PASSWORD
    user = input("Enter a password: ")

    # 4. INCREASE ATTEMPTS
    attempts += 1

    # 5. CHECK PASSWORD
    if user == correct_password:

        # CORRECT PASSWORD
        print("Login successful!")

        # STOP THE LOOP
        break

    else:

        # INCORRECT PASSWORD
        print("Incorrect password!")
        print("Attempts used:", attempts)


# 6. CHECK WHETHER ACCOUNT SHOULD BE LOCKED
if attempts == max_attempts and user != correct_password:

    print("Account locked!")


# ============================================================
# OUTPUT 1: THREE INCORRECT ATTEMPTS
# ============================================================

# Enter a password: 123
# Incorrect password!
# Attempts used: 1

# Enter a password: hello
# Incorrect password!
# Attempts used: 2

# Enter a password: 456
# Incorrect password!
# Attempts used: 3

# Account locked!


# ============================================================
# OUTPUT 2: CORRECT PASSWORD ON SECOND ATTEMPT
# ============================================================

# Enter a password: hello
# Incorrect password!
# Attempts used: 1

# Enter a password: admin123
# Login successful!


# ============================================================
# OUTPUT 3: CORRECT PASSWORD ON FIRST ATTEMPT
# ============================================================

    # Enter a password: admin123
    # Login successful!


# ============================================================
# UNDERSTANDING: HOW DOES THIS CODE WORK?
# ============================================================


# STEP 1: INITIAL VALUES

correct_password = "admin123"
attempts = 0
max_attempts = 3

# correct_password = The actual password.
# attempts = Number of attempts already used.
# max_attempts = Maximum allowed attempts.


# STEP 2: WHILE CONDITION

while attempts < max_attempts:

# Initially:
# 0 < 3 = TRUE
#
# The loop starts.
#
# After first incorrect attempt:
# 1 < 3 = TRUE
#
# After second incorrect attempt:
# 2 < 3 = TRUE
#
# After third incorrect attempt:
# 3 < 3 = FALSE
#
# The loop stops.


# STEP 3: USER INPUT

user = input("Enter a password: ")

# Receives the password entered by the user.


# STEP 4: COUNTER

attempts += 1

# Same as:
attempts = attempts + 1

# 0 -> 1 -> 2 -> 3


# STEP 5: PASSWORD COMPARISON

if user == correct_password:

# If password is correct:
# Print Login successful!
# Execute break.


# STEP 6: ACCOUNT LOCK

if attempts == max_attempts and user != correct_password:

# Both conditions must be TRUE:
#
# attempts == 3
# user != correct_password
#
# Then print Account locked!


# ============================================================
# LOOP EXECUTION TABLE
# ============================================================

# Attempt | Password  | Attempts | Result
# ---------------------------------------------
#    1    |   hello   |    1     | Incorrect
#    2    |   123456  |    2     | Incorrect
#    3    |   test    |    3     | Account locked!


# ============================================================
# MISTAKES SECTION
# ============================================================


# MISTAKE 1: ACCOUNT LOCKED INSIDE THE LOOP
#
# YOUR ORIGINAL CODE:
#
# else:
#     print("incorrect attempts:", attempts)
#     print("Account locked!")
#
# PROBLEM:
# Account locked prints after every incorrect attempt.
#
# CORRECT:
#
# else:
#     print("Incorrect password!")
#
# if attempts == max_attempts and user != correct_password:
#     print("Account locked!")
#
# Account locking is checked after the loop.


# MISTAKE 2: FORGETTING TO INCREASE THE COUNTER
#
# Incorrect:
#
# while attempts < max_attempts:
#     user = input("Enter password: ")
#
# PROBLEM:
# attempts stays at 0.
# The loop can continue forever.
#
# Correct:
#
# attempts += 1


# MISTAKE 3: INCREASING THE COUNTER AFTER THE CHECK
#
# Less suitable:
#
# if user == correct_password:
#     print("Login successful!")
#     break
#
# attempts += 1
#
# PROBLEM:
# A correct password stops the loop before
# the counter increases.
#
# Correct:
#
# user = input("Enter password: ")
# attempts += 1
#
# if user == correct_password:
#     print("Login successful!")
#     break


# MISTAKE 4: WRONG LOOP CONDITION
#
# Incorrect:
#
# while attempts <= max_attempts:
#
# PROBLEM:
# Allows a fourth attempt when attempts is 3.
#
# Correct:
#
# while attempts < max_attempts:


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Remember this execution pattern:
#
# Initialize
#     |
#     v
# Check attempt limit
#     |
#     v
# Ask for password
#     |
#     v
# Increase counter
#     |
#     v
# Compare password
#     |
#   +-+----------+
#   |            |
# Correct     Incorrect
#   |            |
#   v            v
# Success!    Try again
#   |            |
#  break         |
#   |            v
#   |       Check limit
#   |            |
#   |       If limit reached
#   |            |
#   |            v
#   |      Account locked!
#   |
#   v
#  End
#
#
# IMPORTANT:
#
# while = Controls repetition.
# attempts = Counts attempts.
# max_attempts = Sets the limit.
# break = Stops immediately after successful login.
# if outside the loop = Checks the final login result.


# ============================================================
# ONLY ONE PRACTICE TASK
# ============================================================

# TASK: LIMITED NUMBER GUESSING
#
# Topic: while + counter + break + if-elif-else
#
# Requirements:
#
# 1. Set secret_number = 15.
# 2. Set attempts = 0.
# 3. Set max_attempts = 3.
# 4. Allow only 3 guesses.
# 5. Increase attempts after every guess.
# 6. If the guess is correct:
#       Print "Correct! You won!"
#       Stop the loop using break.
# 7. If the guess is incorrect:
#       Print "Wrong guess!"
# 8. If all three guesses are incorrect:
#       Print "Game over!"
#
# Expected output:
#
# Guess: 10
# Wrong guess!
#
# Guess: 20
# Wrong guess!
#
# Guess: 5
# Wrong guess!
#
# Game over!
#
# Write the complete code yourself.
# ============================================================