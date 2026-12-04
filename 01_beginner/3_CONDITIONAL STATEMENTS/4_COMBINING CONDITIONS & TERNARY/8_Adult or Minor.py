# ============================================================
# TASK 08: ADULT OR MINOR
# Topic: Ternary Expression (Inline if-else)
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Ask the user to enter their age.
#
# Requirements:
# - If age is 18 or above, assign "Adult".
# - Otherwise, assign "Minor".
#
# Use a ternary expression to assign the result.
# Print the result.


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

age = int(input("Please enter your age: "))

status = "Adult" if age >= 18 else "Minor"

print(status)


# 3. OUTPUT
# ------------------------------------------------------------

# Please enter your age: 19
# Adult


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# MISTAKE 1: Incorrect colon after the condition
#
# Your attempt:
# status = "Adult" if age >= 18: else: "Minor"
#
# Problem:
# Ternary expressions do not use colons.
# Colons belong to normal if-else statements.
#
# Correction:
# status = "Adult" if age >= 18 else "Minor"


# MISTAKE 2: Incorrect colon after else
#
# Your attempt:
# status = "Adult" if age >= 18 else: "Minor"
#
# Problem:
# You added a colon after else.
# Python expects the alternative value directly.
#
# Correction:
# status = "Adult" if age >= 18 else "Minor"


# IMPORTANT:
# Both attempts produced SyntaxError.
# They were syntax mistakes, not logical mistakes.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

age = int(input("Please enter your age: "))

status = "Adult" if age >= 18 else "Minor"

print(status)


# 6. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Given:
# age = 19
#
# Expression:
# status = "Adult" if age >= 18 else "Minor"
#
# Step 1:
# Check the condition:
# 19 >= 18
# True
#
# Step 2:
# Condition is True.
# Select "Adult".
#
# Step 3:
# Assign the selected value:
# status = "Adult"
#
# Step 4:
# Print the result:
# Adult


# 7. TERNARY EXPRESSION STRUCTURE
# ------------------------------------------------------------

# General syntax:
#
# variable = value_if_true if condition else value_if_false
#
# Remember the order:
#
# 1. Value if True
# 2. if
# 3. Condition
# 4. else
# 5. Value if False
#
# Example:
#
# result = "Pass" if marks >= 50 else "Fail"


# 8. TEST DIFFERENT CONDITIONS
# ------------------------------------------------------------

# age = 15  -> Minor
# age = 17  -> Minor
# age = 18  -> Adult
# age = 19  -> Adult
# age = 25  -> Adult


# 9. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Ternary expressions are useful for simple decisions.
#
# 2. Remember: Ternary expressions are written on one line.
#
# 3. Do not use colons in a ternary expression.
#
# 4. Use normal if-else when the logic becomes complex.
#
# 5. Understand the difference:
#
# NORMAL IF-ELSE:
#
# if age >= 18:
#     status = "Adult"
# else:
#     status = "Minor"
#
# TERNARY EXPRESSION:
#
# status = "Adult" if age >= 18 else "Minor"
#
# Both produce the same result.


# ============================================================
# FINAL RESULT
# ============================================================
# First attempt: SyntaxError (unnecessary colons).
# Second attempt: SyntaxError (colon after else).
# Third attempt: Correct!
#
# KEY LESSON:
# value_if_true if condition else value_if_false
# ============================================================