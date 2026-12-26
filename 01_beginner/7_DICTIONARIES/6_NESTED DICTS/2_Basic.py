# ============================================================
# TASK 4: MODIFY NESTED RECORDS
# Topic: Updating nested dictionaries
# ============================================================

employees = {
    "Ali": {
        "role": "Junior Analyst",
        "salary": 45000
    },
    "Sara": {
        "role": "Developer",
        "salary": 65000
    }
}

# STEP 1: Access the outer dictionary using the employee name.
# STEP 2: Access the inner dictionary using the field name.
# STEP 3: Assign a new value to update an existing field.

employees["Ali"]["salary"] = 55000

employees["Sara"]["role"] = "Senior Developer"

# STEP 4: Add new fields using assignment.
# If the key does not exist, Python creates it.

employees["Ali"]["department"] = "Analytics"

employees["Sara"]["experience"] = "2 years"

# STEP 5: Display the updated dictionary.

print("UPDATED EMPLOYEES:")
print(employees)

# OUTPUT:
# UPDATED EMPLOYEES:
# {
#   'Ali': {
#       'role': 'Junior Analyst',
#       'salary': 55000,
#       'department': 'Analytics'
#   },
#   'Sara': {
#       'role': 'Senior Developer',
#       'salary': 65000,
#       'experience': '2 years'
#   }
# }


# ============================================================
# TASK 5: DICTIONARY OF LISTS
# Topic: Accessing and modifying nested lists
# ============================================================

scores = {
    "Math": [90, 85, 92],
    "English": [80, 88, 95],
    "Science": [87, 91, 89]
}

# STEP 1: Access the list belonging to Math.

print("\nMATH SCORES:")
print(scores["Math"])

# STEP 2: Access the first English score.
# Index 0 means the first element.

print("\nFIRST ENGLISH SCORE:")
print(scores["English"][0])

# STEP 3: Access the last Science score.
# Index -1 means the last element.

print("\nLAST SCIENCE SCORE:")
print(scores["Science"][-1])

# STEP 4: Add a value to the Math list.
# append() is a method, so use parentheses ().

scores["Math"].append(95)

# STEP 5: Change the second English score.
# Index 1 means the second element.

scores["English"][1] = 90

# STEP 6: Display the updated dictionary.

print("\nUPDATED SCORES:")
print(scores)

# OUTPUT:
#
# MATH SCORES:
# [90, 85, 92]
#
# FIRST ENGLISH SCORE:
# 80
#
# LAST SCIENCE SCORE:
# 89
#
# UPDATED SCORES:
# {
#   'Math': [90, 85, 92, 95],
#   'English': [80, 90, 95],
#   'Science': [87, 91, 89]
# }


# ============================================================
# TASK 6: CALCULATE SUBJECT AVERAGES
# Topic: Nested lists + iteration
# ============================================================

subject_scores = {
    "Math": [90, 85, 92, 88],
    "English": [80, 88, 95, 84],
    "Science": [87, 91, 89, 93]
}

# STEP 1: Create an empty dictionary.
# We will store each subject's average here.

subject_averages = {}

# STEP 2: Iterate through the dictionary.
#
# .items() gives us two things:
# key   = subject name
# value = list of marks

for subject, marks in subject_scores.items():

    # STEP 3: Calculate the average.
    #
    # sum(marks) adds all marks.
    # len(marks) counts how many marks exist.
    # Division calculates the average.

    average = sum(marks) / len(marks)

    # STEP 4: Store the result.
    #
    # The subject becomes the new dictionary key.
    # The calculated average becomes its value.

    subject_averages[subject] = average

    # STEP 5: Display the result to two decimal places.
    #
    # :.2f is a formatting instruction.
    # It displays exactly two digits after the decimal.

    print(f"{subject}: {average:.2f}")


# STEP 6: Display the complete averages dictionary.

print("\nSUBJECT AVERAGES DICTIONARY:")
print(subject_averages)

# OUTPUT:
#
# Math: 88.75
# English: 86.75
# Science: 90.00
#
# SUBJECT AVERAGES DICTIONARY:
# {
#   'Math': 88.75,
#   'English': 86.75,
#   'Science': 90.0
# }


# ============================================================
# TASK 7: ANALYZE STUDENT RECORDS
# Topic: Nested dictionaries + conditions + calculations
# ============================================================

students = {
    "Ali": {"marks": 85, "attendance": 90},
    "Sara": {"marks": 95, "attendance": 98},
    "Ahmed": {"marks": 42, "attendance": 70},
    "Usman": {"marks": 78, "attendance": 85}
}

# STEP 1: Create variables for calculations.

total_marks = 0
passing_students = 0

# STEP 2: Iterate through all student records.
#
# enumerate() provides a number for each student.
# .items() provides the student's name and record.

print("STUDENT RECORDS:")

for index, (name, record) in enumerate(students.items(), start=1):

    # Extract the nested values.

    marks = record["marks"]
    attendance = record["attendance"]

    # Add this student's marks to the running total.

    total_marks += marks

    # Display the student's complete record.

    print(f"{index}. {name}: Marks = {marks}, Attendance = {attendance}%")

    # STEP 3: Check passing condition.

    if marks >= 50:
        print(f"   Status: PASS")

        # Increase the passing count by one.

        passing_students += 1

    else:
        print(f"   Status: FAIL")

    # STEP 4: Check attendance condition.
    #
    # This is a separate if statement because
    # passing marks and attendance are independent conditions.

    if attendance >= 90:
        print("   Attendance: Excellent")
    else:
        print("   Attendance: Below 90%")

# STEP 5: Calculate average marks.
#
# sum of all marks / number of students

average_marks = total_marks / len(students)

# STEP 6: Display final analysis.

print("\nFINAL ANALYSIS:")

print(f"Total students: {len(students)}")
print(f"Total marks: {total_marks}")
print(f"Average marks: {average_marks:.2f}")
print(f"Passing students: {passing_students}")


# OUTPUT:
#
# STUDENT RECORDS:
# 1. Ali: Marks = 85, Attendance = 90%
#    Status: PASS
#    Attendance: Excellent
#
# 2. Sara: Marks = 95, Attendance = 98%
#    Status: PASS
#    Attendance: Excellent
#
# 3. Ahmed: Marks = 42, Attendance = 70%
#    Status: FAIL
#    Attendance: Below 90%
#
# 4. Usman: Marks = 78, Attendance = 85%
#    Status: PASS
#    Attendance: Below 90%
#
# FINAL ANALYSIS:
# Total students: 4
# Total marks: 300
# Average marks: 75.00
# Passing students: 3


# ============================================================
# PYTHON INTERNAL MECHANICS: IMPORTANT MINI HINTS
# ============================================================

# 1. Nested dictionary access:
#
# students["Ali"]["marks"]
#
# Python works from left to right:
# First:  students["Ali"]       -> inner dictionary
# Second: ["marks"]             -> integer 85


# 2. Nested list access:
#
# scores["Math"][0]
#
# First:  scores["Math"]        -> [90, 85, 92]
# Second: [0]                   -> 90


# 3. Assignment vs function calls:
#
# dictionary["key"] = value     -> assignment
# print(value)                  -> function call
# list.append(value)            -> method call
#
# Assignment does not belong inside print().
#
# Correct:
# employees["Ali"]["salary"] = 55000
# print(employees["Ali"]["salary"])


# 4. Method parentheses vs indexing:
#
# append(95) -> call the append method
# [95]       -> access an element at index 95
#
# Correct:
# scores["Math"].append(95)


# 5. Iterating through dictionary items:
#
# for key, value in dictionary.items():
#     ...
#
# key   -> dictionary key
# value -> dictionary value
#
# The variable names are your choice:
# for subject, marks in subject_scores.items():
#     ...


# 6. Average calculation:
#
# average = sum(marks) / len(marks)
#
# sum() -> adds numeric values
# len() -> counts elements
#
# Do not use len() on an individual integer.


# 7. Running totals:
#
# total = 0
#
# for number in numbers:
#     total += number
#
# Each iteration adds the next number to the existing total.


# 8. Counting matching records:
#
# count = 0
#
# for student in students:
#     if condition:
#         count += 1
#
# This counts records that satisfy the condition.


# 9. Formatting decimal values:
#
# average = 88.75
#
# print(f"{average:.2f}")
#
# Output: 88.75
#
# Remember:
# :.2f belongs inside an f-string expression.


# ============================================================
# MISTAKES SECTION: YOUR ACTUAL ERRORS
# ============================================================

# ------------------------------------------------------------
# TASK 4 MISTAKE 1: Assignment inside print()
# ------------------------------------------------------------

# YOUR CODE:
# print(employees["Ali"]["salary"] = 55000)

# ERROR:
# SyntaxError: expression cannot contain assignment

# REASON:
# = changes a variable or dictionary value.
# print() expects an expression to display.

# CORRECT:
employees["Ali"]["salary"] = 55000
print(employees["Ali"]["salary"])


# ------------------------------------------------------------
# TASK 4 MISTAKE 2: Capitalization in dictionary keys
# ------------------------------------------------------------

# YOUR CODE:
# employees["Ali"]["Department"] = "A"

# This is valid Python, but it creates a key named
# "Department", not "department".

# Dictionary keys are case-sensitive.

# For consistency, use:
employees["Ali"]["department"] = "Analytics"


# ------------------------------------------------------------
# TASK 5 MISTAKE 1: append with square brackets
# ------------------------------------------------------------

# YOUR CODE:
# scores["Math"].append[95]

# ERROR:
# TypeError: 'builtin_function_or_method' object is not subscriptable

# REASON:
# append is a method.
# Square brackets are for indexing.
# Parentheses are for calling methods.

# CORRECT:
scores["Math"].append(95)


# ------------------------------------------------------------
# TASK 5 MISTAKE 2: Using add() on a list
# ------------------------------------------------------------

# YOUR CODE:
# scores["Math"].add[95]

# ERROR:
# AttributeError: 'list' object has no attribute 'add'

# REASON:
# add() is a set method, not a list method.

# Remember:
# List -> append()
# Set  -> add()

# CORRECT:
scores["Math"].append(95)


# ------------------------------------------------------------
# TASK 6 MISTAKE 1: Calling a dictionary like a function
# ------------------------------------------------------------

# YOUR CODE:
# subject_scores().items()

# ERROR:
# TypeError: 'dict' object is not callable

# REASON:
# subject_scores is already a dictionary.
# Parentheses after a variable attempt to call it.

# CORRECT:
subject_scores.items()


# ------------------------------------------------------------
# TASK 6 MISTAKE 2: Typing a decimal format incorrectly
# ------------------------------------------------------------

# YOUR CODE:
# print(average.2f)
# print(average:.2f)

# ERROR:
# SyntaxError

# REASON:
# :.2f is not a standalone Python expression.
# It is a formatting instruction inside an f-string.

# CORRECT:
average = 88.75
print(f"Average: {average:.2f}")


# ------------------------------------------------------------
# TASK 6 MISTAKE 3: Variable name mismatch
# ------------------------------------------------------------

# YOUR CODE:
# averge = sum(value) / len(value)
# print(f"{key}: {average:.2f}")

# ERROR:
# NameError: name 'average' is not defined

# REASON:
# You created a variable named "averge"
# but tried to use "average".

# Python treats these as two different names.

# CORRECT:
average = sum(value) / len(value)
print(f"{key}: {average:.2f}")


# ------------------------------------------------------------
# TASK 6 MISTAKE 4: Using an undefined variable
# ------------------------------------------------------------

# YOUR CODE:
# print(f"{subject}: {average:.2f}")

# ERROR:
# NameError: name 'subject' is not defined

# REASON:
# Your loop variable was named "key", not "subject".

# CORRECT OPTION 1:
for key, value in subject_scores.items():
    average = sum(value) / len(value)
    print(f"{key}: {average:.2f}")

# CORRECT OPTION 2:
for subject, marks in subject_scores.items():
    average = sum(marks) / len(marks)
    print(f"{subject}: {average:.2f}")


# ------------------------------------------------------------
# TASK 7 MISTAKE 1: Confusing marks with a list
# ------------------------------------------------------------

# YOUR CODE:
# len(value["marks"])

# ERROR:
# TypeError: object of type 'int' has no len()

# REASON:
# value["marks"] is an integer, such as 85.
# len() counts elements in collections.
# An integer is not a collection.

# CORRECT:
total_marks = 0

for name, record in students.items():
    total_marks += record["marks"]

average_marks = total_marks / len(students)

print(f"Average: {average_marks:.2f}")


# ------------------------------------------------------------
# TASK 7 MISTAKE 2: Incorrect use of sum()
# ------------------------------------------------------------

# YOUR CODE:
# sum(value["marks"] / len(value["marks"]))

# REASON:
# You are trying to calculate the average of one integer.
# sum() expects an iterable, such as a list of numbers.

# For one student's marks:
# marks = value["marks"]

# For all students:
# total_marks = sum(
#     record["marks"] for record in students.values()
# )

# Then:
# average_marks = total_marks / len(students)


# ------------------------------------------------------------
# TASK 7 MISTAKE 3: Using elif for independent conditions
# ------------------------------------------------------------

# YOUR CODE:
# if value["marks"] >= 50:
#     print("PASS")
# elif value["attendance"] >= 90:
#     print("Good attendance")

# REASON:
# elif runs only when the previous if condition is False.

# Example:
# Sara has marks 95 and attendance 98.
# Her marks condition is True.
# Python skips the elif condition.

# CORRECT:
if value["marks"] >= 50:
    print("PASS")

if value["attendance"] >= 90:
    print("Good attendance")


# ------------------------------------------------------------
# TASK 7 MISTAKE 4: Counting with an undefined function
# ------------------------------------------------------------

# YOUR CODE:
# print(count(value["marks"]))

# ERROR:
# NameError: name 'count' is not defined

# REASON:
# count() is not a built-in function for counting
# matching dictionary records.

# CORRECT:
passing_students = 0

for record in students.values():
    if record["marks"] >= 50:
        passing_students += 1

print(passing_students)


# ------------------------------------------------------------
# TASK 7 MISTAKE 5: Missing closing parentheses
# ------------------------------------------------------------

# YOUR CODE:
# print("average", sum(value["marks"] / len(value["marks"])

# ERROR:
# SyntaxError: '(' was never closed

# REASON:
# Every opening parenthesis needs a matching closing one.

# MINI HINT:
# When writing nested function calls,
# check the opening and closing parentheses carefully.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Understand the data structure before writing code.
#
# Dictionary:
# {"Ali": {"marks": 85}}
#
# List:
# {"Math": [90, 85, 92]}
#
# 2. Extract nested values into meaningful variables.
#
# marks = record["marks"]
# attendance = record["attendance"]
#
# This makes conditions and calculations easier to read.
#
# 3. Keep separate calculations separate:
#
# total_marks = 0
# passing_students = 0
#
# 4. Use independent if statements for independent conditions.
#
# 5. Use .items() when you need both keys and values.
#
# 6. Test one small step before writing the complete program.
#
# 7. In the Python REPL, a completed statement executes
# immediately. For a multi-line loop, maintain consistent
# indentation and press Enter on a blank line to finish it.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# Topic: Student Performance Analysis
# ============================================================

# DATA:

test_students = {
    "Ayesha": {"marks": [85, 90, 95], "attendance": 96},
    "Bilal": {"marks": [45, 50, 55], "attendance": 82},
    "Hassan": {"marks": [70, 75, 80], "attendance": 91},
    "Zara": {"marks": [92, 88, 96], "attendance": 98}
}

# REQUIREMENTS:
#
# 1. Create an empty dictionary called student_results.
#
# 2. Iterate through test_students using .items().
#
# 3. Calculate each student's average marks.
#
# 4. Store each student's average in student_results.
#
# 5. Print students whose average marks are >= 50.
#
# 6. Print students whose attendance is >= 90.
#
# 7. Count the total passing students.
#
# 8. Calculate the overall average of all students'
#    individual average marks.
#
# 9. Display every student's average to two decimal places.
#
# 10. Print the final student_results dictionary.
#
# IMPORTANT:
# Use a running total and a counter where appropriate.
# Do not hardcode the answers.
#
# ============================================================
# END
# ============================================================