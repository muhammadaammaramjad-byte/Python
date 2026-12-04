
# ==================================================
# Task 5 — Shopping Calculator
# ==================================================

# Original data
product_name = "Laptop"
price = "85000.50"
quantity = "2"
discount = "5000"


# ==================================================
# 1. Convert price into float
# ==================================================

price = float(price)

print("Price:", price)
print("Price data type:", type(price))

# Output:
# Price: 85000.5
# Price data type: <class 'float'>


# ==================================================
# 2. Convert quantity into integer
# ==================================================

quantity = int(quantity)

print("Quantity:", quantity)
print("Quantity data type:", type(quantity))

# Output:
# Quantity: 2
# Quantity data type: <class 'int'>


# ==================================================
# 3. Convert discount into float
# ==================================================

discount = float(discount)

print("Discount:", discount)
print("Discount data type:", type(discount))

# Output:
# Discount: 5000.0
# Discount data type: <class 'float'>


# ==================================================
# 4. Calculate total price
# ==================================================

total_price = price * quantity

print("Total price:", total_price)

# Output:
# Total price: 170001.0

# Explanation:
# Price × Quantity
# 85000.50 × 2 = 170001.00


# ==================================================
# 5. Subtract the discount
# ==================================================

final_amount = total_price - discount

print("Final amount:", final_amount)

# Output:
# Final amount: 165001.0

# Explanation:
# Total price - Discount
# 170001.00 - 5000.00 = 165001.00


# ==================================================
# 6. Convert the final amount into a string
# ==================================================

final_amount_text = str(final_amount)

print("Final amount as string:", final_amount_text)
print("Data type:", type(final_amount_text))

# Output:
# Final amount as string: 165001.0
# Data type: <class 'str'>

# Explanation:
# str() creates a string version of the value.
# It does NOT change the original final_amount variable.


# ==================================================
# 7. Print a complete shopping receipt
# ==================================================

print("\n========== SHOPPING RECEIPT ==========")

print(f"Product: {product_name}")
print(f"Price: ${price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total: ${total_price:.2f}")
print(f"Discount: ${discount:.2f}")
print("--------------------------------------")
print(f"Final Amount: ${final_amount:.2f}")

print("======================================")

# Output:
# ========== SHOPPING RECEIPT ==========
# Product: Laptop
# Price: $85000.50
# Quantity: 2
# Total: $170001.00
# Discount: $5000.00
# --------------------------------------
# Final Amount: $165001.00
# ======================================


# ==================================================
# 8. Check whether the final amount is greater than zero
# ==================================================

if final_amount > 0:
    print("The final amount is greater than zero.")
else:
    print("The final amount is zero or negative.")

# Output:
# The final amount is greater than zero.


# ==================================================
# Important Concepts
# ==================================================

# float() = Converts a compatible value into a decimal number.
# int()   = Converts a compatible value into an integer.
# str()   = Converts a value into a string.
# type()  = Checks the data type.
# bool()  = Converts a value into True or False.

# * = Multiplication
# - = Subtraction
# > = Greater than

# f-string = Inserts variable values into a string.
# Example:
# print(f"Product: {product_name}")

# :.2f = Displays a number with exactly 2 decimal places.
# Example:
# print(f"Price: ${price:.2f}")


# ==================================================
# Task Complete
# ==================================================
