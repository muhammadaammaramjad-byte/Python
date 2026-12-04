
# ==================================================
# Task 7 — User Input (input)
# ==================================================


# 1. Ask the user for their name
# Print a welcome message.

name = input("By the way, what is your name? ")

print(f"Nice to meet you, {name}!")
print(f"Welcome to the world of Python, {name}!")

# Example input:
# By the way, what is your name? Aammar

# Output:
# Nice to meet you, Aammar!
# Welcome to the world of Python, Aammar!


# ==================================================
# 2. Ask the user for their age
# Convert the input into an integer.
# Print their age next year.
# ==================================================

age = int(input("My friend, how old are you? "))

next_year_age = age + 1

print(f"Your current age is {age}.")
print(f"Next year, you will be {next_year_age}.")

# Example input:
# My friend, how old are you? 16

# Output:
# Your current age is 16.
# Next year, you will be 17.


# ==================================================
# 3. Add two numbers
# ==================================================

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

result = num1 + num2

print(f"The sum of {num1} and {num2} is {result}.")

# Example input:
# Enter the first number: 1
# Enter the second number: 2

# Output:
# The sum of 1 and 2 is 3.


# ==================================================
# 4. Ask for the user's favourite programming language
# ==================================================

language = input("What is your favourite programming language, Python or R? ")

print(f"Your favourite programming language is {language}.")

# Example input:
# What is your favourite programming language, Python or R? Python

# Output:
# Your favourite programming language is Python.


# ==================================================
# 5. Collect personal information
# ==================================================

name = input("What is your name? ")

age = int(input("What is your age? "))

country = input("Which country do you like? ")

pro_lang = input("What is your favourite programming language? ")

print("\n========== USER INFORMATION ==========")

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Country: {country}")
print(f"Programming Language: {pro_lang}")

print("======================================")


# Example input:
# What is your name? Aammar
# What is your age? 25
# Which country do you like? Japan
# What is your favourite programming language? Python

# Output:
# ========== USER INFORMATION ==========
# Name: Aammar
# Age: 25
# Country: Japan
# Programming Language: Python
# ======================================


# ==================================================
# Important Concepts
# ==================================================

# input() = Takes information from the user.
# Example: name = input("Enter your name: ")

# Important:
# input() always returns a string (str).

# int() = Converts compatible input into an integer.
# Example: age = int(input("Enter your age: "))

# float() = Converts compatible input into a float.
# Example: price = float(input("Enter price: "))

# f-string = Inserts variables into text.
# Example: print(f"Hello, {name}")

# "\n" = Starts a new line.

# ==================================================
# Extra Practice
# ==================================================

# Task A:
# Ask the user for two decimal numbers.
# Multiply them and print the result.

first_number = float(input("Enter the first decimal number: "))
second_number = float(input("Enter the second decimal number: "))

multiplication = first_number * second_number

print(f"Multiplication result: {multiplication}")


# Task B:
# Ask the user for their birth year.
# Calculate their approximate age in 2026.

birth_year = int(input("Enter your birth year: "))

approximate_age = 2026 - birth_year

print(f"Your approximate age in 2026 is {approximate_age}.")


# ==================================================
# Task Complete
# ==================================================
