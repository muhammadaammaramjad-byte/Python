
# ============================================================
# TASK 8: REMOVE A SET OF VALUES
# Topic: difference_update()
# ============================================================

# 1. Create two sets
available_numbers = {10, 20, 30, 40, 50, 60}
blocked_numbers = {20, 40, 70}

# 2. Remove blocked numbers from available_numbers
available_numbers.difference_update(blocked_numbers)

# 3. Print the updated set
print("Updated available numbers:", available_numbers)

# 4. Confirm that 20 and 40 are no longer present
print("Is 20 available?", 20 in available_numbers)
print("Is 40 available?", 40 in available_numbers)
