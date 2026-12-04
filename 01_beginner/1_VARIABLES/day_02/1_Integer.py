
# ==================================================
# Task 1 — Integer (int)
# ==================================================

# 1. Create an integer variable
age = 20

print("This is an integer:", age)

# Output:
# This is an integer: 20


# 2. Change a float into an integer
price = 99.99

price = 99

print("This is an integer:", price)

# Output:
# This is an integer: 99

# Explanation:
# Initially, price = 99.99 is a float.
# When we assign price = 99, the old value is replaced.
# The decimal part is NOT automatically removed here.
# We are assigning a new integer value.


# 3. Store and print an integer
number = 150

print("This is an integer:", number)

# Output:
# This is an integer: 150


# 4. Add two integers
number = 150
add = 50

print("This is the sum:", number + add)

# Output:
# This is the sum: 200


# 5. Add two variables and print the result
x = 25
y = 35

print("This is the sum (x + y):", x + y)

# Output:
# This is the sum (x + y): 60


# ==================================================
# Important Concepts
# ==================================================

# int = Integer (whole numbers without a decimal point)
# Examples: 10, 20, 150, -5

# float = Floating-point number (numbers with decimals)
# Examples: 10.5, 99.99, 3.14

# The assignment operator (=) assigns a value to a variable.
# The addition operator (+) adds two numbers.

# Check a variable's data type using type()
print(type(age))    # <class 'int'>
print(type(99.99))  # <class 'float'>
