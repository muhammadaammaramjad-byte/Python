
# ============================================================
# TASK 15: Calculate Individual Prices
# Topic: zip() + multiplication
# ============================================================

# Set:
products = ["Pen", "Book", "Bag"]
prices = [20, 150, 1200]
quantities = [5, 2, 1]

# Goal:
# Use zip() to calculate each product's total cost.
#
# Formula:
# total_cost = price * quantity
#
# Expected output:
# Pen: 20 x 5 = 100
# Book: 150 x 2 = 300
# Bag: 1200 x 1 = 1200
# -------------------------
# Total bill: 1600


# ============================================================
# 1. WHAT YOU DID CORRECTLY
# ============================================================

# You correctly used zip() with three lists:
#
# for box1, box2, box3 in zip(products, prices, quantities):
#     print(box1, box2, box3)
#
# Output:
# Pen 20 5
# Book 150 2
# Bag 1200 1
#
# You successfully:
# 1. Paired three lists using zip().
# 2. Unpacked each pair of values into variables.
# 3. Printed the product, price, and quantity.
# 4. Used a counter to count the products.
# 5. Used a total variable to add prices.


# ============================================================
# 2. MISTAKES AND CORRECTIONS
# ============================================================

# MISTAKE 1: Unnecessary empty print() statements
#
# Your code:
# print(box1)
# print()
# print(box2)
# print()
# print(box3)
#
# Why improve it?
# print() without a value creates an empty line.
# You can display everything in one print().
#
# Better:
# print(box1, box2, box3)


# MISTAKE 2: Counting the same products twice
#
# You first ran:
# count = 0
# for box1, box2, box3 in zip(products, prices, quantities):
#     count += 1
#
# Then you ran another loop using the same count variable:
# count += 1
#
# Result:
# Total occurrences: 6
#
# Why?
# count was already 3 from the previous loop.
# The next loop added another 3.
#
# Correction:
# Reset the counter before starting again:
# count = 0
#
# Or use a new variable name.


# MISTAKE 3: Adding only prices instead of product costs
#
# Your code:
# total += box2
#
# This adds:
# 20 + 150 + 1200 = 1370
#
# But the task asks for:
# price * quantity
#
# Correct:
# total_cost = box2 * box3
# total += total_cost
#
# Calculation:
# Pen: 20 * 5 = 100
# Book: 150 * 2 = 300
# Bag: 1200 * 1 = 1200
#
# Total bill = 1600


# MISTAKE 4: Using len() on an integer
#
# Your code:
# avg = total / len(total)
#
# Error:
# TypeError: object of type 'int' has no len()
#
# Why?
# total is an integer.
# len() works with collections such as lists and strings.
#
# Incorrect:
# len(total)
# len(box2)
#
# Correct for average product cost:
# average = total / len(products)
#
# Because products is a list containing 3 products.
#
# Important:
# Put the average calculation after the loop,
# once the total has been calculated.


# MISTAKE 5: Invalid percentage syntax
#
# Your code:
# discount = 20%
#
# Error:
# SyntaxError: invalid syntax
#
# Why?
# Python does not write percentages this way.
#
# Correct:
# discount_rate = 0.20
#
# Or:
# discount_rate = 20 / 100
#
# To calculate a discount:
# discount_amount = price * discount_rate
#
# To calculate the price after discount:
# discounted_price = price - discount_amount


# MISTAKE 6: Treating an integer like a list
#
# Your code:
# high = box2[0]
#
# Why?
# box2 is an individual price, such as 20.
# It is an integer, not a list.
#
# Correct:
# high = prices[0]
#
# Initialize high before the loop, then compare
# each price with the current highest price.


# MISTAKE 7: Using variables before initializing them
#
# Your code:
# if box2 < low:
#     low = box2
#
# Why?
# low must have an initial value before comparison.
#
# Correct:
# low = prices[0]
#
# Similarly, initialize counters before the loop:
# box_above = 0
# box_below = 0
#
# You also used box_above and box_below without
# initializing them first.


# MISTAKE 8: Resetting counters inside the loop
#
# Your code:
# days_above = 0
# days_below = 0
#
# These were placed inside the loop.
#
# Why is that a problem?
# Every loop iteration resets the counters to zero.
#
# Correct:
# Initialize counters before the loop:
# days_above = 0
# days_below = 0
#
# Then increase them inside the loop when needed.


# ============================================================
# 3. POLISHED SOLUTION — BEST VERSION
# ============================================================

products = ["Pen", "Book", "Bag"]
prices = [20, 150, 1200]
quantities = [5, 2, 1]

total_bill = 0
total_products = 0

for product, price, quantity in zip(products, prices, quantities):

    total_cost = price * quantity

    print(f"{product}: {price} x {quantity} = {total_cost}")

    total_bill += total_cost
    total_products += 1

print("-------------------------")
print(f"Total products: {total_products}")
print(f"Total bill: {total_bill}")


# ============================================================
# 4. EXPECTED OUTPUT
# ============================================================

# Pen: 20 x 5 = 100
# Book: 150 x 2 = 300
# Bag: 1200 x 1 = 1200
# -------------------------
# Total products: 3
# Total bill: 1600


# ============================================================
# 5. UNDERSTANDING THE CODE
# ============================================================

# zip(products, prices, quantities)
# Pairs corresponding items from all three lists.
#
# product = current product name
# price = current product price
# quantity = number of units
#
# total_cost = price * quantity
# Calculates the cost for one product.
#
# total_bill += total_cost
# Adds each product's cost to the final bill.
#
# total_products += 1
# Counts how many products are processed.


# ============================================================
# 6. STEP-BY-STEP EXECUTION
# ============================================================

# First iteration:
# product = "Pen"
# price = 20
# quantity = 5
# total_cost = 20 * 5 = 100
# total_bill = 100
# total_products = 1
#
# Second iteration:
# product = "Book"
# price = 150
# quantity = 2
# total_cost = 150 * 2 = 300
# total_bill = 400
# total_products = 2
#
# Third iteration:
# product = "Bag"
# price = 1200
# quantity = 1
# total_cost = 1200
# total_bill = 1600
# total_products = 3


# ============================================================
# 7. OPTIONAL: CALCULATE AVERAGE PRODUCT COST
# ============================================================

# Add this after the loop:

average_cost = total_bill / total_products

print(f"Average product cost: {average_cost}")

# Expected:
# Average product cost: 533.3333333333334
#
# Note:
# This is the average cost per product type,
# not the average price per individual unit.


# ============================================================
# 8. OPTIONAL: FIND HIGHEST AND LOWEST PRICES
# ============================================================

highest_price = prices[0]
lowest_price = prices[0]

for price in prices:
    if price > highest_price:
        highest_price = price

    if price < lowest_price:
        lowest_price = price

print(f"Highest price: {highest_price}")
print(f"Lowest price: {lowest_price}")

# Expected:
# Highest price: 1200
# Lowest price: 20


# ============================================================
# 9. IMPORTANT CONCEPTS
# ============================================================

# zip()          -> Pairs corresponding list items.
# for loop       -> Repeats for each product.
# *              -> Multiplication.
# +=             -> Adds to an existing variable.
# len()          -> Gets the number of items in a collection.
# int            -> Whole number.
# float          -> Decimal number.
# if             -> Checks a condition.
# break          -> Stops a loop.


# ============================================================
# 10. BEST WAY ADVICE
# ============================================================

# 1. Give variables meaningful names.
#    Use product, price, quantity instead of box1, box2, box3.
#
# 2. Initialize totals and counters before the loop.
#
# 3. Calculate individual costs inside the loop.
#
# 4. Calculate final totals and averages after the loop.
#
# 5. Use len(products) when you need the number of
#    product entries in the list.
#
# 6. Keep separate variables for:
#    - total_bill
#    - total_products
#    - average_cost
#
# 7. Do not add prices directly when the task asks
#    for price multiplied by quantity.


# ============================================================
# 11. FINAL CHALLENGE — TASK 16
# ============================================================

# Task 16: Apply a Discount to Each Product
# Topic: zip() + multiplication + if-else
#
# Set:
#
# products = ["Pen", "Book", "Bag"]
# prices = [20, 150, 1200]
# quantities = [5, 2, 1]
#
# Rules:
# 1. Use zip() to process all three lists.
# 2. Calculate each product's total cost.
# 3. If the product's total cost is greater than 500,
#    apply a 10% discount.
# 4. Otherwise, do not apply a discount.
# 5. Calculate the final bill.
#
# Formula:
# total_cost = price * quantity
# discount = total_cost * 0.10
# final_cost = total_cost - discount
#
# Expected output:
#
# Pen: Original = 100, Discount = 0, Final = 100
# Book: Original = 300, Discount = 0, Final = 300
# Bag: Original = 1200, Discount = 120, Final = 1080
# -----------------------------------------------
# Final bill: 1480
#
# Rules:
# - Use a for loop.
# - Use zip().
# - Use if-else.
# - Use a total variable.
# - Do not use list comprehensions.
# ============================================================
products = ["Pen", "Book", "Bag"]
prices = [20, 150, 1200]
quantities = [5, 2, 1]

total_bill = 0

for product, price, quantity in zip(products, prices, quantities):

    total_cost = price * quantity

    if total_cost > 500:
        discount = total_cost * 0.10
        final_cost = total_cost - discount
    else:
        discount = 0
        final_cost = total_cost

    total_bill += final_cost

    print(f"{product}:")
    print(f"  Original cost: {total_cost}")
    print(f"  Discount: {discount}")
    print(f"  Final cost: {final_cost}")

print("Final bill:", total_bill)
# ============================================================
# Pen:
#   Original cost: 100
#   Discount: 0
#   Final cost: 100

# Book:
#   Original cost: 300
#   Discount: 0
#   Final cost: 300

# Bag:
#   Original cost: 1200
#   Discount: 120.0
#   Final cost: 1080.0

# Final bill: 1480.0