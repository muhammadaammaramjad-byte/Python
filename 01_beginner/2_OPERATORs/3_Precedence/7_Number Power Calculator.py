# ==========================================
# Python Journey — Week 01
# Project: Power Calculator
# ==========================================

# Ask the user for a base and exponent
base = float(input("Enter the base: "))
exponent = float(input("Enter the exponent: "))

# Calculate power, square and cube
power = base ** exponent
square = base ** 2
cube = base ** 3

# Display all results
print("\n========== Power Calculator ==========")
print(f"Base:       {base}")
print(f"Exponent:   {exponent}")
print(f"Power:      {power}")
print(f"Square:     {square}")
print(f"Cube:       {cube}")
print("======================================")