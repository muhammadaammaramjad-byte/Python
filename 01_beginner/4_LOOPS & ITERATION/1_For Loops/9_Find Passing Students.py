
# ==================================================
# TASK 10: FIND PASSING STUDENTS
# Topic: Loop + if condition
# ==================================================


# 1. ORIGINAL CODE

marks = [35, 80, 45, 90, 60, 25]

total = 0

for i in marks:
    if marks >= 50:
        print("pass")
    else:
        print("try again")

    total += marks
    print(i)


# ==================================================
# 2. MISTAKES SECTION
# ==================================================

# Mistake 1: Comparing the complete list with an integer.
#
# Incorrect:
# if marks >= 50:
#
# Error:
# TypeError: '>=' not supported between instances
# of 'list' and 'int'
#
# Explanation:
# marks is the complete list.
# You need to compare each individual mark.
#
# Correction:
# if i >= 50:


# Mistake 2: Adding the complete list to total.
#
# Incorrect:
# total += marks
#
# Explanation:
# marks is a list, but total is an integer.
# You need to add the current mark only.
#
# Correction:
# total += i
#
# Important:
# This counts the sum of marks, NOT the number
# of passing students.


# Mistake 3: Printing both passing and failing messages.
#
# Original:
# if i >= 50:
#     print("pass")
# else:
#     print("try again")
#
# Problem:
# The task asks you to print only passing marks.
#
# Correction:
# Use an if condition without else.


# Mistake 4: Printing every mark.
#
# Original:
# print(i)
#
# Problem:
# This prints passing and failing marks.
#
# Correction:
# Print only inside the passing condition.


# ==================================================
# 3. POLISHED VERSION (BEST)
# ==================================================

marks = [35, 80, 45, 90, 60, 25]

passing_marks = []
total_passed = 0

for mark in marks:
    if mark >= 50:
        passing_marks.append(mark)
        total_passed += 1

print("Passing marks:", ", ".join(map(str, passing_marks)))
print("Total passed:", total_passed)


# Expected Output:
#
# Passing marks: 80, 90, 60
# Total passed: 3


# ==================================================
# 4. UNDERSTANDING THE CODE
# ==================================================

# passing_marks = Stores only passing marks.
# total_passed  = Counts passing students.
# mark          = Current mark from the list.
# mark >= 50    = Checks whether the student passed.
# append()      = Adds a mark to the passing list.
# += 1          = Increases the passing count by one.
# map(str, ...) = Converts numbers into strings.
# join()        = Combines strings using a comma.


# ==================================================
# 5. ALTERNATIVE VERSION (WITHOUT append())
# ==================================================

marks = [35, 80, 45, 90, 60, 25]

total_passed = 0

print("Passing marks:", end=" ")

for mark in marks:
    if mark >= 50:
        print(mark, end=" ")
        total_passed += 1

print()
print("Total passed:", total_passed)


# Output:
#
# Passing marks: 80 90 60
# Total passed: 3


# ==================================================
# 6. IMPORTANT CONCEPTS
# ==================================================

# marks             = Complete list.
# mark              = Individual item.
# if mark >= 50     = Passing condition.
# else              = Handles the opposite condition.
# append()          = Adds an item to a list.
# total_passed += 1 = Counts passing students.
# total += mark     = Adds marks together.
#
# Remember:
#
# total += mark       -> Sum of marks.
# total_passed += 1   -> Number of passing students.


# ==================================================
# 7. BEST WAY ADVICE
# ==================================================

# 1. Use a singular variable name inside a loop:
#    for mark in marks:
#
# 2. Compare individual items, not the entire list.
#
# 3. Use append() when you need to collect matching items.
#
# 4. Use += 1 when counting matching items.
#
# 5. Do not use else when the task asks you to
#    print only matching items.
#
# 6. Keep counting and summing as separate operations.


# ==================================================
# 8. FINAL CHALLENGE
# ==================================================

# Task: Find Failed Students
#
# Set:
# marks = [35, 80, 45, 90, 60, 25]
#
# Requirements:
# 1. Use a for loop.
# 2. Use an if condition.
# 3. Print only marks below 50.
# 4. Store failed marks in a separate list.
# 5. Count the number of failed marks.
#
# Expected Output:
#
# Failed marks: 35, 45, 25
# Total failed: 3
#
# Rules:
# - Use append().
# - Use += 1.
# - Use meaningful variable names.
# - Do not use list comprehensions.
