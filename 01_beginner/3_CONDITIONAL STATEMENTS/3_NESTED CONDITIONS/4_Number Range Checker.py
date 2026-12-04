# ============================================================
# TASK 07: Number Range Checker
# Topic: Flatten with and (instead of nested if)
# ============================================================

# Ask the user to enter a number.
number = float(input("Enter a number: "))

# Check whether the number is:
# - Greater than or equal to 1
# - Less than or equal to 100
#
# If BOTH conditions are True:
#     Print "Number is in range."
# Otherwise:
#     Print "Number is out of range."

if number >= 1 and number <= 100:
    print("Number is in range.")
else:
    print("Number is out of range.")


# ============================================================
# EXPECTED OUTPUT 1: Number inside the range
# ============================================================

# Enter a number: 20
# Number is in range.


# ============================================================
# EXPECTED OUTPUT 2: Number below the range
# ============================================================

# Enter a number: 0
# Number is out of range.


# ============================================================
# EXPECTED OUTPUT 3: Number above the range
# ============================================================

# Enter a number: 150
# Number is out of range.


# ============================================================
# EXPECTED OUTPUT 4: Boundary values
# ============================================================

# Enter a number: 1
# Number is in range.

# Enter a number: 100
# Number is in range.


# ============================================================
# IMPORTANT: UNDERSTAND and vs or
# ============================================================

# and = BOTH conditions must be True.
if number >= 1 and number <= 100:
    print("Within range.")

# or = AT LEAST ONE condition must be True.
if number < 1 or number > 100:
    print("Outside range.")


# ============================================================
# BONUS: PYTHON CHAINED COMPARISON
# ============================================================

# Python also supports this shorter syntax.

if 1 <= number <= 100:
    print("Number is in range.")
else:
    print("Number is out of range.")