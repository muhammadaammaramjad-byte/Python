
# ============================================================
# TASK 1: SALES TOTAL AND AVERAGE
# Topic: Accumulator + for loop + average
# ============================================================

# 1. DATA
sales = [1200, 1500, 900, 2000, 1800]

# 2. INITIALIZE ACCUMULATOR
total = 0

# 3. CALCULATE TOTAL SALES
for sale in sales:
    total += sale

# 4. CALCULATE AVERAGE SALES
average = total / len(sales)

# 5. DISPLAY RESULTS
print("Total sales:", total)
print("Average sales:", average)


# Total sales: 7400
# Average sales: 1480.0