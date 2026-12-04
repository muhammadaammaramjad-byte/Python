purchase = float(input("Enter purchase amount: "))
is_member = input("Are you a member? (yes/no): ")

# Check whether purchase is at least 5000 OR
# the customer is a member.
# Print the Boolean result.
is_eligible = purchase >= 5000 or is_member == "yes"
print(f"Customer is eligible for discount: {is_eligible}")