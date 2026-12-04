# ============================================================
# TASK 10: Online Shopping Checkout
# Topic: Nested vs Flatten
# ============================================================

# Ask the user:
# - Is the product available? (True/False)
# - Is payment successful? (True/False)
# - Is the delivery address provided? (True/False)

product_available = (
    input("Is the product available? (True/False): ").strip().lower() == "true"
)

payment_successful = (
    input("Is payment successful? (True/False): ").strip().lower() == "true"
)

delivery_address_provided = (
    input("Is the delivery address provided? (True/False): ").strip().lower() == "true"
)


# ============================================================
# VERSION 1: NESTED CONDITIONS
# ============================================================

# First check product availability.
# If available, check payment status.
# If payment is successful, check the delivery address.

if product_available:
    if payment_successful:
        if delivery_address_provided:
            print("Order confirmed.")
        else:
            print("Delivery address required.")
    else:
        print("Payment failed.")
else:
    print("Product unavailable.")


# ============================================================
# EXPECTED OUTPUT 1: Order Confirmed
# ============================================================

# Is the product available? (True/False): true
# Is payment successful? (True/False): true
# Is the delivery address provided? (True/False): true
# Order confirmed.


# ============================================================
# EXPECTED OUTPUT 2: Product Unavailable
# ============================================================

# Is the product available? (True/False): false
# Is payment successful? (True/False): true
# Is the delivery address provided? (True/False): true
# Product unavailable.


# ============================================================
# EXPECTED OUTPUT 3: Payment Failed
# ============================================================

# Is the product available? (True/False): true
# Is payment successful? (True/False): false
# Is the delivery address provided? (True/False): true
# Payment failed.


# ============================================================
# EXPECTED OUTPUT 4: Delivery Address Missing
# ============================================================

# Is the product available? (True/False): true
# Is payment successful? (True/False): true
# Is the delivery address provided? (True/False): false
# Delivery address required.


# ============================================================
# VERSION 2: FLATTENED CONDITIONS
# ============================================================

if (
    product_available
    and payment_successful
    and delivery_address_provided
):
    print("Order confirmed.")
else:
    print("Order cannot be confirmed.")


# ============================================================
# KEY CONCEPTS
# ============================================================

# 1. Convert string input into Boolean values.
status = input("Enter True or False: ").strip().lower() == "true"

# 2. Nested conditions:
# Check each condition separately.
if product_available:
    if payment_successful:
        if delivery_address_provided:
            print("Order confirmed.")

# 3. Flattened conditions:
# Check all conditions together using and.
if product_available and payment_successful and delivery_address_provided:
    print("Order confirmed.")