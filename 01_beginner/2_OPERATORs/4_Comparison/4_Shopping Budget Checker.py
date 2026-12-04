# Ask the user for:
# Available budget
# Product price
budget = float(input("Enter your available budget: "))
product_price = float(input("Enter the product price: "))

# Compare budget with product price
print("\n========== Shopping Budget Analysis ==========")
print(f"Budget is equal to product price: {budget == product_price}")
print(f"Budget is greater than product price: {budget > product_price}")
print(f"Budget is less than product price: {budget < product_price}")

# Check if the user can afford the product
if budget >= product_price:
    print(f"\nYou can afford the product! Your remaining budget is ${budget - product_price:.2f}.")
else:
    print(f"\nSorry, you cannot afford the product. You are short by ${product_price - budget:.2f}.")

print("=============================================")