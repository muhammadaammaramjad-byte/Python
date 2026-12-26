
# ============================================================
# TASK: FIND DUPLICATE NUMBERS
# Topic: Sets + Loops + Membership
# ============================================================

numbers = [10, 20, 30, 10, 40, 20, 50, 30]

# 1. Create two empty sets
seen = set()
duplicates = set()

# 2. Loop through numbers
for number in numbers:

    # 3. Check whether the number has appeared before
    if number in seen:
        duplicates.add(number)

    else:
        seen.add(number)

# 4. Print duplicates
print("Duplicate numbers:", duplicates)

# Duplicate numbers: {10, 20, 30}