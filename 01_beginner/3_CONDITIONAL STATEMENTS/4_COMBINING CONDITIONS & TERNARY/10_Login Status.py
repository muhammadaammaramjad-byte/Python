# ============================================================
# TASK 10: LOGIN STATUS
# Topic: Combining Conditions (and) + Ternary Expression
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Set the correct login credentials:
# - username = "admin"
# - password = "python123"
#
# Ask the user to enter:
# - Username
# - Password
#
# Requirements:
# - Both username and password must be correct.
# - Use the AND operator to combine both conditions.
# - Use a ternary expression to assign the result.
#
# If both credentials are correct:
#     "Login successful."
# Otherwise:
#     "Login failed."
#
# Print the result.


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

username = "admin"
password = "python123"

username1 = input("Enter your username: ")
password1 = input("Enter your password: ")

status = "Login successful." if username == username1 and password == password1 else "Login failed"

print(status)


# 3. OUTPUT
# ------------------------------------------------------------

# Enter your username: admin
# Enter your password: python123
# Login successful.


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# MISTAKE 1: Incorrect use of elif in a ternary expression
#
# Your attempt:
#
# status = "Login successful." if username == username1 elif password == password1 else "Login failed"
#
# Problem:
# Ternary expressions do not support elif.
#
# The ternary expression has only:
# - One True value
# - One condition
# - One False value
#
# Correction:
#
# status = "Login successful." if username == username1 and password == password1 else "Login failed"


# MISTAKE 2: Incorrect condition structure
#
# Your first attempt checked username and password
# as separate conditions using elif.
#
# Problem:
# Login requires BOTH credentials to be correct.
#
# Correction:
# Use and to combine both conditions.
#
# username == username1 and password == password1
#
# Explanation:
# AND returns True only when BOTH conditions are True.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

correct_username = "admin"
correct_password = "python123"

entered_username = input("Enter your username: ")
entered_password = input("Enter your password: ")

status = (
    "Login successful."
    if entered_username == correct_username
    and entered_password == correct_password
    else "Login failed."
)

print(status)


# 6. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Given:
#
# correct_username = "admin"
# correct_password = "python123"
#
# entered_username = "admin"
# entered_password = "python123"
#
# Step 1: Check username
#
# entered_username == correct_username
# "admin" == "admin"
# True
#
# Step 2: Check password
#
# entered_password == correct_password
# "python123" == "python123"
# True
#
# Step 3: Combine conditions
#
# True and True
# = True
#
# Step 4: Evaluate ternary expression
#
# Condition is True.
# Select "Login successful."
#
# Final output:
# Login successful.


# 7. TEST DIFFERENT CONDITIONS
# ------------------------------------------------------------

# Correct username + Correct password
# admin / python123
# Result: Login successful.
#
# Correct username + Incorrect password
# admin / wrong123
# Result: Login failed.
#
# Incorrect username + Correct password
# user / python123
# Result: Login failed.
#
# Incorrect username + Incorrect password
# user / wrong123
# Result: Login failed.


# 8. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Use meaningful variable names.
#
#    username1 -> entered_username
#    password1 -> entered_password
#
# 2. Use and when BOTH conditions must be True.
#
# 3. Remember:
#
#    Ternary expression:
#    value_if_true if condition else value_if_false
#
# 4. Never use elif inside a ternary expression.
#
# 5. Parentheses can improve readability when
#    a ternary expression contains multiple conditions.
#
# 6. Python's and operator uses short-circuit evaluation.
#    If the username is incorrect, Python does not need
#    to evaluate the password comparison.
#
# SECURITY NOTE:
# This is a beginner practice example.
# Real login systems should never store plain-text
# passwords. They should use secure password hashing
# and appropriate authentication protections.


# ============================================================
# FINAL RESULT
# ============================================================
# First attempt: SyntaxError (incorrect use of elif).
# Second attempt: Correct logic and syntax.
# Improved version: Clearer variable names and formatting.
#
# KEY LESSON:
# AND + TERNARY
#
# result = "Success" if condition1 and condition2 else "Fail"
# ============================================================