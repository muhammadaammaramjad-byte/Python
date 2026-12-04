# ============================================================
# TASK 01: Positive, Negative or Zero
# Topic: if-elif-else
# ============================================================

number = float(input("Enter a number: "))

if number > 0:
    print("Positive number.")
elif number < 0:
    print("Negative number.")
else:
    print("Zero.")

# Output:
# Enter a number: 30
# Positive number.


# ============================================================
# TASK 02: Even or Odd
# Topic: if-else, Modulo (%)
# ============================================================

number = int(input("Enter an integer: "))

if number % 2 == 0:
    print("Even number.")
else:
    print("Odd number.")

# Output:
# Enter an integer: 1
# Odd number.


# ============================================================
# TASK 03: Voting Eligibility
# Topic: if-else
# ============================================================

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote.")
else:
    print("Not eligible to vote.")

# Output:
# Enter your age: 19
# Eligible to vote.


# ============================================================
# TASK 04: Grade Calculator
# Topic: if-elif-else, Order Matters
# ============================================================

marks = int(input("Enter your marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks.")
elif marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Grade F")

# Output:
# Enter your marks (0-100): 88
# Grade B


# ============================================================
# TASK 05: Largest of Three Numbers
# Topic: Multiple Conditions
# ============================================================

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

if num1 >= num2 and num1 >= num3:
    print(f"Largest number: {num1}")
elif num2 >= num1 and num2 >= num3:
    print(f"Largest number: {num2}")
else:
    print(f"Largest number: {num3}")

# Output:
# Enter the first number: 1
# Enter the second number: 2
# Enter the third number: 3
# Largest number: 3.0


# ============================================================
# TASK 06: Login Checker
# Topic: Multiple Conditions (and)
# ============================================================

username = "admin"
password = "python123"

entered_username = input("Enter your username: ")
entered_password = input("Enter your password: ")

if entered_username == username and entered_password == password:
    print("Login successful.")
else:
    print("Invalid username or password.")

# Output:
# Enter your username: admin
# Enter your password: python123
# Login successful.


# ============================================================
# TASK 07: Traffic Light
# Topic: if-elif-else, String Comparison
# ============================================================

traffic_light = input(
    "Enter a traffic light color (red, yellow, green): "
).lower()

if traffic_light == "red":
    print("Stop.")
elif traffic_light == "yellow":
    print("Get ready.")
elif traffic_light == "green":
    print("Go.")
else:
    print("Invalid color.")

# Output:
# Enter a traffic light color (red, yellow, green): red
# Stop.


# ============================================================
# TASK 08: Discount Calculator
# Topic: Order Matters, Arithmetic
# ============================================================

purchase_amount = float(input("Enter your purchase amount: "))

if purchase_amount >= 10000:
    discount = 0.20
elif purchase_amount >= 5000:
    discount = 0.10
else:
    discount = 0.0

discount_amount = purchase_amount * discount
final_amount = purchase_amount - discount_amount

print(f"Discount: {discount * 100:.0f}%")
print(f"Discount amount: {discount_amount:.2f}")
print(f"Final amount: {final_amount:.2f}")

# Output:
# Enter your purchase amount: 10000
# Discount: 20%
# Discount amount: 2000.00
# Final amount: 8000.00


# ============================================================
# TASK 09: Number Classification
# Topic: Multiple Conditions (and / or)
# ============================================================

number = int(input("Enter an integer: "))

if 1 <= number <= 100:
    print("Within range.")
else:
    print("Outside range.")

if number % 2 == 0:
    print("Even number.")
else:
    print("Odd number.")

# Output:
# Enter an integer: 88
# Within range.
# Even number.


# ============================================================
# TASK 10: Simple Calculator
# Topic: if-elif-else, Arithmetic, Error Handling
# ============================================================

first_number = float(input("Enter the first number: "))
operator = input("Enter the operator (+, -, *, /): ")
second_number = float(input("Enter the second number: "))

if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "*":
    result = first_number * second_number
elif operator == "/":
    if second_number != 0:
        result = first_number / second_number
    else:
        result = None
        print("Error: Cannot divide by zero.")
else:
    result = None
    print("Invalid operator.")

if result is not None:
    print(
        f"Result: {first_number} {operator} "
        f"{second_number} = {result}"
    )

# Output:
# Enter the first number: 1
# Enter the operator (+, -, *, /): +
# Enter the second number: 1
# Result: 1.0 + 1.0 = 2.0