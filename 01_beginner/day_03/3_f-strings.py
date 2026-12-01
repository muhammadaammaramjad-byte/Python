
# ==================================================
# Task 8 — F-Strings
# Topic: Formatted String Literals
# ==================================================


# 1. Display name and age using an f-string

name = "Aammar"
age = 21

print(f"My name is {name} and I am {age} years old.")

# Output:
# My name is Aammar and I am 21 years old.


# ==================================================
# 2. Display product name and price
# ==================================================

product = "Laptop"
price = 85000.50

print(f"Product: {product} | Price: ${price}")

# Output:
# Product: Laptop | Price: $85000.5

# Explanation:
# An f-string inserts variable values into text.
# Variables are placed inside curly braces {}.


# ==================================================
# 3. Display a mathematical calculation
# ==================================================

a = 25
b = 15

print(f"{a} + {b} = {a + b}")

# Output:
# 25 + 15 = 40

# Explanation:
# {a} displays the value of a.
# {b} displays the value of b.
# {a + b} calculates and displays their sum.


# ==================================================
# 4. Display a score with only 2 decimal places
# ==================================================

name = "Aammar"
score = 95.5678

print(f"Name: {name}, Score: {score:.2f}")

# Output:
# Name: Aammar, Score: 95.57

# Explanation:
# :.2f formats a number to 2 decimal places.
# It rounds the displayed value.
# The original score variable remains unchanged.


# ==================================================
# 5. Display student information
# ==================================================

student = "Aammar"
subject = "Python"
marks = 88

print(f"{student} scored {marks} marks in {subject}.")

# Output:
# Aammar scored 88 marks in Python.


# ==================================================
# 6. Display multiple lines using one f-string
# ==================================================

name = "Aammar"
age = 21
field = "Data Science"

print(
    f"Name: {name}\n"
    f"Age: {age}\n"
    f"Field: {field}"
)

# Output:
# Name: Aammar
# Age: 21
# Field: Data Science


# ==================================================
# 7. Display a shopping calculation
# ==================================================

product = "Laptop"
price = 85000.50
quantity = 2

total = price * quantity

print(f"Product: {product}")
print(f"Price: ${price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total: ${total:.2f}")

# Output:
# Product: Laptop
# Price: $85000.50
# Quantity: 2
# Total: $170001.00


# ==================================================
# Important Concepts
# ==================================================

# f-string = Formatted string literal.
# Write f before the opening quotation mark.

# {} = Insert a variable or expression.
# Example: f"My age is {age}"

# :.2f = Display a float with 2 decimal places.
# Example: f"{95.5678:.2f}" produces "95.57"

# :.1f = Display a float with 1 decimal place.
# Example: f"{95.5678:.1f}" produces "95.6"

# :.3f = Display a float with 3 decimal places.
# Example: f"{95.5678:.3f}" produces "95.568"

# \n = New line.


# ==================================================
# Extra Practice
# ==================================================

# Task A:
# Create two numbers and display:
# 10 + 20 = 30

x = 10
y = 20

print(f"{x} + {y} = {x + y}")


# Task B:
# Display a product price with 2 decimal places.

product = "Keyboard"
price = 2499.999

print(f"{product}: ${price:.2f}")


# Task C:
# Create a student report using an f-string.

student_name = "Aammar"
course = "Data Science"
marks = 92.567

print(
    f"Student: {student_name}\n"
    f"Course: {course}\n"
    f"Marks: {marks:.2f}"
)


# ==================================================
# Task Complete
# ==================================================
