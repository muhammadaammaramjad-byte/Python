# ============================================================
# TASK 05: SCHOLARSHIP ELIGIBILITY
# Topic: and / or
# ============================================================

# 1. POLISHED VERSION
# ------------------------------------------------------------
# Ask the user for:
# - Marks
# - Monthly family income
#
# Eligibility requirements:
# - Marks must be 85 or higher.
# - Monthly family income must be 50,000 or lower.
#
# If BOTH conditions are satisfied:
#     Print "Scholarship eligible."
# Otherwise:
#     Print "Not eligible."


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

marks = float(input("Enter your marks: "))
income = float(input("Enter your monthly family income: "))

if marks >= 85 and income <= 50000:
    print("Scholarship eligible.")
else:
    print("Not eligible.")


# 3. OUTPUT
# ------------------------------------------------------------

# Enter your marks: 87
# Enter your monthly family income: 10000
# Scholarship eligible.


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# GOOD NEWS:
# Your original code has NO logical or syntax mistakes.
#
# You correctly:
# 1. Used float() to accept numeric input.
# 2. Used >= to check marks.
# 3. Used <= to check family income.
# 4. Used and to combine both conditions.
# 5. Used if / else correctly.
# 6. Indented the print statements correctly.
#
# No corrections are required.


# 5. BEST WAY: IMPROVED VERSION
# ------------------------------------------------------------

marks = float(input("Enter your marks: "))
monthly_income = float(input("Enter your monthly family income: "))

is_marks_eligible = marks >= 85
is_income_eligible = monthly_income <= 50000

if is_marks_eligible and is_income_eligible:
    print("Scholarship eligible.")
else:
    print("Not eligible.")


# 6. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Example:
#
# marks = 87
# monthly_income = 10000
#
# is_marks_eligible = True
# is_income_eligible = True
#
# True and True = True
#
# Therefore:
# Scholarship eligible.


# 7. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Your original solution is already correct.
# 2. Use meaningful variable names.
# 3. Break complex conditions into smaller variables.
# 4. Remember: AND requires BOTH conditions to be True.
# 5. Test different cases:
#
#    87 marks, 10000 income  -> Eligible
#    80 marks, 10000 income  -> Not eligible
#    90 marks, 60000 income  -> Not eligible
#    85 marks, 50000 income  -> Eligible
#
# IMPORTANT:
# The improved version is easier to read and debug.
# For a beginner, both approaches are worth learning.
#
# FINAL RESULT:
# Your Task 05 is successfully completed.