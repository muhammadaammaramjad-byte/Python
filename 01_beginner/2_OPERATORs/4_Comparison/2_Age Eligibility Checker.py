# ==========================================
# Python Journey — Week 01
# Project: Age Eligibility Checker
# ==========================================

# Ask the user for their age
age = int(input("Please enter your age: "))

# Check age conditions
print("\n========== Age Eligibility Results ==========")

print(f"Age is exactly 18:       {age == 18}")
print(f"Age is above 18:         {age > 18}")
print(f"Age is below 18:         {age < 18}")
print(f"Age is at least 18:      {age >= 18}")

# Determine eligibility
if age == 18:
    print("You are exactly 18 years old.")
elif age > 18:
    print("You are above 18 years old.")
else:
    print("You are below 18 years old.")

print("=============================================")