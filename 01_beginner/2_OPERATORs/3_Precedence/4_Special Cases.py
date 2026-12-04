# ==========================================
# Python Journey — Week 01
# Topic: Special Cases & Edge Cases
# ==========================================


# 1. Division by Zero
a = 20
b = 0

# Normal division
# a / b  -> ZeroDivisionError

# Floor division
# a // b -> ZeroDivisionError

# Modulus
# a % b  -> ZeroDivisionError


# 2. Prevent Division by Zero
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num2 == 0:
    print("Error: Cannot divide by zero.")
else:
    result = num1 / num2
    print(f"Result: {result}")


# 3. Integer and Float Operations
a = 20
b = 4.5

result = a - b
print(f"Subtraction: {result}")
print(f"Result type: {type(result)}")


# 4. Calculate Final Price
price = 99
tax = 5.5

final_price = price + tax

print(f"Final Price: {final_price}")
print(f"Result type: {type(final_price)}")


# 5. Calculate Average Speed
distance = 100
time = 2.5

average_speed = distance / time

print(f"Average Speed: {average_speed}")
print(f"Result type: {type(average_speed)}")


# 6. Operations with Negative Numbers
a = -15
b = 5

print(f"Addition: {a + b}")
print(f"Subtraction: {a - b}")
print(f"Multiplication: {a * b}")


# 7. Negative Number Division
a = -20
b = 3

print(f"Division: {a / b}")


# 8. Floor Division and Modulus
a = -17
b = 5

print(f"Floor Division: {a // b}")
print(f"Modulus: {a % b}")


# 9. Positive and Negative Divisors
a = 17
b = -5

print(f"Floor Division: {a // b}")
print(f"Modulus: {a % b}")


# 10. Square and Cube of a Negative Number
num = float(input("Enter a negative number: "))

square = num ** 2
cube = num ** 3

print(f"Square: {square}")
print(f"Cube: {cube}")


# 11. Negative Number Precedence
result = -5 ** 2
print(result)  # -25

result = (-5) ** 2
print(result)  # 25


# 12. Negative Exponent
result = 5 ** -2
print(result)  # 0.04


# 13. Negative Base with Odd Exponent
result = (-3) ** 3
print(result)  # -27


# 14. Negative Number with Even Exponent
positive_number = 4
negative_number = -4

positive_square = positive_number ** 2
negative_square = negative_number ** 2

print(f"Positive square: {positive_square}")
print(f"Negative square: {negative_square}")


# 15. Integer and Float Multiplication
a = 15
b = 2.5

result = a * b

print(f"Multiplication: {result}")
print(f"Result type: {type(result)}")


# 16. Floor Division and Modulus
a = -25
b = 4

print(f"Floor Division: {a // b}")
print(f"Modulus: {a % b}")


# 17. Safe Division Using a Condition
a = 10
b = 0

if b != 0:
    print(f"Result: {a / b}")
else:
    print("Error: Division by zero is not allowed.")


# 18. Negative Base with Even Exponent
a = -2
b = 4

result1 = a ** b
result2 = (-a) ** b

print(f"First Result: {result1}")
print(f"Second Result: {result2}")


# 19. Verify the Division Relationship
a = -7
b = 2

result = (a // b) * b + (a % b)

print(f"Original Number: {a}")
print(f"Calculated Number: {result}")
print(f"Relationship Verified: {a == result}")