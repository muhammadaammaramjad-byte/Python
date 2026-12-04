# ============================================================
# TASK 06: Purchase Discount Calculator
# Topic: Nested Conditions
# ============================================================

# Ask the user for:
# - Purchase amount
# - Membership status (True/False)
#
# If purchase amount >= 5000:
#     Check membership status.
#     If member:
#         Give 20% discount.
#     Otherwise:
#         Give 10% discount.
# Otherwise:
#     Give no discount.
#
# Calculate and print the final purchase amount.


# Step 1: Get user input.
purchase_amount = float(input("Enter the purchase amount: "))

membership_status = (
    input("Are you a member? (True/False): ").strip().lower() == "true"
)


# Step 2: Check purchase amount and membership status.
if purchase_amount >= 5000:
    if membership_status:
        discount_rate = 0.20
        print("Membership discount: 20%")
    else:
        discount_rate = 0.10
        print("Regular discount: 10%")
else:
    discount_rate = 0.0
    print("No discount available.")


# Step 3: Calculate the discount and final amount.
discount_amount = purchase_amount * discount_rate
final_amount = purchase_amount - discount_amount


# Step 4: Display the results.
print(f"Purchase amount: {purchase_amount:.2f}")
print(f"Discount amount: {discount_amount:.2f}")
print(f"Final purchase amount: {final_amount:.2f}")


# ============================================================
# EXPECTED OUTPUT 1: Member + Purchase >= 5000
# ============================================================

# Enter the purchase amount: 50000
# Are you a member? (True/False): True
# Membership discount: 20%
# Purchase amount: 50000.00
# Discount amount: 10000.00
# Final purchase amount: 40000.00


# ============================================================
# EXPECTED OUTPUT 2: Non-member + Purchase >= 5000
# ============================================================

# Enter the purchase amount: 50000
# Are you a member? (True/False): False
# Regular discount: 10%
# Purchase amount: 50000.00
# Discount amount: 5000.00
# Final purchase amount: 45000.00


# ============================================================
# EXPECTED OUTPUT 3: Purchase < 5000
# ============================================================

# Enter the purchase amount: 3000
# Are you a member? (True/False): True
# No discount available.
# Purchase amount: 3000.00
# Discount amount: 0.00
# Final purchase amount: 3000.00