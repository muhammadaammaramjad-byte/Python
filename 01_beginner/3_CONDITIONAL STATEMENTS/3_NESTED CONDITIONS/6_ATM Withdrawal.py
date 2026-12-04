# ============================================================
# TASK 09: ATM Withdrawal
# Topic: Nested Conditions
# ============================================================

# Set the initial account balance.
balance = 10000

# Ask the user for the withdrawal amount.
withdrawal_amount = float(
    input("Enter the amount you want to withdraw: ")
)

# First check whether the withdrawal amount is greater than 0.
# If True, check whether the amount is within the available balance.
#
# If both conditions are True:
#     Deduct the withdrawal amount from the balance.
#     Print the remaining balance.
# Otherwise:
#     Print "Insufficient balance."
# If the withdrawal amount is not positive:
#     Print "Invalid withdrawal amount."

if withdrawal_amount > 0:
    if withdrawal_amount <= balance:
        balance = balance - withdrawal_amount

        print("Withdrawal successful.")
        print(f"Remaining balance: {balance:.2f}")
    else:
        print("Insufficient balance.")
else:
    print("Invalid withdrawal amount.")


# ============================================================
# EXPECTED OUTPUT 1: Successful Withdrawal
# ============================================================

# Enter the amount you want to withdraw: 3000
# Withdrawal successful.
# Remaining balance: 7000.00


# ============================================================
# EXPECTED OUTPUT 2: Insufficient Balance
# ============================================================

# Enter the amount you want to withdraw: 10000000
# Insufficient balance.


# ============================================================
# EXPECTED OUTPUT 3: Invalid Withdrawal Amount (Zero)
# ============================================================

# Enter the amount you want to withdraw: 0
# Invalid withdrawal amount.


# ============================================================
# EXPECTED OUTPUT 4: Invalid Withdrawal Amount (Negative)
# ============================================================

# Enter the amount you want to withdraw: -500
# Invalid withdrawal amount.


# ============================================================
# IMPORTANT CONCEPTS
# ============================================================

# 1. Assignment
balance = 10000

# 2. Nested conditions
if withdrawal_amount > 0:
    if withdrawal_amount <= balance:
        print("Valid withdrawal.")

# 3. Update a variable
balance = balance - withdrawal_amount

# 4. Display the updated balance
print(f"Remaining balance: {balance:.2f}")