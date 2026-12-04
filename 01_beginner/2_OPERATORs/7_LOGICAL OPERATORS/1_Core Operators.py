# AND

a = 10
b = 20

# Check whether a is greater than 5 AND b is less than 30.
result_1 = a > 5 and b < 30

# Check whether a is greater than 15 AND b is less than 30.
result_2 = a > 15 and b < 30

# Check whether a is greater than 15 AND b is greater than 15.
result_3 = a > 15 and b > 15

print(f"Result 1: {result_1}")
print(f"Result 2: {result_2}")
print(f"Result 3: {result_3}")

# Result 1: True
# Result 2: False
# Result 3: False

# OR
age = 17
marks = 75

# Check whether age is at least 18 OR marks are greater than 50.
is_eligible = age >= 18 or marks > 50

# Check whether age is greater than 18 OR marks are greater than 90.
is_excellent = age > 18 or marks > 90

print(f"Eligible: {is_eligible}")
print(f"Excellent: {is_excellent}")

# Eligible: True
# Excellent: False

# NOT
is_student = True
is_working = False

# Print the opposite of is_student.
print(f"Is not a student: {not is_student}")

# Print the opposite of is_working.
print(f"Is not working: {not is_working}")

# Store the opposite of is_working in a variable.
is_not_working = not is_working

print(f"Is not working: {is_not_working}")

# Is not a student: False
# Is not working: True
# Is not working: True