# ============================================================
# TASK: UPDATE EMPLOYEE RECORD
# Topic: Dictionary update() Method
# ============================================================

# STEP 1: Create the original employee dictionary.
employee = {
    "name": "Ahmed",
    "role": "Junior Analyst",
    "salary": 45000
}

# STEP 2: Create the promotion dictionary.
promotion = {
    "role": "Senior Analyst",
    "salary": 65000,
    "department": "Analytics"
}

# STEP 3: Merge promotion into employee.
employee.update(promotion)

# STEP 4: Print the updated employee dictionary.
print("Updated Employee:")
print(employee)

# STEP 5: Check the new role and salary.
print("\nNew Role:", employee["role"])
print("New Salary:", employee["salary"])

# STEP 6: Check whether department was added.
print("Department Added:", "department" in employee)

# STEP 7: Print the number of dictionary records.
print("Total Records:", len(employee))


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Updated Employee:
# {
#     'name': 'Ahmed',
#     'role': 'Senior Analyst',
#     'salary': 65000,
#     'department': 'Analytics'
# }
#
# New Role: Senior Analyst
# New Salary: 65000
# Department Added: True
# Total Records: 4


# ============================================================
# HOW PYTHON WORKS INTERNALLY: STEP BY STEP
# ============================================================

# STEP 1: ORIGINAL EMPLOYEE DATA
#
# employee = {
#     "name": "Ahmed",
#     "role": "Junior Analyst",
#     "salary": 45000
# }
#
# Three key-value pairs:
#
# name   -> Ahmed
# role   -> Junior Analyst
# salary -> 45000


# STEP 2: PROMOTION DATA
#
# promotion = {
#     "role": "Senior Analyst",
#     "salary": 65000,
#     "department": "Analytics"
# }
#
# Three key-value pairs:
#
# role       -> Senior Analyst
# salary     -> 65000
# department -> Analytics


# STEP 3: EXECUTE update()
#
# employee.update(promotion)
#
# Python processes the promotion dictionary:
#
# 1. "role" already exists.
#    Replace "Junior Analyst" with "Senior Analyst".
#
# 2. "salary" already exists.
#    Replace 45000 with 65000.
#
# 3. "department" does not exist.
#    Add "department": "Analytics".
#
# FINAL EMPLOYEE:
#
# {
#     "name": "Ahmed",
#     "role": "Senior Analyst",
#     "salary": 65000,
#     "department": "Analytics"
# }


# STEP 4: CHECK THE UPDATED VALUES
#
# employee["role"]
# Returns: 'Senior Analyst'
#
# employee["salary"]
# Returns: 65000
#
# Python retrieves values using their dictionary keys.


# STEP 5: CHECK WHETHER A KEY EXISTS
#
# "department" in employee
#
# Returns: True
#
# The in operator checks dictionary keys by default.
#
# "department" in employee.keys()
# Also returns: True


# STEP 6: COUNT THE DICTIONARY RECORDS
#
# len(employee)
#
# Returns: 4
#
# Why 4?
#
# 1. name
# 2. role
# 3. salary
# 4. department
#
# len() counts top-level key-value pairs.
# It does not count individual characters or nested values.


# ============================================================
# IMPORTANT: update() MODIFIES THE ORIGINAL DICTIONARY
# ============================================================

# Let's inspect the original object after updating.

print("\nEmployee After Update:")
print(employee)

# OUTPUT:
# {
#     'name': 'Ahmed',
#     'role': 'Senior Analyst',
#     'salary': 65000,
#     'department': 'Analytics'
# }

# The variable employee now refers to the updated data.
#
# update() modifies the existing dictionary.
# It does not return a new merged dictionary.

result = employee.update({"location": "Pakistan"})

print("\nUpdate Return Value:", result)
print("Employee:", employee)

# OUTPUT:
# Update Return Value: None
# Employee: {
#     'name': 'Ahmed',
#     'role': 'Senior Analyst',
#     'salary': 65000,
#     'department': 'Analytics',
#     'location': 'Pakistan'
# }

# IMPORTANT:
# update() returns None.
# Do not assign its return value to your employee variable.
#
# WRONG:
# employee = employee.update(promotion)
#
# This would make employee equal to None.
#
# CORRECT:
# employee.update(promotion)


# ============================================================
# YOUR ATTEMPT: REVIEW AND IMPROVEMENTS
# ============================================================

# YOUR CODE:
#
# employee.update(promotion)
# employee
#
# RESULT:
# {'name': 'Ahmed', 'role': 'Senior Analyst',
#  'salary': 65000, 'department': 'Analytics'}
#
# REVIEW:
#
# 1. update() usage: CORRECT.
# 2. Duplicate role replacement: CORRECT.
# 3. Duplicate salary replacement: CORRECT.
# 4. New department insertion: CORRECT.
#
# Your REPL automatically displays the result of:
#
# employee
#
# But inside a Python script, simply writing:
#
# employee
#
# does not display anything.
#
# Use:
#
# print(employee)
#
# This is the main difference between interactive REPL
# output and normal Python script output.


# ============================================================
# MISTAKES: REASONS AND CORRECTED VERSIONS
# ============================================================

# MISTAKE 1: ASSIGNING update() TO THE DICTIONARY
#
# WRONG:
#
# employee = employee.update(promotion)
#
# REASON:
# update() modifies the dictionary in place
# and returns None.
#
# After this statement, employee becomes None.
#
# CORRECT:
#
# employee.update(promotion)
#
# print(employee)


# MISTAKE 2: CONFUSING update() WITH |
#
# update():
#
# employee.update(promotion)
#
# Modifies employee directly.
#
# UNION OPERATOR:
#
# employee_record = employee | promotion
#
# Creates a new outer dictionary.
#
# These operations merge data differently in terms
# of their effect on the original dictionary.


# MISTAKE 3: CHECKING A VALUE INSTEAD OF A KEY
#
# WRONG IF YOU WANT TO CHECK THE KEY:
#
# "Analytics" in employee
#
# This returns False because dictionary membership
# checks keys, not values.
#
# CORRECT:
#
# "department" in employee
#
# Returns True.
#
# To check a value:
#
# "Analytics" in employee.values()
#
# Also returns True.


# MISTAKE 4: CONFUSING RECORDS WITH DICTIONARY VALUES
#
# len(employee)
#
# Returns 4 because there are four top-level keys.
#
# It does not count the number of words, characters,
# or pieces of information inside each value.


# ============================================================
# MINI HINTS: PYTHON LANGUAGE MECHANICS
# ============================================================

# HINT 1: UPDATE ONE VALUE
#
# employee.update({"salary": 70000})
#
# Changes salary to 70000.


# HINT 2: ADD A NEW KEY
#
# employee.update({"location": "Pakistan"})
#
# Adds location if it does not already exist.


# HINT 3: UPDATE MULTIPLE VALUES
#
# employee.update({
#     "role": "Lead Analyst",
#     "salary": 90000
# })
#
# Updates both values.


# HINT 4: DIRECT ASSIGNMENT
#
# employee["salary"] = 70000
#
# Also updates the salary.
#
# update() is especially useful when you have
# multiple key-value pairs to merge.


# HINT 5: CHECK KEY EXISTENCE
#
# "salary" in employee
#
# Returns True or False.


# HINT 6: SAFELY ACCESS A VALUE
#
# employee.get("bonus", 0)
#
# Returns 0 if bonus does not exist.
# Does not add bonus to the dictionary.


# HINT 7: INSPECT THE DICTIONARY
#
# employee.keys()    # Keys
# employee.values()  # Values
# employee.items()   # Key-value pairs
# len(employee)      # Number of key-value pairs


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Use update() when you want to modify an existing dictionary.
#
# 2. Use | when you want a new merged dictionary.
#
# 3. Remember that update() returns None.
#
# 4. Use descriptive dictionary names.
#
# 5. Use in to check whether a key exists.
#
# 6. Use len() to count top-level dictionary records.
#
# 7. After an update, print the dictionary to verify
#    that the expected keys and values were changed.
#
# PROFESSIONAL HABIT:
#
# Before changing data, ask:
#
# - Am I modifying the original dictionary?
# - Am I creating a new dictionary?
# - Which duplicate keys might be overwritten?
# - Which new keys might be added?


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK: UPDATE A STUDENT ACADEMIC RECORD
# Topic: Dictionary update() + Data Verification
# ============================================================

student = {
    "name": "Sara",
    "course": "Computer Science",
    "semester": 2,
    "marks": 76
}

academic_update = {
    "course": "Data Science",
    "semester": 3,
    "marks": 91,
    "status": "Promoted"
}

# REQUIREMENTS:
#
# 1. Use update() to merge academic_update into student.
#
# 2. Print the updated student dictionary.
#
# 3. Print the new course.
#
# 4. Print the new semester and marks.
#
# 5. Check whether "status" exists.
#
# 6. Print the status value using get().
#
# 7. Print the total number of dictionary records.
#
# 8. Print the original student data AFTER updating
#    to confirm that the original dictionary was modified.
#
# RULES:
# - Use update().
# - Use get().
# - Use the in operator.
# - Use len().
# - Do not use the | operator.
#
# GOAL:
# Demonstrate that you understand how update() modifies
# an existing dictionary and handles duplicate keys.
#
# ============================================================