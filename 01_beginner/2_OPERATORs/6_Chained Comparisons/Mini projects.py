age = int(input("Enter your age: "))

# Check whether age is between 18 and 35.
# Print True or False.
is_eligible = 18 <= age <= 35
print(f"Age is between 18 and 35: {is_eligible}")

# =======================

temperature = float(input("Enter temperature: "))

# Check whether temperature is between 20 and 30.
# Include both boundaries.
is_within_range = 20 <= temperature <= 30
print(f"Temperature is within range: {is_within_range}")

# =======================

budget = float(input("Enter your budget: "))

# Check whether budget is between 500 and 5000.
# Print the Boolean result.
is_budget_valid = 500 <= budget <= 5000
print(f"Budget is valid: {is_budget_valid}")
