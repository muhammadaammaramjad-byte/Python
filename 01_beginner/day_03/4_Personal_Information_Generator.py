
# ==================================================
# Task 9 — Personal_Information_Generator
# ==================================================

# 1. Collect personal information from the user

name = input("Enter your name: ")

age = int(input("Enter your age: "))

country = input("Enter your country: ")

education = input("Enter your education: ")

skill = input("Enter your favourite skill: ")


# ==================================================
# 2. Generate a personal information report
# ==================================================

print("\n========== PERSONAL INFORMATION ==========")

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Country: {country}")
print(f"Education: {education}")
print(f"Favourite Skill: {skill}")

print("==========================================")


# Example input:
# Enter your name: Aammar
# Enter your age: 19
# Enter your country: Japan
# Enter your education: BS Data Science
# Enter your favourite skill: Python

# Output:
# ========== PERSONAL INFORMATION ==========
# Name: Aammar
# Age: 19
# Country: Japan
# Education: BS Data Science
# Favourite Skill: Python
# ==========================================


# ==================================================
# 3. Create a personal introduction
# ==================================================

print(
    f"\nHello! My name is {name}.\n"
    f"I am {age} years old and I live in {country}.\n"
    f"My education is {education}.\n"
    f"My favourite skill is {skill}."
)

# Example output:
# Hello! My name is Aammar.
# I am 19 years old and I live in Japan.
# My education is BS Data Science.
# My favourite skill is Python.


# ==================================================
# 4. Display the data types
# ==================================================

print("\n========== DATA TYPES ==========")

print(f"Name: {type(name)}")
print(f"Age: {type(age)}")
print(f"Country: {type(country)}")
print(f"Education: {type(education)}")
print(f"Skill: {type(skill)}")

print("================================")


# ==================================================
# Important Concepts
# ==================================================

# input() = Collects information from the user.
# int() = Converts compatible input into an integer.
# f-string = Displays variables inside formatted text.
# \n = Starts a new line.
# type() = Checks the data type of a variable.
# print() = Displays information on the screen.

# Important:
# input() returns a string by default.
# age is converted into an integer using int().


# ==================================================
# Extra Practice
# ==================================================

# Task A:
# Ask the user for their birth year.
# Calculate their approximate age in 2026.

birth_year = int(input("Enter your birth year: "))

approximate_age = 2026 - birth_year

print(f"You are approximately {approximate_age} years old in 2026.")


# Task B:
# Ask the user for their favourite programming language.
# Display a sentence using an f-string.

language = input("Enter your favourite programming language: ")

print(f"I am learning {language}!")


# ==================================================
# Task Complete
# ==================================================
