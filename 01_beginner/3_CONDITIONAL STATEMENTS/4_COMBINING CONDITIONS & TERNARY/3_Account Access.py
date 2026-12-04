# ==================================================
# TASK 03: Account Access
# Topic: not (Logical NOT Operator)
# ==================================================

# Step 1: Set the account status
is_blocked = False

# Step 2: Check whether the account is NOT blocked
if not is_blocked:
    print("Access allowed.")
else:
    print("Access denied.")

# OUTPUT:
# Access allowed.


# ==================================================
# YOUR MISTAKE
# ==================================================

# You wrote:
is_blocked = "False"

# "False" is a STRING, not a Boolean.
# Every non-empty string is truthy in Python.
# Therefore:
if not is_blocked:
    print("Access allowed.")
else:
    print("Access denied.")

# OUTPUT:
# Access denied.


# ==================================================
# CORRECTION
# ==================================================

# Correct Boolean values (without quotation marks):
is_blocked = False   # Boolean False
is_blocked = True    # Boolean True

# Remember:
# False  -> not False -> True
# True   -> not True  -> False
#
# Use False, NOT "False".