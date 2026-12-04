# Ask the user for:
# 1. Total money
# 2. Number of people

total_money = int(input("Enter total money: "))
num_people = int(input("Enter number of people: "))

# Calculate money per person and remaining money
money_per_person = total_money // num_people
remaining_money = total_money % num_people

# Display results
print("\n--- Money Distribution ---")
print(f"Total Money: {total_money:,}")
print(f"Number of People: {num_people}")
print(f"Money Per Person: {money_per_person:,}")
print(f"Remaining Money: {remaining_money:,}")

# =============================

# Enter total money: 10000000
# Enter number of people: 8

# --- Money Distribution ---
# Total Money: 10,000,000
# Number of People: 8
# Money Per Person: 1,250,000
# Remaining Money: 0