
# ==================================================
# Task 6 — Input & Output
# Topic: print() Variations
# ==================================================


# 1. Print values on separate lines

name = "Aammar"
age = 21

print(name, age, sep="\n")

# Output:
# Aammar
# 21

# Explanation:
# sep = Separator between multiple values.
# "\n" = New line.
# Each value is printed on a separate line.


# 2. Use sep to display values with tabs

print("Python", "Data", "Science", sep="\t")

# Output:
# Python    Data    Science

# Explanation:
# "\t" = Tab space.
# sep="\t" separates values using a tab.


# 3. Use sep to display values with a custom separator

print("Python", "Data", "Science", sep=" | ")

# Output:
# Python | Data | Science


# 4. Use end to print on the same line

print("Hello,", end=" ")
print("World!")

# Output:
# Hello, World!

# Explanation:
# By default, print() ends with a new line.
# end=" " replaces that new line with a space.
# start= is NOT a valid print() argument.


# 5. Print first name and last name

first_name = "Muhammad"
last_name = "Aammar"

print(first_name, last_name, sep=" ")

# Output:
# Muhammad Aammar

# Explanation:
# The comma separates arguments in print().
# sep=" " puts one space between the values.


# 6. Print complete information using one print() statement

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

# Explanation:
# f-string inserts variable values into text.
# "\n" moves the next text to a new line.


# 7. Use commas to print multiple values

print("Name:", name, "Age:", age, "Field:", field)

# Output:
# Name: Aammar Age: 21 Field: Data Science


# ==================================================
# Important Concepts
# ==================================================

# print() = Displays information on the screen.

# sep = Separates multiple values.
# Example: print("A", "B", sep="-")
# Output: A-B

# end = Controls what print() adds at the end.
# Example: print("Hello", end="!")
# Output: Hello!

# "\n" = New line.
# "\t" = Tab space.

# f-string = Inserts variables into a string.
# Example: print(f"My name is {name}")

# Comma (,) = Separates arguments inside print().


# ==================================================
# Extra Practice
# ==================================================

# Task A:
# Print your name, age, and field on separate lines
# using ONE print() statement and sep.

print(name, age, field, sep="\n")

# Task B:
# Print Python, Programming, and Data Science
# separated by hyphens.

print("Python", "Programming", "Data Science", sep=" - ")

# Task C:
# Print "I am learning" and "Python" on the same line.

print("I am learning", end=" ")
print("Python")

# Task D:
# Print this information using one f-string:
#
# My name is Aammar.
# I am 21 years old.
# I am learning Data Science.

print(f"My name is {name}.\nI am {age} years old.\nI am learning {field}.")


# ==================================================
# Task Complete
# ==================================================
