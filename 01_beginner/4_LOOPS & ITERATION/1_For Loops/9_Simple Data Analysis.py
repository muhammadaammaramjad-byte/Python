
# ==================================================
# TASK 11: SIMPLE DATA ANALYSIS
# Topic: Loop + sum + average + comparison
# ==================================================


# 1. ORIGINAL CODE

sales = [1200, 1500, 900, 2000, 1800]

total = 0
high = []
days = 0

for sale in sales:
    total += sale

if sale > high:
    high = sale

if sale > 1500:
    days += 1

avg = total / len(sales)

print(total)
print(high)
print(days)
print(avg)


# ==================================================
# 2. MISTAKES SECTION
# ==================================================

# Mistake 1: Initializing high as an empty list.
#
# Incorrect:
# high = []
#
# Problem:
# You want to find the highest sales VALUE,
# not create a list.
#
# Correction:
# high = sales[0]
#
# Explanation:
# Start with the first sales value as the
# initial highest value.


# Mistake 2: Comparing an integer with a list.
#
# Incorrect:
# if sale > high:
#
# Error:
# TypeError: '>' not supported between
# instances of 'int' and 'list'
#
# Problem:
# sale is an integer.
# high was initialized as a list.
#
# Correction:
# Initialize high as an integer.


# Mistake 3: Highest sales comparison outside the loop.
#
# Incorrect:
# for sale in sales:
#     total += sale
#
# if sale > high:
#     high = sale
#
# Problem:
# The comparison happens only once,
# after the loop finishes.
#
# Correction:
# Put the comparison inside the loop.


# Mistake 4: Counting days outside the loop.
#
# Incorrect:
# if sale > 1500:
#     days += 1
#
# Problem:
# Only the last sale is checked.
#
# Correction:
# Put the condition inside the loop.


# Mistake 5: Using the wrong variable for the result.
#
# Original:
# print(high)
#
# Problem:
# high remains an empty list.
#
# Correction:
# Update high whenever a bigger sale is found.


# ==================================================
# 3. POLISHED VERSION (BEST)
# ==================================================

sales = [1200, 1500, 900, 2000, 1800]

total = 0
highest = sales[0]
days_above_1500 = 0

for sale in sales:

    # 1. Calculate total sales.
    total += sale

    # 2. Find the highest sales value.
    if sale > highest:
        highest = sale

    # 3. Count days with sales above 1500.
    if sale > 1500:
        days_above_1500 += 1

# 4. Calculate average sales.
average = total / len(sales)

# Print all results.
print(f"Total sales: {total}")
print(f"Average sales: {average}")
print(f"Highest sales: {highest}")
print(f"Days above 1500: {days_above_1500}")


# ==================================================
# 4. EXPECTED OUTPUT
# ==================================================

# Total sales: 7400
# Average sales: 1480.0
# Highest sales: 2000
# Days above 1500: 2


# ==================================================
# 5. UNDERSTANDING THE CODE
# ==================================================

# total = 0
# Starts the total sales counter at zero.
#
# highest = sales[0]
# Uses the first sales value as the initial highest.
#
# days_above_1500 = 0
# Starts the passing condition counter at zero.
#
# for sale in sales:
# Visits every sales value one by one.
#
# total += sale
# Adds the current sale to the total.
#
# if sale > highest:
# Checks whether the current sale is higher.
#
# highest = sale
# Updates the highest value.
#
# if sale > 1500:
# Checks whether sales exceed 1500.
#
# days_above_1500 += 1
# Counts the qualifying day.
#
# len(sales)
# Returns the number of sales records.
#
# average = total / len(sales)
# Calculates average sales.


# ==================================================
# 6. STEP-BY-STEP LOOP ANALYSIS
# ==================================================

# Sales: 1200, 1500, 900, 2000, 1800
#
# Sale     Total     Highest     Above 1500?
# ------------------------------------------------
# 1200     1200      1200        No
# 1500     2700      1500        No
# 900      3600      1500        No
# 2000     5600      2000        Yes
# 1800     7400      2000        Yes
#
# Final results:
# Total = 7400
# Highest = 2000
# Days above 1500 = 2
# Average = 1480.0


# ==================================================
# 7. IMPORTANT CONCEPTS
# ==================================================

# total += sale
# Accumulation: Adds values together.
#
# highest = sales[0]
# Initialization: Sets the starting maximum.
#
# if sale > highest
# Comparison: Checks for a new maximum.
#
# days_above_1500 += 1
# Counting: Counts matching conditions.
#
# len(sales)
# Gets the number of elements.
#
# average
# Calculates the arithmetic mean.


# ==================================================
# 8. BEST WAY ADVICE
# ==================================================

# 1. Use 0 when initializing a sum.
# 2. Use the first list item when finding a maximum.
# 3. Put comparisons inside the loop.
# 4. Put counting conditions inside the loop.
# 5. Calculate the average after the loop.
# 6. Use descriptive variable names.
# 7. Avoid hardcoding the number of list items.
# 8. Keep calculations and printing separate.


# ==================================================
# 9. FINAL CHALLENGE
# ==================================================

# Task 12: Low Sales Analysis
#
# Set:
# sales = [1200, 1500, 900, 2000, 1800]
#
# Requirements:
#
# 1. Calculate total sales.
# 2. Calculate average sales.
# 3. Find the lowest sales value.
# 4. Count days with sales below 1500.
#
# Expected Output:
#
# Total sales: 7400
# Average sales: 1480.0
# Lowest sales: 900
# Days below 1500: 2
#
# Rules:
# - Use a for loop.
# - Use if conditions.
# - Use a counter.
# - Do not use min(), max(), or sum().
# ==================================================
# Task 12: Low Sales Analysis

sales = [1200, 1500, 900, 2000, 1800]

total = 0
low = sales[0]
high = sales[0]

days_low = 0
days_high = 0

for sale in sales:
    # Calculate total
    total += sale

    # Find highest sales
    if sale > high:
        high = sale

    # Find lowest sales
    if sale < low:
        low = sale

    # Count days below 1500
    if sale < 1500:
        days_low += 1

    # Count days above 1500
    if sale > 1500:
        days_high += 1

# Calculate average
avg = total / len(sales)

# Print results
print("Total sales:", total)
print("Highest sales:", high)
print("Lowest sales:", low)
print("Days below 1500:", days_low)
print("Days above 1500:", days_high)
print("Average sales:", avg)
# ==================================================
# Total sales: 7400
# Highest sales: 2000
# Lowest sales: 900
# Days below 1500: 2
# Days above 1500: 2
# Average sales: 1480.0

# ==================================================
# 1. Initialize
total = 0
count = 0

# 2. Loop
for item in data:

    # 3. Accumulate
    total += item

    # 4. Compare
    if item > 100:
        count += 1

# 5. Calculate
average = total / len(data)

# 6. Print
print(total)
print(count)
print(average)