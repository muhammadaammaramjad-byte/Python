
# ==========================================
# DAY 5: FLOOR DIVISION (//)
# ==========================================


# 1. Basic Floor Division
# ------------------------------------------

a = 25
b = 4

result = a // b

print(f"Floor Division: {result}")  # 6


# 2. Divide Money Among People
# ------------------------------------------

total_money = 1000
people = 3

money_per_person = total_money // people

print(f"Money per person: {money_per_person}")  # 333


# 3. Calculate Complete Classes
# ------------------------------------------

total_students = 50
students_per_class = 12

complete_classes = total_students // students_per_class

print(f"Complete classes: {complete_classes}")  # 4


# 4. Calculate Complete Minutes
# ------------------------------------------

total_seconds = 500
seconds_per_minute = 60

complete_minutes = total_seconds // seconds_per_minute

print(f"Complete minutes: {complete_minutes}")  # 8


# 5. Get Two Numbers from the User
# ------------------------------------------

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Calculate floor division.

result = num1 // num2

# Display the result.

print(f"Floor division result: {result}")
