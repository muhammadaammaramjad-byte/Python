# ==========================================
# Python Journey — Week 01
# Topic: Comparison Operators
# ==========================================

# Comparison Operators
# ==  Equal to
# !=  Not equal to
# <   Less than
# >   Greater than
# <=  Less than or equal to
# >=  Greater than or equal to


# 1. Equal To (==)
a = 10
b = 10

if a == b:
    print("a and b are equal.")
else:
    print("a and b are not equal.")


# 2. String Comparison (==)
name1 = "Python"
name2 = "Python"

if name1 == name2:
    print("Both names are equal.")
else:
    print("Both names are not equal.")


# 3. Compare Age (==)
age = 21
required_age = 18

if age == required_age:
    print("Age matches the required age.")
else:
    print("Age does not match the required age.")


# 4. Not Equal To (!=)
a = 15
b = 20

if a != b:
    print("a and b are different.")
else:
    print("a and b are equal.")


# 5. Compare Passwords (!=)
password = "python123"
correct_password = "admin123"

if password != correct_password:
    print("Incorrect password.")
else:
    print("Password is correct.")


# 6. Compare Scores (!=)
score = 85
passing_score = 50

if score != passing_score:
    print("Scores are different.")
else:
    print("Scores are equal.")


# 7. Less Than (<)
a = 5
b = 10

if a < b:
    print("a is less than b.")
else:
    print("a is not less than b.")


# 8. Check Minimum Age (<)
age = 16
minimum_age = 18

if age < minimum_age:
    print("You are below the minimum age.")
else:
    print("You meet the minimum age.")


# 9. Compare Temperature (<)
temperature = 15
limit = 20

if temperature < limit:
    print("Temperature is below the limit.")
else:
    print("Temperature is not below the limit.")


# 10. Greater Than (>)
a = 100
b = 50

if a > b:
    print("a is greater than b.")
else:
    print("a is not greater than b.")


# 11. Check Account Balance (>)
account_balance = 5000
withdrawal = 2000

if account_balance > withdrawal:
    print("Sufficient balance.")
else:
    print("Insufficient balance.")


# 12. Check Maximum Score (>)
score = 95
maximum_score = 90

if score > maximum_score:
    print("Score exceeds the maximum.")
else:
    print("Score does not exceed the maximum.")


# 13. Less Than or Equal To (<=)
a = 10
b = 10

if a <= b:
    print("a is less than or equal to b.")
else:
    print("a is greater than b.")


# 14. Check Shopping Budget (<=)
price = 500
budget = 500

if price <= budget:
    print("The product is within your budget.")
else:
    print("The product exceeds your budget.")


# 15. Check Age Limit (<=)
age = 17
limit = 18

if age <= limit:
    print("Age is within the limit.")
else:
    print("Age exceeds the limit.")


# 16. Interactive Shopping Budget Checker
budget = float(input("Enter your shopping budget: "))
price = float(input("Enter the product price: "))

if price <= budget:
    print("The product is within your budget.")
else:
    print("The product exceeds your budget.")


# 17. Greater Than or Equal To (>=)
a = 20
b = 15

if a >= b:
    print("a is greater than or equal to b.")
else:
    print("a is less than b.")


# 18. Check Passing Marks (>=)
marks = 50
passing_marks = 50

if marks >= passing_marks:
    print("Congratulations! You passed.")
else:
    print("You failed.")


# 19. Interactive Exam Result Checker
marks = float(input("Enter your exam marks: "))
passing_marks = 50

if marks >= passing_marks:
    print("Congratulations! You passed.")
else:
    print("Sorry! You failed.")


# 20. Test All Six Comparison Operators
a = 25
b = 25

print("\n========== Comparison Results ==========")

print(f"Equal to (==):                  {a == b}")
print(f"Not equal to (!=):              {a != b}")
print(f"Greater than (>):               {a > b}")
print(f"Less than (<):                  {a < b}")
print(f"Greater than or equal to (>=):  {a >= b}")
print(f"Less than or equal to (<=):     {a <= b}")


# 21. Practical Comparison: Product Price
price = 1500
budget = 2000

print("\n========== Budget Comparison ==========")

print(f"Equal to budget:        {price == budget}")
print(f"Different from budget:  {price != budget}")
print(f"Greater than budget:    {price > budget}")
print(f"Less than budget:       {price < budget}")
print(f"At least the budget:    {price >= budget}")
print(f"Within the budget:      {price <= budget}")