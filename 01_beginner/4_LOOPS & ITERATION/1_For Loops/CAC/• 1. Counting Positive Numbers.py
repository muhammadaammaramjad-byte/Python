
# ============================================================
# TASK: COUNT POSITIVE NUMBERS
# Topic: for loop + if + counting
# ============================================================

# 1. DATA
numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]

# 2. INITIALIZE COUNTER
positive_count = 0

# 3. LOOP THROUGH NUMBERS
for num in numbers:

    # 4. CHECK POSITIVE NUMBERS
    if num > 0:

        # 5. INCREASE COUNTER
        positive_count += 1

# 6. DISPLAY FINAL RESULT
print(f"Positive numbers: {positive_count}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Positive numbers: 6


# ============================================================
# 7. YOUR ORIGINAL CODE
# ============================================================

numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]

psn = 0

for num in numbers:
    if num > 0:
        psn += 1

print(psn)

# YOUR OUTPUT:
# 6

# RESULT:
# Your original logic is completely correct!


# ============================================================
# 8. MISTAKES / IMPROVEMENTS
# ============================================================

# No logical mistakes in your code.
# However, these improvements will make it cleaner.

# IMPROVEMENT 1: VARIABLE NAME

# Your variable:
psn = 0

# Better:
positive_count = 0

# Why?
# The name clearly explains what the variable counts.


# IMPROVEMENT 2: OUTPUT MESSAGE

# Your code:
print(psn)

# Better:
print(f"Positive numbers: {positive_count}")

# Why?
# A descriptive output is easier to understand.


# IMPROVEMENT 3: COUNTER

# Your code:
psn += 1

# This is CORRECT!
# Every positive number increases the counter by 1.


# ============================================================
# 9. STEP-BY-STEP EXECUTION
# ============================================================

# Number     Condition       Counter
# ----------------------------------
# 1          Positive        1
# -2         Negative        1
# 3          Positive        2
# -4         Negative        2
# 5          Positive        3
# 6          Positive        4
# -7         Negative        4
# -8         Negative        4
# 9          Positive        5
# 10         Positive        6
#
# Final positive count = 6


# ============================================================
# 10. BEST WAY ADVICE
# ============================================================

# Remember these patterns:

# A. COUNT POSITIVE NUMBERS
if num > 0:
    positive_count += 1

# B. COUNT NEGATIVE NUMBERS
if num < 0:
    negative_count += 1

# C. COUNT ZERO
if num == 0:
    zero_count += 1

# D. COUNT EVEN NUMBERS
if num % 2 == 0:
    even_count += 1

# E. COUNT ODD NUMBERS
if num % 2 != 0:
    odd_count += 1

# IMPORTANT:
# count += 1  -> Count an item.
# total += num -> Add a numerical value.


# ============================================================
# 11. NEW PRACTICE TASK
# TASK: COUNT POSITIVE, NEGATIVE AND ZERO
# Topic: for + if/elif/else + multiple counters
# ============================================================

# DATA:
numbers = [1, -2, 0, 3, -4, 0, 5, -6, 7, 0]

# REQUIREMENTS:
#
# 1. Create three counters:
#    positive_count = 0
#    negative_count = 0
#    zero_count = 0
#
# 2. Use a for loop.
#
# 3. Use if / elif / else.
#
# 4. Count positive numbers.
#
# 5. Count negative numbers.
#
# 6. Count zeros.
#
# 7. Print all three final counts.

# EXPECTED OUTPUT:
#
# Positive numbers: 4
# Negative numbers: 3
# Zeros: 3
#
# YOUR CHALLENGE:
# Write the solution yourself.
# Don't use len(), sum() or other shortcuts.


# TASK: POSITIVE, NEGATIVE & ZERO COUNTER

# ============================================================

numbers = [1, -2, 0, 3, -4, 0, 5, -6, 7, 0]

positive_count = 0
negative_count = 0
zero_count = 0

for num in numbers:

    if num > 0:
        positive_count += 1

    elif num < 0:
        negative_count += 1

    else:
        zero_count += 1

print("Positive numbers:", positive_count)
print("Negative numbers:", negative_count)
print("Zeros:", zero_count)
