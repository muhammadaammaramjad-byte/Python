# ============================================================
# TASK 1: STOP AT NUMBER 5
# Topic: for loop + break
# ============================================================

for number in range(1, 11):

    if number == 5:
        break

    print(number)


# OUTPUT:
#
# 1
# 2
# 3
# 4


# UNDERSTANDING:
#
# range(1, 11) generates numbers from 1 to 10.
#
# When number == 5:
# break immediately terminates the loop.
#
# Because break comes before print(),
# number 5 is not printed.


# ============================================================
# TASK 2: SKIP ODD NUMBERS
# Topic: for loop + continue + modulo (%)
# ============================================================

for number in range(1, 11):

    if number % 2 != 0:
        continue

    print(number)


# OUTPUT:
#
# 2
# 4
# 6
# 8
# 10


# UNDERSTANDING:
#
# % calculates the remainder.
#
# Even number:
# 4 % 2 = 0
#
# Odd number:
# 5 % 2 = 1
#
# number % 2 != 0
# Checks whether the number is odd.
#
# continue skips the current iteration.
# Only even numbers reach print().


# ============================================================
# TASK 3: FIND A TARGET
# Topic: for loop + if + break
# ============================================================

numbers = [10, 20, 30, 40, 50]
target = 30

for num in numbers:

    if num == target:
        print("Target found!")
        break


# OUTPUT:
#
# Target found!


# UNDERSTANDING:
#
# First: 10 == 30 -> FALSE
# Second: 20 == 30 -> FALSE
# Third: 30 == 30 -> TRUE
#
# Print "Target found!"
# break stops the loop.
#
# Numbers 40 and 50 are never checked.


# ============================================================
# TASK 4: SKIP NEGATIVE NUMBERS
# Topic: for loop + continue + list
# ============================================================

numbers = [10, -5, 20, -8, 30, -2, 40]

for num in numbers:

    if num < 0:
        continue

    print(num)


# OUTPUT:
#
# 10
# 20
# 30
# 40


# UNDERSTANDING:
#
# num < 0
# Checks whether the number is negative.
#
# If TRUE:
# continue skips that number.
#
# If FALSE:
# Python executes print(num).


# ============================================================
# TASK 5: PASSWORD SEARCH
# Topic: while True + if-else + break
# ============================================================

correct_password = "python123"

while True:

    user = input("Enter a password: ")

    if user == correct_password:

        print("Access granted!")
        break

    else:

        print("Wrong password!")


# OUTPUT:
#
# Enter a password: 1
# Wrong password!
#
# Enter a password: python123
# Access granted!


# UNDERSTANDING:
#
# while True = Repeat continuously.
# if = Check the password.
# else = Handle incorrect password.
# break = Stop after successful login.


# ============================================================
# TASK 6: USE PASS AS A PLACEHOLDER
# Topic: for loop + if + pass
# ============================================================

numbers = [1, 2, 3, 4, 5]

for num in numbers:

    if num == 3:
        pass

    print(num)


# OUTPUT:
#
# 1
# 2
# 3
# 4
# 5


# UNDERSTANDING:
#
# pass does nothing.
# It does not skip the number.
# It does not stop the loop.
#
# When num == 3:
# Python executes pass and continues to print(num).
#
# Therefore, all five numbers are printed.


# ============================================================
# MISTAKES SECTION: YOUR ORIGINAL CODE
# ============================================================


# MISTAKE 1: TASK 2 — WRONG CONDITION
#
# Your first attempt:
#
# for number in range(1, 10):
#     if number % 2 == 0:
#         continue
#     print(number)
#
# PROBLEM:
# You skipped even numbers.
# Therefore, only odd numbers were printed.
#
# CORRECT:
#
# if number % 2 != 0:
#     continue
#
# This skips odd numbers and prints even numbers.


# MISTAKE 2: TASK 2 — RANGE ENDPOINT
#
# Your second attempt:
#
# range(1, 10)
#
# PROBLEM:
# Python excludes the ending value.
# Therefore, 10 was never included.
#
# CORRECT:
#
# range(1, 11)
#
# This generates 1 through 10.


# MISTAKE 3: TASK 4 — UNNECESSARY INCREMENT
#
# Your code:
#
# num += 1
#
# PROBLEM:
# You are changing the loop variable unnecessarily.
# The updated value is never used.
#
# CORRECT:
#
# for num in numbers:
#     if num < 0:
#         continue
#     print(num)
#
# No increment is needed in a for loop.


# MISTAKE 4: TASK 5 — CAPITALIZATION
#
# Your output:
#
# Access Granted
#
# Expected:
#
# Access granted!
#
# The Python code works either way,
# but exact output formatting matters when following requirements.


# ============================================================
# BEST WAY ADVICE: BREAK vs CONTINUE vs PASS
# ============================================================

# BREAK:
# Completely stops the nearest loop.
#
# CONTINUE:
# Skips the current iteration and moves to the next.
#
# PASS:
# Does nothing. Execution continues normally.


# QUICK COMPARISON:

# break:
# for number in range(1, 6):
#     if number == 3:
#         break
#     print(number)
#
# Output: 1, 2


# continue:
# for number in range(1, 6):
#     if number == 3:
#         continue
#     print(number)
#
# Output: 1, 2, 4, 5


# pass:
# for number in range(1, 6):
#     if number == 3:
#         pass
#     print(number)
#
# Output: 1, 2, 3, 4, 5


# ============================================================
# ONLY ONE PRACTICE TASK
# ============================================================

# TASK: FILTER AND FIND NUMBERS
#
# Topic: for loop + continue + break + if
#
# Starting values:
#
# numbers = [12, -5, 8, 15, -3, 20, 25, 30]
#
# Requirements:
#
# 1. Use a for loop.
# 2. Skip negative numbers using continue.
# 3. If a number equals 20:
#       Print "Target found!"
#       Stop the loop using break.
# 4. Print all positive numbers before 20.
# 5. Do not print 20 or any number after it.
#
# Expected output:
#
# 12
# 8
# 15
# Target found!
#
# IMPORTANT:
# Write the complete code yourself.
# Do not copy the previous solutions.
# ============================================================