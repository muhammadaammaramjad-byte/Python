
# ==========================================
# DAY 6: MODULUS OPERATOR (%)
# ==========================================


# 1. Calculate the remainder.
# ------------------------------------------

a = 25
b = 4

remainder = a % b

print(f"Remainder: {remainder}")  # 1


# 2. Check whether a number is even or odd.
# ------------------------------------------

number = 10

remainder = number % 2

print(f"Remainder: {remainder}")  # 0


number = 15

remainder = number % 2

print(f"Remainder: {remainder}")  # 1


# 3. Calculate remaining money.
# ------------------------------------------

total_money = 1000
people = 3

remaining_money = total_money % people

print(f"Remaining money: {remaining_money}")  # 1


# 4. Ask the user for a number.
# Calculate its remainder when divided by 5.
# ------------------------------------------

number = int(input("Enter a number: "))

remainder = number % 5

print(f"Remainder after division by 5: {remainder}")
