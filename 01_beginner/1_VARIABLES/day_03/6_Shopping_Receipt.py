
# ==================================================
# Task 11 — Shopping Receipt
# ==================================================

# 1. Product information

product = "Laptop"
price = 85000.50
quantity = 2
discount_rate = 10  # 10% discount


# ==================================================
# 2. Calculate the shopping total
# ==================================================

subtotal = price * quantity

discount = subtotal * (discount_rate / 100)

final_amount = subtotal - discount


# ==================================================
# 3. Display the shopping receipt
# ==================================================

print("\n====================================")
print("           SHOPPING RECEIPT")
print("====================================")

print(f"Product:       {product}")
print(f"Price:         ${price:.2f}")
print(f"Quantity:      {quantity}")
print("------------------------------------")

print(f"Subtotal:      ${subtotal:.2f}")
print(f"Discount:      {discount_rate}%")
print(f"Discount Amt:  ${discount:.2f}")

print("------------------------------------")
print(f"Final Amount:  ${final_amount:.2f}")

print("====================================")
print("       Thank you for shopping!")
print("====================================")


# ==================================================
# 4. Example Output
# ==================================================

# ====================================
#            SHOPPING RECEIPT
# ====================================
# Product:       Laptop
# Price:         $85000.50
# Quantity:      2
# ------------------------------------
# Subtotal:      $170001.00
# Discount:      10%
# Discount Amt:  $17000.10
# ------------------------------------
# Final Amount:  $153000.90
# ====================================
#        Thank you for shopping!
# ====================================


# ==================================================
# 5. Important Concepts
# ==================================================

# Variables store information.
# Example: product = "Laptop"

# * = Multiplication
# / = Division
# - = Subtraction

# Discount calculation:
# Subtotal * (Discount rate / 100)

# Final amount:
# Subtotal - Discount

# f-string:
# print(f"Product: {product}")

# :.2f:
# Displays exactly two decimal places.

# ==================================================
# Task Complete
# ==================================================
