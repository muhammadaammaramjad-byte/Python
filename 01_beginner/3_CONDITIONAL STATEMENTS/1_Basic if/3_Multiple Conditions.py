# Basic Conditional Statements

age = 22
marks = 85

# 1. Check whether age is at least 18.
# Print "Adult" if True.

if age >= 18:
    print("Adult")
else:
    print("Minor")

# Output:
# Adult


# 2. Check whether marks are greater than or equal to 50.
# Print "Passed" if True.

if marks >= 50:
    print("Passed")
else:
    print("Failed")

# Output:
# Passed


# 3. Check whether age is at least 18 AND marks are at least 50.
# Print "Eligible" if both conditions are True.

if age >= 18 and marks >= 50:
    print("Eligible")
else:
    print("Not Eligible")

# Output:
# Eligible