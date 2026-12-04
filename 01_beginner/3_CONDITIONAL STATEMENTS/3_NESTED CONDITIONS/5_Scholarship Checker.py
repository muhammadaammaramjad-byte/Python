# ============================================================
# TASK 08: Scholarship Checker
# Topic: Deeper Branching (Maximum 2 Levels)
# ============================================================

# Ask the user for:
# - Marks
# - Family monthly income

marks = int(input("Enter your marks: "))
income = int(input("Enter your family monthly income: "))

# First check whether marks are at least 85.
# If True, check whether family income is <= 50000.
#
# If both conditions are True:
#     Print "Scholarship approved."
# If marks are sufficient but income is too high:
#     Print "Income exceeds the limit."
# Otherwise:
#     Print "Marks requirement not met."

if marks >= 85:
    if income <= 50000:
        print("Scholarship approved.")
    else:
        print("Income exceeds the limit.")
else:
    print("Marks requirement not met.")


# ============================================================
# EXPECTED OUTPUT 1: Scholarship Approved
# ============================================================

# Enter your marks: 86
# Enter your family monthly income: 10000
# Scholarship approved.


# ============================================================
# EXPECTED OUTPUT 2: Income Exceeds the Limit
# ============================================================

# Enter your marks: 90
# Enter your family monthly income: 60000
# Income exceeds the limit.


# ============================================================
# EXPECTED OUTPUT 3: Marks Requirement Not Met
# ============================================================

# Enter your marks: 70
# Enter your family monthly income: 10000
# Marks requirement not met.


# ============================================================
# ALTERNATIVE: FLATTEN WITH and
# ============================================================

if marks >= 85 and income <= 50000:
    print("Scholarship approved.")
else:
    print("Scholarship not approved.")


# ============================================================
# KEY CONCEPTS
# ============================================================

# Nested conditions:
# Check the first condition, then check the second condition.

if marks >= 85:
    if income <= 50000:
        print("Approved.")

# Flattened conditions:
# Check both conditions together using and.

if marks >= 85 and income <= 50000:
    print("Approved.")