# ==================================================
# TASK 04: Number Range Checker
# Topic: Chained Comparisons
# ==================================================

# Step 1: Ask the user to enter a number
number = int(input("Enter a number: "))

# Step 2: Check whether the number is greater than 10
#         AND less than 50 using chained comparison
if 10 < number < 50:
    print("Number is in range.")
else:
    print("Number is out of range.")


# ==================================================
# EXPECTED OUTPUTS
# ==================================================

# Example 1:
# Enter a number: 25
# Number is in range.

# Example 2:
# Enter a number: 88
# Number is out of range.

# Example 3:
# Enter a number: 10
# Number is out of range.

# Example 4:
# Enter a number: 50
# Number is out of range.


# ==================================================
# YOUR MISTAKE / CORRECTION
# ==================================================

# Your original condition:
if number != 0 and number > 0:
    if number > 10 and number < 50:
        print("good")
    else:
        print("limit")
else:
    print("try again")

# Problems:
# 1. The first condition is unnecessary.
# 2. The nested if is unnecessary.
# 3. You were asked to practise chained comparisons.

# Correct chained comparison:
# 10 < number < 50

# This means:
# number > 10 AND number < 50

# Remember:
# 10 < number < 50  -> Greater than 10 and less than 50
# 10 <= number <= 50 -> Between 10 and 50, including both.