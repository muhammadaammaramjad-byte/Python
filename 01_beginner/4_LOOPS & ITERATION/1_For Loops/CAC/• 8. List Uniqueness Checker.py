
# ============================================================
# TASK: IMPLEMENT EXPONENTIAL BACKOFF
# Topic: while loop + time.sleep() + counter + multiplication
# ============================================================

# RULES:
# 1. Starting wait time = 1 second.
# 2. Double the wait time after every retry.
# 3. Stop after 5 retries.
#
# Expected wait times:
# 1 -> 2 -> 4 -> 8 -> 16 seconds


# ============================================================
# 1. POLISHED VERSION
# ============================================================

import time

# STEP 1: INITIALIZE VARIABLES
wait_time = 1
max_retries = 5
attempts = 0

# STEP 2: REPEAT UNTIL MAXIMUM RETRIES
while attempts < max_retries:

    # STEP 3: DISPLAY CURRENT ATTEMPT AND WAIT TIME
    print(f"Attempt {attempts + 1}: Waiting {wait_time} seconds")

    # STEP 4: WAIT FOR THE SPECIFIED TIME
    time.sleep(wait_time)

    # STEP 5: DOUBLE THE WAIT TIME
    wait_time *= 2

    # STEP 6: INCREASE ATTEMPT COUNTER
    attempts += 1

# STEP 7: DISPLAY COMPLETION MESSAGE
print("Maximum retries reached!")


# ============================================================
# 2. OUTPUT
# ============================================================

# Attempt 1: Waiting 1 seconds
# Attempt 2: Waiting 2 seconds
# Attempt 3: Waiting 4 seconds
# Attempt 4: Waiting 8 seconds
# Attempt 5: Waiting 16 seconds
# Maximum retries reached!

# NOTE:
# Actual execution takes approximately 31 seconds.
# 1 + 2 + 4 + 8 + 16 = 31 seconds.


# ============================================================
# 3. YOUR MISTAKES — EXPLAINED AND CORRECTED
# ============================================================

# MISTAKE 1: VARIABLE SPELLING
# ------------------------------------------------------------

# YOUR CODE:
#
# attemps = 0

# PROBLEM:
# "attemps" is a spelling mistake.
#
# CORRECT:
attempts = 0

# Use meaningful and correctly spelled variable names.


# MISTAKE 2: VARIABLE NAME CONSISTENCY
# ------------------------------------------------------------

# YOUR CODE:
#
# max_tries = 5
# attemps = 0

# This code works, but using different naming styles
# can make your code harder to understand.

# BETTER:
max_retries = 5
attempts = 0

# Both names clearly describe their purpose.


# MISTAKE 3: PRINT FORMATTING
# ------------------------------------------------------------

# YOUR CODE:
#
# print("attemps", attemps + 1, "wait time", wait_time)

# This works correctly.
#
# However, an f-string is cleaner and easier to read.

# BETTER:
print(f"Attempt {attempts + 1}: Waiting {wait_time} seconds")

# NOTE:
# Do not run this extra print statement outside
# the loop without defining the required variables.


# MISTAKE 4: UNDERSTANDING THE RETRY COUNTER
# ------------------------------------------------------------

# YOUR CODE:
#
# while attempts < max_retries:
#     ...
#     attempts += 1

# This is correct.
#
# But understand the difference:
#
# attempts = 0  -> Before starting
# attempts = 1  -> After first iteration
# attempts = 2  -> After second iteration
# attempts = 5  -> Loop stops
#
# The condition attempts < max_retries
# becomes False when attempts reaches 5.


# ============================================================
# 4. HOW EXPONENTIAL BACKOFF WORKS
# ============================================================

# INITIAL VALUES:
#
# wait_time = 1
# attempts = 0
# max_retries = 5
#
#
# ITERATION 1:
# Print: Attempt 1, wait 1 second
# Sleep: 1 second
# Double: 1 * 2 = 2
# Counter: 0 + 1 = 1
#
#
# ITERATION 2:
# Print: Attempt 2, wait 2 seconds
# Sleep: 2 seconds
# Double: 2 * 2 = 4
# Counter: 1 + 1 = 2
#
#
# ITERATION 3:
# Print: Attempt 3, wait 4 seconds
# Sleep: 4 seconds
# Double: 4 * 2 = 8
# Counter: 2 + 1 = 3
#
#
# ITERATION 4:
# Print: Attempt 4, wait 8 seconds
# Sleep: 8 seconds
# Double: 8 * 2 = 16
# Counter: 3 + 1 = 4
#
#
# ITERATION 5:
# Print: Attempt 5, wait 16 seconds
# Sleep: 16 seconds
# Double: 16 * 2 = 32
# Counter: 4 + 1 = 5
#
#
# LOOP STOPS:
# 5 < 5 = False
#
# Maximum retries reached!


# ============================================================
# 5. IMPORTANT PYTHON CONCEPTS
# ============================================================

# A. time.sleep()
#
# Pauses program execution for a specified number of seconds.
#
# time.sleep(1)   -> Wait 1 second
# time.sleep(2)   -> Wait 2 seconds
# time.sleep(5)   -> Wait 5 seconds


# B. MULTIPLICATION ASSIGNMENT
#
# wait_time *= 2
#
# Equivalent to:
#
# wait_time = wait_time * 2
#
# This doubles the current wait time.


# C. COUNTER INCREMENT
#
# attempts += 1
#
# Equivalent to:
#
# attempts = attempts + 1
#
# This increases the counter by one.


# D. WHILE LOOP
#
# while attempts < max_retries:
#     ...
#
# Repeats while the condition is True.
#
# When attempts reaches 5, the condition becomes False.


# ============================================================
# 6. BEST WAY ADVICE
# ============================================================

# 1. Your original logic is correct.
#
# 2. Use attempts instead of attemps.
#
# 3. Use max_retries for clearer naming.
#
# 4. Use f-strings for readable output.
#
# 5. Update both wait_time and attempts inside the loop.
#
# 6. Remember that time.sleep() blocks program execution.
#
# 7. In real applications, use a maximum wait-time limit
#    to prevent extremely long delays.
#
# 8. Real network retry systems should also retry an
#    actual failed operation, not just sleep repeatedly.


# ============================================================
# 7. BONUS: EXPONENTIAL BACKOFF WITH MAXIMUM WAIT TIME
# ============================================================

# import time
#
# wait_time = 1
# max_retries = 5
# max_wait = 8
# attempts = 0
#
# while attempts < max_retries:
#
#     print(f"Attempt {attempts + 1}: Waiting {wait_time} seconds")
#
#     time.sleep(wait_time)
#
#     wait_time = min(wait_time * 2, max_wait)
#
#     attempts += 1
#
# OUTPUT:
#
# Attempt 1: Waiting 1 seconds
# Attempt 2: Waiting 2 seconds
# Attempt 3: Waiting 4 seconds
# Attempt 4: Waiting 8 seconds
# Attempt 5: Waiting 8 seconds
#
# Explanation:
# min() prevents the wait time from exceeding 8 seconds.


# ============================================================
# 8. YOUR NEXT PRACTICE TASK
# ============================================================

# TASK: EXPONENTIAL BACKOFF WITH A RETRY MESSAGE
#
# Requirements:
#
# 1. Start with wait_time = 2.
#
# 2. Set max_retries = 4.
#
# 3. Use while loop.
#
# 4. Print the current attempt.
#
# 5. Print the current wait time.
#
# 6. Use time.sleep() to pause execution.
#
# 7. Double wait_time after every iteration.
#
# 8. Increase attempts by 1.
#
# 9. Stop after 4 attempts.
#
# EXPECTED WAIT TIMES:
#
# Attempt 1 -> 2 seconds
# Attempt 2 -> 4 seconds
# Attempt 3 -> 8 seconds
# Attempt 4 -> 16 seconds
#
# BONUS:
# Add max_wait = 10.
# Prevent wait_time from exceeding 10 seconds.
#
# ============================================================
# END OF LESSON
# ============================================================

# ============================================================
# TASK: EXPONENTIAL BACKOFF WITH A RETRY MESSAGE
# Topics: while loop + counter + time.sleep() + *=
# ============================================================

import time

# STEP 1: INITIALIZE VARIABLES
wait_time = 2
max_retries = 4
attempts = 0
max_wait = 10

# STEP 2: START WHILE LOOP
while attempts < max_retries:

    # STEP 3: DISPLAY CURRENT ATTEMPT
    print(f"Attempt {attempts + 1}")

    # STEP 4: DISPLAY WAIT TIME
    print(f"Waiting {wait_time} seconds...")

    # STEP 5: PAUSE EXECUTION
    time.sleep(wait_time)

    # STEP 6: INCREASE ATTEMPTS
    attempts += 1

    # STEP 7: DOUBLE WAIT TIME
    wait_time *= 2

    # STEP 8: PREVENT WAIT TIME EXCEEDING MAXIMUM
    if wait_time > max_wait:
        wait_time = max_wait

print("Maximum retries reached!")
# =================================================

# ============================================================
# TASK: PASSWORD VALIDATION WITH MAXIMUM RETRIES
# Topics: while loop + if/else + break + time.sleep()
#         + exponential backoff
# ============================================================

import time

# STEP 1: SETUP
pass_word = "123"
max_retries = 4
attempts = 0
wait_time = 2

# STEP 2: PASSWORD VALIDATION
while attempts < max_retries:

    # GET USER INPUT
    user = input("Enter your password: ")

    # COUNT ATTEMPTS
    attempts += 1

    # CHECK PASSWORD
    if user == pass_word:
        print("Login successful!")
        break

    else:
        print("Incorrect password!")

    # CHECK MAXIMUM RETRIES
    if attempts == max_retries:
        print("Maximum retries reached!")
        break

    # EXPONENTIAL BACKOFF
    print(f"Attempt {attempts}: Waiting {wait_time} seconds.")

    time.sleep(wait_time)

    # DOUBLE WAITING TIME
    wait_time *= 2

# STEP 3: DISPLAY TOTAL ATTEMPTS
print(f"Total attempts: {attempts}")

# ============================================================
# TASK 2: PASSWORD VALIDATION WITH LIMITED ATTEMPTS
# Topics: while + if/else + counter + break
# ============================================================

# STEP 1: INITIALIZE VARIABLES
password = "python123"
max_attempts = 4
attempts = 0

# STEP 2: START WHILE LOOP
while attempts < max_attempts:

    # STEP 3: GET USER INPUT
    user = input("Enter your password: ")

    # STEP 4: INCREASE ATTEMPTS
    attempts += 1

    # STEP 5: CHECK PASSWORD
    if user == password:
        print("Login successful!")
        break

    else:
        print("Incorrect password!")

        # STEP 6: DISPLAY REMAINING ATTEMPTS
        remaining = max_attempts - attempts
        print(f"Remaining attempts: {remaining}")

    # STEP 7: CHECK MAXIMUM ATTEMPTS
    if attempts == max_attempts:
        print("Account locked!")

# STEP 8: DISPLAY TOTAL ATTEMPTS
print(f"Total attempts: {attempts}")
