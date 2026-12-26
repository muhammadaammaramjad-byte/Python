# ============================================================
# TASK 4: CONVERT PRICES TO DOLLARS
# Topic: List Comprehension + Mathematical Calculation
# ============================================================

# GIVEN DATA
prices_pkr = [280, 560, 840, 1120]

# Exchange rate
usd_rate = 280

# ------------------------------------------------------------
# METHOD 1: LIST COMPREHENSION (RECOMMENDED)
# ------------------------------------------------------------

dollar_prices = [
    price / usd_rate
    for price in prices_pkr
]

print(dollar_prices)

# OUTPUT:
# [1.0, 2.0, 3.0, 4.0]


# ------------------------------------------------------------
# METHOD 2: NORMAL FOR LOOP
# ------------------------------------------------------------

dollar_prices = []

for price in prices_pkr:

    # Convert PKR into USD.
    dollar = price / usd_rate

    # Store the converted value.
    dollar_prices.append(dollar)

print(dollar_prices)

# OUTPUT:
# [1.0, 2.0, 3.0, 4.0]


# ------------------------------------------------------------
# METHOD 3: ROUND THE RESULTS
# ------------------------------------------------------------

dollar_prices = [
    round(price / usd_rate, 2)
    for price in prices_pkr
]

print(dollar_prices)

# OUTPUT:
# [1.0, 2.0, 3.0, 4.0]


# ============================================================
# UNDERSTANDING THE CALCULATION
# ============================================================

# 280 / 280 = 1.0 USD
# 560 / 280 = 2.0 USD
# 840 / 280 = 3.0 USD
# 1120 / 280 = 4.0 USD


# ============================================================
# YOUR MISTAKES: EXPLANATION AND CORRECTION
# ============================================================

# MISTAKE 1:
# count = 0 num = [...]
#
# PROBLEM:
# You wrote two assignments on the same line
# without separating them.
#
# CORRECT:
# count = 0
# num = []


# MISTAKE 2:
# [usd for x in usd ...]
#
# PROBLEM:
# usd = 280 is an integer, not an iterable list.
#
# CORRECT:
# [price / usd_rate for price in prices_pkr]


# MISTAKE 3:
# count += 1
#
# PROBLEM:
# This is an assignment statement.
# It cannot be used directly inside a list comprehension.
#
# ALSO:
# Counting is unnecessary for this task.


# MISTAKE 4:
# if usd == usd
#
# PROBLEM:
# You are comparing the same variable with itself.
# This condition is always True.
#
# CORRECT:
# No condition is needed for this conversion.


# ============================================================
# MINI HINTS
# ============================================================

# Division:
# 560 / 280 = 2.0

# List comprehension:
# [expression for item in iterable]

# Mathematical transformation:
# [price / usd_rate for price in prices_pkr]

# Rounding:
# round(2.567, 2)  # 2.57

# Important distinction:
# /  -> normal division, returns a float
# // -> floor division, returns an integer when both inputs
#       are integers


# ============================================================
# BEST WAY ADVICE
# ============================================================

# When solving a conversion problem:
#
# 1. Identify the original values.
# 2. Identify the conversion rate.
# 3. Identify the mathematical operation.
# 4. Apply the operation to every item.
# 5. Store the results in a new list.
#
# Formula:
# Converted value = Original value / Exchange rate

# ========================================================
prices_pkr = [500, 1000, 1500, 2000, 2500]

# Exchange rates:
# 1 USD = 280 PKR
# 1 EUR = 300 PKR

# REQUIREMENTS:
#
# 1. Create usd_prices using list comprehension.
# 2. Create eur_prices using list comprehension.
# 3. Round both results to 2 decimal places.
# 4. Create expensive_prices containing only PKR prices >= 1500.
# 5. Print all three lists.

# EXPECTED OUTPUT:
#
# USD prices: [1.79, 3.57, 5.36, 7.14, 8.93]
# EUR prices: [1.67, 3.33, 5.0, 6.67, 8.33]
# Expensive prices: [1500, 2000, 2500]


# ============================================================
# CURRENCY CONVERSION USING LIST COMPREHENSION
# Topics: List comprehension + round() + filtering
# ============================================================

# 1. Original prices in PKR
prices_pkr = [500, 1000, 1500, 2000, 2500]

# 2. Exchange rates
USD = 280
EUR = 300

# 3. Convert PKR to USD and round to 2 decimal places
usd_prices = [round(price / USD, 2) for price in prices_pkr]

# 4. Convert PKR to EUR and round to 2 decimal places
eur_prices = [round(price / EUR, 2) for price in prices_pkr]

# 5. Filter expensive prices (PKR >= 1500)
expensive_prices = [price for price in prices_pkr if price >= 1500]

# 6. Display results
print("USD prices:", usd_prices)
print("EUR prices:", eur_prices)
print("Expensive prices:", expensive_prices)
