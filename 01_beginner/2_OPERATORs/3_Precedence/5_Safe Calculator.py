# ==========================================
# Python Journey — Week 01
# Project: Safe Calculator
# ==========================================

# Ask the user for two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform basic arithmetic operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

# Display valid results
print("\n========== Calculator Results ==========")

print(f"Addition:       {addition}")
print(f"Subtraction:    {subtraction}")
print(f"Multiplication: {multiplication}")

# Check before performing division operations
if num2 != 0:
    division = num1 / num2
    floor_division = num1 // num2
    modulus = num1 % num2

    print(f"Division:       {division}")
    print(f"Floor Division: {floor_division}")
    print(f"Modulus:        {modulus}")

else:
    print("Division:       Cannot divide by zero.")
    print("Floor Division: Cannot divide by zero.")
    print("Modulus:        Cannot divide by zero.")

print("========================================")