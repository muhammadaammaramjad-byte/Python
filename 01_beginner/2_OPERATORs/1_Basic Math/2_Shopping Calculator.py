
# ==========================================
# PRODUCT PRICE CALCULATOR
# ==========================================

# Ask the user for product information.

product_name = input("Enter product name: ")

price = float(input("Enter product price: "))

quantity = int(input("Enter product quantity: "))


# Calculate the total price.

total_price = price * quantity


# Display a formatted receipt.

print("\n========== RECEIPT ==========")

print(f"Product Name : {product_name}")
print(f"Product Price: Rs. {price:.2f}")
print(f"Quantity     : {quantity}")
print("-----------------------------")
print(f"Total Price  : Rs. {total_price:.2f}")

print("=============================")
print("Thank you for shopping!")
