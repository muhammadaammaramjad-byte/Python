age = int(input("Enter your age: "))
marks = int(input("Enter your marks: "))

# Check whether age is at least 18 AND marks are at least 50.
# Print the Boolean result.
is_eligible = age >= 18 and marks >= 50
print(f"Student is eligible: {is_eligible}")