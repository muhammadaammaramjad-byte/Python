# ============================================================
# TASK: SHOPPING BUDGET CHECKER
# Topic: while True + if-elif-else + break + accumulator
# ============================================================


# ============================================================
# 1. INITIAL VALUES
# ============================================================

budget = 5000
total_spent = 0


# ============================================================
# 2. START SHOPPING LOOP
# ============================================================

while True:

    # ASK FOR PRODUCT PRICE
    user = int(input("Enter a product price: "))


    # CHECK WHETHER THE PRODUCT FITS THE REMAINING BUDGET

    if user == 0:

        print("Shopping completed. Thank you!")
        break

    elif user < 0:

        print("Invalid product price. Try again!")

    elif total_spent + user <= budget:

        # ADD ACTUAL PRODUCT PRICE
        total_spent += user

        print("Product added successfully!")

        # DISPLAY REMAINING BUDGET
        print("Total spent:", total_spent)
        print("Remaining budget:", budget - total_spent)

    else:

        print("Sorry! Your budget is insufficient.")
        print("Remaining budget:", budget - total_spent)


# ============================================================
# 3. FINAL OUTPUT
# ============================================================

print("Final total:", total_spent)
print("Money remaining:", budget - total_spent)


# ============================================================
# 4. EXAMPLE OUTPUT
# ============================================================

# Enter a product price: 1000
# Product added successfully!
# Total spent: 1000
# Remaining budget: 4000
#
# Enter a product price: 1500
# Product added successfully!
# Total spent: 2500
# Remaining budget: 2500
#
# Enter a product price: 2000
# Product added successfully!
# Total spent: 4500
# Remaining budget: 500
#
# Enter a product price: 1000
# Sorry! Your budget is insufficient.
# Remaining budget: 500
#
# Enter a product price: 500
# Product added successfully!
# Total spent: 5000
# Remaining budget: 0
#
# Enter a product price: 0
# Shopping completed. Thank you!
#
# Final total: 5000
# Money remaining: 0


# ============================================================
# 5. UNDERSTANDING: HOW DOES THIS CODE WORK?
# ============================================================


# STEP 1: INITIALIZATION

budget = 5000
total_spent = 0

# budget = Maximum money available.
# total_spent = Money already spent.


# STEP 2: WHILE TRUE

while True:

# Keeps asking for product prices.
# Continues until break executes.


# STEP 3: USER INPUT

user = int(input("Enter a product price: "))

# Example:
# User enters 1000.
# user = 1000


# STEP 4: CHECK EXIT CONDITION

if user == 0:

# If the user enters 0:
# Stop shopping using break.


# STEP 5: CHECK NEGATIVE PRICE

elif user < 0:

# Negative prices are invalid.
# Do not add them to total_spent.


# STEP 6: CHECK AVAILABLE BUDGET

elif total_spent + user <= budget:

# Example:
#
# total_spent = 3000
# user = 1500
# budget = 5000
#
# 3000 + 1500 <= 5000
# 4500 <= 5000
# TRUE
#
# Product can be purchased.


# STEP 7: ACCUMULATOR

total_spent += user

# Same as:
total_spent = total_spent + user

# Example:
#
# Initially: 0
# First purchase: 1000
# Second purchase: 1500
# Third purchase: 2000
#
# Total = 4500


# STEP 8: REMAINING BUDGET

remaining = budget - total_spent

# Example:
#
# 5000 - 4500 = 500
#
# Remaining budget = 500


# ============================================================
# 6. MISTAKES SECTION: YOUR ORIGINAL CODE
# ============================================================


# MISTAKE 1: ADDING BUDGET INSTEAD OF PRODUCT PRICE
#
# Your code:
#
# total_spent += budget
#
# Problem:
# You add 5000 every time.
#
# Correct:
#
# total_spent += user
#
# Why?
# user contains the actual product price.


# MISTAKE 2: COMPARING PRICE DIRECTLY WITH BUDGET
#
# Your code:
#
# elif user < budget:
#     print("Please buy another product.")
#
# Problem:
# This only checks the current product price.
# It ignores money already spent.
#
# Example:
#
# budget = 5000
# total_spent = 4000
# user = 2000
#
# 2000 < 5000 = TRUE
#
# But 4000 + 2000 = 6000.
# This purchase exceeds the budget!
#
# Correct:
#
# elif total_spent + user <= budget:


# MISTAKE 3: REDUNDANT CONDITION
#
# Your code:
#
# elif user != budget:
#     print("Try again")
#
# Problem:
# Previous conditions already cover:
# user < budget
# user > budget
# user == budget
#
# Therefore, this condition is unnecessary.


# MISTAKE 4: UNREACHABLE ELSE
#
# Your code:
#
# if user == budget:
#     ...
# elif user < budget:
#     ...
# elif user > budget:
#     ...
# elif user != budget:
#     ...
# else:
#     print("error")
#
# Problem:
# The first three conditions already cover every
# possible integer value.
# The later elif and else cannot execute.


# MISTAKE 5: NO EXIT CONDITION FOR SHOPPING
#
# Your original program only stops when:
#
# user == budget
#
# Problem:
# You cannot independently finish shopping.
#
# Better:
#
# if user == 0:
#     print("Shopping completed.")
#     break
#
# Zero is used as the exit command.


# ============================================================
# 7. BEST WAY ADVICE
# ============================================================

# Understand these important concepts:
#
# budget        = Maximum available money.
# user          = Current product price.
# total_spent   = Accumulated purchase amount.
# remaining     = Budget - total_spent.
#
#
# IMPORTANT OPERATORS:
#
# ==   Equal to
# <    Less than
# >    Greater than
# <=   Less than or equal to
# +=   Add and update
#
#
# SHOPPING LOGIC:
#
# Start
#   |
#   v
# Enter product price
#   |
#   v
# Is price 0?
#   |
#   +--- YES ---> Stop shopping
#   |
#   NO
#   |
#   v
# Is price negative?
#   |
#   +--- YES ---> Invalid price
#   |
#   NO
#   |
#   v
# Does purchase fit budget?
#   |
#   +--- YES ---> Add to total_spent
#   |                 |
#   |                 v
#   |            Update balance
#   |
#   +--- NO ----> Reject purchase
#   |
#   v
# Repeat


# ============================================================
# 8. ONLY ONE PRACTICE TASK
# ============================================================

# TASK: DAILY EXPENSE TRACKER
#
# Topic: while True + accumulator + condition + break
#
# Starting values:
#
# daily_budget = 2000
# total_expenses = 0
#
# Requirements:
#
# 1. Ask the user to enter an expense amount.
# 2. Enter 0 to finish.
# 3. Reject negative expense amounts.
# 4. Add valid expenses to total_expenses.
# 5. Do not allow expenses to exceed daily_budget.
# 6. Display the remaining budget after each valid expense.
# 7. When the user enters 0, print:
#       "Day completed!"
#       "Total expenses: ..."
#       "Remaining budget: ..."
#
# Expected output:
#
# Enter expense: 500
# Expense added!
# Remaining budget: 1500
#
# Enter expense: 700
# Expense added!
# Remaining budget: 800
#
# Enter expense: 1000
# Budget exceeded!
# Remaining budget: 800
#
# Enter expense: 300
# Expense added!
# Remaining budget: 500
#
# Enter expense: 0
# Day completed!
# Total expenses: 1500
# Remaining budget: 500
#
# Write the complete code yourself.
# ============================================================

# TASK: DAILY EXPENSE TRACKER

daily_budget = 2000
total_expenses = 0

while True:
    user = int(input("Enter expense: "))

    if user == 0:
        print("Day completed!")
        break

    elif user < 0:
        print("Invalid expense! Negative amounts are not accepted.")

    elif total_expenses + user <= daily_budget:
        total_expenses += user
        print("Expense added!")
        print(f"Remaining budget: {daily_budget - total_expenses}")

    else:
        print("Budget exceeded!")
        print(f"Remaining budget: {daily_budget - total_expenses}")

print(f"Total expenses: {total_expenses}")
print(f"Remaining budget: {daily_budget - total_expenses}")
