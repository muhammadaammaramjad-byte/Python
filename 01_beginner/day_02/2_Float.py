
# ==================================================
# Task 2 — Float (float)
# ==================================================

# 1. Convert a string into a float

price = "49.99"

price = float(price)

print("This is a float:", price)
print("Data type:", type(price))

# Output:
# This is a float: 49.99
# Data type: <class 'float'>


# 2. Convert a string into a float and multiply

quantity = "5"

quantity = float(quantity)

print("Quantity:", quantity)
print("Quantity multiplied by 10:", quantity * 10)

# Output:
# Quantity: 5.0
# Quantity multiplied by 10: 50.0

# Explanation:
# float() converts the string "5" into the float 5.0.
# Multiplying 5.0 by 10 produces 50.0.


# 3. Divide two float numbers

a = 10.0
b = 3.0

print("This is the division result:", a / b)

# Output:
# This is the division result: 3.3333333333333335

# Explanation:
# The / operator performs division.
# Floating-point results may contain small precision limitations.


# 4. Calculate the total price

item_price = 125.50
quantity = 4.0

total_price = item_price * quantity

print("Item price:", item_price)
print("Quantity:", quantity)
print("Total price:", total_price)

# Output:
# Item price: 125.5
# Quantity: 4.0
# Total price: 502.0


# ==================================================
# Important Concepts
# ==================================================

# float = A number that can contain a decimal point.
# Examples: 10.5, 49.99, 3.14

# float() = Converts a compatible value into a float.
# Example: float("5") produces 5.0

# type() = Checks the data type of a value.

# + = Addition
# - = Subtraction
# * = Multiplication
# / = Division


# ==================================================
# Extra Practice — Float Conversion
# ==================================================

number = "25.75"

converted_number = float(number)

print("Original value:", number)
print("Converted value:", converted_number)
print("Converted data type:", type(converted_number))

# Output:
# Original value: 25.75
# Converted value: 25.75
# Converted data type: <class 'float'>
