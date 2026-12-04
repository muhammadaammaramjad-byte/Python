# ==========================================
# Python Journey — Week 01
# Project: Age Range Checker
# ==========================================

# Ask the user for their age
age = int(input("Enter your age: "))

# Check whether age is between 18 and 60
is_eligible = age >= 18 and age <= 60

# Display the Boolean result
print(f"\nAge: {age}")
print(f"Eligible: {is_eligible}")

# Display the eligibility message
if is_eligible:
    print("Your age is within the eligible range.")
else:
    print("Your age is outside the eligible range.")