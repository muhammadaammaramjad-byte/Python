
# ============================================================
# TASK 16: DAILY SALES REPORT
# Topic: enumerate() + if + counting
# ============================================================

# 1. DATA
sales = [1200, 800, 1500, 2000, 900, 1800, 700]

# 2. INITIALIZE COUNTER
count = 0

# 3. LOOP THROUGH SALES
# enumerate(start=1) starts day numbering from 1.
for day, sale in enumerate(sales, start=1):

    # Display each day's sales.
    print(f"Day {day}: {sale}")

    # Check whether sales are greater than 1000.
    if sale > 1000:

        # Increase the number of qualifying days by 1.
        count += 1

# 4. FINAL REPORT
# Print the count AFTER the loop.
print(f"Days above 1000: {count}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Day 1: 1200
# Day 2: 800
# Day 3: 1500
# Day 4: 2000
# Day 5: 900
# Day 6: 1800
# Day 7: 700
# Days above 1000: 4


# ============================================================
# 5. MISTAKES EXPLAINED
# ============================================================

# MISTAKE 1:
# sale += 1
#
# Problem:
# You are unnecessarily increasing the sale amount.
#
# Example:
# sale = 1200
# sale += 1
# Result: 1201
#
# Correction:
# Don't modify sale.
# Use the original value directly.


# MISTAKE 2:
# count += sale
#
# Problem:
# You want to count DAYS, not add SALES AMOUNTS.
#
# Your result:
# 1201 + 1501 + 2001 + 1801 = 6504
#
# Correction:
# count += 1
#
# Each qualifying day increases the counter by exactly one.


# MISTAKE 3:
# print(f"total_sale_above: {count}")
# inside the if statement.
#
# Problem:
# It prints the intermediate count every time
# a qualifying day is found.
#
# Correction:
# Print the final count after the loop.


# MISTAKE 4:
# total_sale = 0
#
# Problem:
# You created this variable but never used it.
#
# Correction:
# Remove it if you only need to count days.
# If you want the total sales amount, use:
#
# total_sale += sale


# MISTAKE 5:
# for index, sale in enume
#
# Problem:
# enumerate() is incomplete.
#
# Correction:
# for index, sale in enumerate(sales, start=1):


# ============================================================
# 6. BEST WAY ADVICE
# ============================================================

# Remember these three patterns:

# A. COUNTING
count = 0
if sale > 1000:
    count += 1

# B. SUMMING
total = 0
total += sale

# C. NUMBERING
for day, sale in enumerate(sales, start=1):
    print(day, sale)

# IMPORTANT:
#
# count += 1  -> Counts qualifying items.
# total += sale -> Adds numerical values.
# enumerate() -> Gives an index and an item.
#
# Keep counting, summing, and numbering separate.


# ============================================================
# 7. NEW PRACTICE TASK
# ============================================================

# TASK 17: STUDENT MARKS REPORT
#
# Topic: enumerate() + if-else + counting
#
# Set:
#
# marks = [85, 42, 76, 30, 91, 55, 68]
#
# Requirements:
#
# 1. Use enumerate() starting from 1.
# 2. Print each student number with their marks.
# 3. If marks >= 50, print "Pass".
# 4. Otherwise, print "Fail".
# 5. Count the total number of passing students.
# 6. Print the final passing count AFTER the loop.
#
# Expected output:
#
# Student 1: 85 - Pass
# Student 2: 42 - Fail
# Student 3: 76 - Pass
# Student 4: 30 - Fail
# Student 5: 91 - Pass
# Student 6: 55 - Pass
# Student 7: 68 - Pass
# Total passing students: 5
#
# YOUR CHALLENGE:
# Write the code yourself.
# Don't look at the solution first.

# ============================================================

# TASK 17: STUDENT MARKS REPORT

marks = [85, 42, 76, 30, 91, 55, 68]

count = 0

for index, mark in enumerate(marks, start=1):

    if mark >= 50:
        count += 1
        status = "Pass"
    else:
        status = "Fail"

    print(f"Student {index}: {mark} - {status}")

print("Total passing students:", count)
# ============================================================

# Student 1: 85 - Pass
# Student 2: 42 - Fail
# Student 3: 76 - Pass
# Student 4: 30 - Fail
# Student 5: 91 - Pass
# Student 6: 55 - Pass
# Student 7: 68 - Pass
# Total passing students: 5