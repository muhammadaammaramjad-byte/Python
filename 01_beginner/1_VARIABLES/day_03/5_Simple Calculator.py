
# ==================================================
# Task 10 — Simple Calculator
# ==================================================

# 1. Get two numbers from the user

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))


# ==================================================
# 2. Perform arithmetic operations
# ==================================================

addition = num1 + num2

subtraction = num1 - num2

multiplication = num1 * num2

# Prevent division by zero
if num2 != 0:
    division = num1 / num2
else:
    division = None


# ==================================================
# 3. Display calculation results
# ==================================================

print("\n========== CALCULATOR RESULTS ==========")

print(f"Addition:       {num1} + {num2} = {addition}")
print(f"Subtraction:    {num1} - {num2} = {subtraction}")
print(f"Multiplication: {num1} * {num2} = {multiplication}")

if division is not None:
    print(f"Division:       {num1} / {num2} = {division}")
else:
    print("Division:       Cannot divide by zero.")

print("========================================")


# Example input:
# Enter the first number: 20
# Enter the second number: 5

# Output:
# ========== CALCULATOR RESULTS ==========
# Addition:       20.0 + 5.0 = 25.0
# Subtraction:    20.0 - 5.0 = 15.0
# Multiplication: 20.0 * 5.0 = 100.0
# Division:       20.0 / 5.0 = 4.0
# ========================================


# ==================================================
# Important Concepts
# ==================================================

# float() = Converts user input into a decimal number.

# + = Addition
# - = Subtraction
# * = Multiplication
# / = Division

# if = Checks a condition.
# != = Means "not equal to".
# is not None = Checks that a value is not None.

# Division by zero is not allowed in Python.


# ==================================================
# Extra Practice
# ==================================================

# Task A:
# Add a third number and calculate the total.

num3 = float(input("Enter a third number: "))

total = num1 + num2 + num3

print(f"Sum of three numbers: {total}")


# Task B:
# Calculate the average of three numbers.

average = total / 3

print(f"Average: {average:.2f}")


# ==================================================
# Task Complete
# ==================================================
