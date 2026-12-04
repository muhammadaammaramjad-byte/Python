# ============================================================
# TASK 09: PASS OR FAIL
# Topic: Ternary Expression (Inline if-else)
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Ask the user to enter their exam marks.
#
# Requirements:
# - If marks are 50 or above, assign "Pass".
# - Otherwise, assign "Fail".
#
# Use a ternary expression to assign the result.
# Print the result.


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

marks = int(input("Enter your exam marks: "))

status = "Pass" if marks >= 50 else "Fail"

print(status)


# 3. OUTPUT
# ------------------------------------------------------------

# Enter your exam marks: 88
# Pass


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# GOOD NEWS:
# Your code has NO syntax mistakes.
# Your code has NO logical mistakes.
#
# Everything is correct:
#
# 1. int() converts input into an integer.
# 2. marks >= 50 checks the passing requirement.
# 3. Ternary expression selects Pass or Fail.
# 4. print(status) displays the result.
#
# No corrections are required.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

marks = int(input("Enter your exam marks: "))

status = "Pass" if marks >= 50 else "Fail"

print(status)


# 6. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Given:
# marks = 88
#
# Expression:
# status = "Pass" if marks >= 50 else "Fail"
#
# Step 1:
# Check the condition:
# 88 >= 50
# True
#
# Step 2:
# Select "Pass".
#
# Step 3:
# Assign:
# status = "Pass"
#
# Step 4:
# Print:
# Pass


# 7. TEST DIFFERENT CONDITIONS
# ------------------------------------------------------------

# marks = 35  -> Fail
# marks = 49  -> Fail
# marks = 50  -> Pass
# marks = 75  -> Pass
# marks = 88  -> Pass
# marks = 100 -> Pass


# 8. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Your solution is already clean and readable.
#
# 2. Use >= when the boundary value is included.
#
# 3. Remember the ternary structure:
#
#    value_if_true if condition else value_if_false
#
# 4. Test boundary values, especially 49 and 50.
#
# 5. For real exam applications, consider validating
#    marks to ensure they are between 0 and 100.
#
# OPTIONAL IMPROVEMENT:
#
# if 0 <= marks <= 100:
#     status = "Pass" if marks >= 50 else "Fail"
#     print(status)
# else:
#     print("Invalid marks.")


# ============================================================
# FINAL RESULT
# ============================================================
# Status: Successfully completed.
# Syntax: Correct.
# Logic: Correct.
# Code quality: Good.
#
# KEY LESSON:
# A ternary expression assigns one of two values
# depending on whether a condition is True or False.
# ============================================================