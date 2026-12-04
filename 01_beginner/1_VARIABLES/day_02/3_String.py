
# ==================================================
# Task 3 — String (str)
# ==================================================

# 1. Convert an integer into a string

age = 21

age = str(age)

print("Age:", age)
print("Data type:", type(age))

# Output:
# Age: 21
# Data type: <class 'str'>

# Explanation:
# str() converts a value into a string.
# Use str(), NOT string().


# 2. Convert a float into a string

price = 99.50

price = str(price)

print("Price:", price)
print("Data type:", type(price))

# Output:
# Price: 99.5
# Data type: <class 'str'>

# Explanation:
# str() converts the float into a string.
# Python displays 99.50 as 99.5 because trailing zeros
# are not preserved in the float representation.


# 3. Convert an integer into a string without changing
# the original variable

number = 100

price = str(number)

print("Original number:", number)
print("Converted value:", price)

print("Original data type:", type(number))
print("Converted data type:", type(price))

# Output:
# Original number: 100
# Converted value: 100
# Original data type: <class 'int'>
# Converted data type: <class 'str'>

# Explanation:
# number is still an integer.
# price contains the string version of number.


# 4. Create a string directly

number = "100"

print("My number is:", number)
print("Data type:", type(number))

# Output:
# My number is: 100
# Data type: <class 'str'>


# 5. Create personal information using strings

name = "Aammar"
age = 21
score = 95.5

# Convert age and score into strings
age = str(age)
score = str(score)

# Check each data type
print("Name data type:", type(name))
print("Age data type:", type(age))
print("Score data type:", type(score))

# Combine all three into one sentence
print(
    "My name is:", name,
    "My age is:", age,
    "My score is:", score
)

# Output:
# Name data type: <class 'str'>
# Age data type: <class 'str'>
# Score data type: <class 'str'>
# My name is: Aammar My age is: 21 My score is: 95.5


# ==================================================
# Important Concepts
# ==================================================

# str() = Converts a value into a string.
# Example: str(21) produces "21"

# int() = Converts a compatible value into an integer.
# Example: int("100") produces 100

# float() = Converts a compatible value into a float.
# Example: float("95.5") produces 95.5

# type() = Checks the data type of ONE object.
# Example: type(age)

# A string must be written inside quotation marks.
# Examples: "Hello", "100", "Python"

# Important:
# A number stored as a string is not a numeric value.
# "100" + "50" produces "10050" (string concatenation).
# 100 + 50 produces 150 (numeric addition).


# ==================================================
# Extra Practice — String Conversion
# ==================================================

quantity = 5
price = 49.99

quantity_text = str(quantity)
price_text = str(price)

print("Quantity:", quantity_text)
print("Price:", price_text)

print("Quantity type:", type(quantity_text))
print("Price type:", type(price_text))

# Output:
# Quantity: 5
# Price: 49.99
# Quantity type: <class 'str'>
# Price type: <class 'str'>
