
# ==========================================
# SQUARE & CUBE CALCULATOR
# ==========================================

# Ask the user to enter a number.

number = float(input("Enter a number: "))


# Calculate the square and cube.

square = number ** 2
cube = number ** 3


# Display the results.

print("\n========== RESULTS ==========")

print(f"Original Number : {number:g}")
print(f"Square          : {square:g}")
print(f"Cube            : {cube:g}")

print("=============================")
