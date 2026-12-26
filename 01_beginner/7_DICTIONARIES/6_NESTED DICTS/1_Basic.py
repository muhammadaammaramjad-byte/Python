# ============================================================
# PYTHON INTERMEDIATE PRACTICE
# TOPIC: NESTED DICTIONARIES
# ============================================================


# ============================================================
# TASK 1: INSPECT USER PROFILES
# Topic: Dictionary of dictionaries
# ============================================================

users = {
    "alice": {"age": 25, "city": "Multan"},
    "bob": {"age": 28, "city": "Lahore"},
    "sara": {"age": 22, "city": "Karachi"}
}

# 1. Print the complete dictionary.

print("TASK 1: USER PROFILES")
print(users)

# 2. Count the users.

print("\nTotal Users:", len(users))

# 3. Print Alice's complete profile.

print("Alice's Profile:", users["alice"])

# 4. Print Bob's age.

print("Bob's Age:", users["bob"]["age"])

# 5. Print Sara's city.

print("Sara's City:", users["sara"]["city"])


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

"""
TASK 1: USER PROFILES
{'alice': {'age': 25, 'city': 'Multan'},
 'bob': {'age': 28, 'city': 'Lahore'},
 'sara': {'age': 22, 'city': 'Karachi'}}

Total Users: 3
Alice's Profile: {'age': 25, 'city': 'Multan'}
Bob's Age: 28
Sara's City: Karachi
"""


# ------------------------------------------------------------
# HOW NESTED ACCESS WORKS INTERNALLY
# ------------------------------------------------------------

# Consider:
#
# users["bob"]["age"]
#
# STEP 1:
# Python evaluates users["bob"].
#
# Result:
# {"age": 28, "city": "Lahore"}
#
# STEP 2:
# Python accesses ["age"] inside that dictionary.
#
# Result:
# 28
#
# STEP 3:
# print() displays the result.
#
# VISUAL STRUCTURE:
#
# users
#   |
#   +-- "alice"
#   |      |
#   |      +-- "age"  -> 25
#   |      +-- "city" -> "Multan"
#   |
#   +-- "bob"
#   |      |
#   |      +-- "age"  -> 28
#   |      +-- "city" -> "Lahore"
#   |
#   +-- "sara"
#          |
#          +-- "age"  -> 22
#          +-- "city" -> "Karachi"
#
# Remember:
# First [] accesses the outer dictionary.
# Second [] accesses the inner dictionary.


# ============================================================
# TASK 2: ACCESS NESTED VALUES
# Topic: Multiple dictionary keys
# ============================================================

employees = {
    "Ali": {
        "role": "Data Analyst",
        "salary": 50000,
        "department": "Analytics"
    },
    "Sara": {
        "role": "ML Engineer",
        "salary": 80000,
        "department": "AI"
    }
}

print("\nTASK 2: EMPLOYEE INFORMATION")

# 1. Ali's role.

ali_role = employees["Ali"]["role"]
print("Ali's Role:", ali_role)

# 2. Sara's salary.

sara_salary = employees["Sara"]["salary"]
print("Sara's Salary:", sara_salary)

# 3. Ali's department.

ali_department = employees["Ali"]["department"]
print("Ali's Department:", ali_department)


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

"""
TASK 2: EMPLOYEE INFORMATION
Ali's Role: Data Analyst
Sara's Salary: 80000
Ali's Department: Analytics
"""


# ------------------------------------------------------------
# HOW PYTHON WORKS INTERNALLY
# ------------------------------------------------------------

# Example:
#
# employees["Ali"]["role"]
#
# Outer dictionary:
# employees
#
# Outer key:
# "Ali"
#
# Inner dictionary:
# {
#     "role": "Data Analyst",
#     "salary": 50000,
#     "department": "Analytics"
# }
#
# Inner key:
# "role"
#
# Final result:
# "Data Analyst"
#
# You can also split the operation into steps:

ali_profile = employees["Ali"]

ali_role_again = ali_profile["role"]

print("\nSTEP-BY-STEP ACCESS")
print("Complete Profile:", ali_profile)
print("Extracted Role:", ali_role_again)

# This is equivalent to:
# employees["Ali"]["role"]


# ============================================================
# TASK 3: SAFE NESTED ACCESS
# Topic: get() + nested dictionaries
# ============================================================

users = {
    "alice": {"age": 25, "city": "Multan"},
    "bob": {"age": 28}
}

print("\nTASK 3: SAFE NESTED ACCESS")

# 1. Safely retrieve Alice's age.

alice_age = users.get("alice", {}).get("age", "N/A")

print("Alice's Age:", alice_age)

# 2. Safely retrieve Alice's email.

alice_email = users.get("alice", {}).get("email", "N/A")

print("Alice's Email:", alice_email)

# 3. Safely retrieve Bob's city.

bob_city = users.get("bob", {}).get("city", "Unknown")

print("Bob's City:", bob_city)

# 4. Safely retrieve Charlie's age.

charlie_age = users.get("charlie", {}).get("age", "N/A")

print("Charlie's Age:", charlie_age)


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

"""
TASK 3: SAFE NESTED ACCESS
Alice's Age: 25
Alice's Email: N/A
Bob's City: Unknown
Charlie's Age: N/A
"""


# ------------------------------------------------------------
# HOW CHAINED get() WORKS INTERNALLY
# ------------------------------------------------------------

# Example:
#
# users.get("alice", {}).get("age", "N/A")
#
# STEP 1:
# users.get("alice", {})
#
# Does "alice" exist?
# YES.
#
# Returns:
# {"age": 25, "city": "Multan"}
#
# STEP 2:
# .get("age", "N/A")
#
# Does "age" exist?
# YES.
#
# Returns:
# 25
#
# FINAL RESULT:
# 25
#
# ------------------------------------------------------------
# WHAT IF THE USER DOES NOT EXIST?
#
# users.get("charlie", {})
#
# Does "charlie" exist?
# NO.
#
# Returns the default:
# {}
#
# STEP 2:
# {}.get("age", "N/A")
#
# Does "age" exist?
# NO.
#
# Returns:
# "N/A"
#
# FINAL RESULT:
# "N/A"
#
# ------------------------------------------------------------
# WHAT IF THE INNER KEY DOES NOT EXIST?
#
# users.get("alice", {}).get("email", "N/A")
#
# Alice exists, so Python gets her inner dictionary.
# Email does not exist.
#
# Returns:
# "N/A"


# ============================================================
# ADDITIONAL: NORMAL ACCESS VS SAFE ACCESS
# ============================================================

# NORMAL ACCESS:
#
# users["alice"]["age"]
#
# If the outer or inner key is missing:
# KeyError
#
# SAFE ACCESS:
#
# users.get("alice", {}).get("age", "N/A")
#
# If the outer or inner key is missing:
# Returns the supplied default.
#
# IMPORTANT:
# get() protects against missing dictionary keys.
# It does not automatically protect against every possible
# unexpected data type or malformed nested structure.


# ============================================================
# YOUR MISTAKES: REASONS + CORRECTED CODE
# ============================================================

# ------------------------------------------------------------
# MISTAKE 1: WRONG NESTED KEY ORDER
# ------------------------------------------------------------

# Your incorrect code:
#
# print(users["age"]["city"])
#
# ERROR:
# KeyError: 'age'
#
# WHY?
#
# Your dictionary structure is:
#
# users = {
#     "alice": {"age": 25, "city": "Multan"}
# }
#
# The outer keys are:
# "alice", "bob", "sara"
#
# "age" is an inner key, not an outer key.
#
# Python first searches for "age" directly inside users.
# It cannot find it.
#
# CORRECT:
#
# print(users["alice"]["city"])
#
# Or:
#
# print(users["alice"]["age"])


# ------------------------------------------------------------
# MISTAKE 2: VARIABLE NAME TYPO
# ------------------------------------------------------------

# Your incorrect code:
#
# print(emplyees["Ali"]["role"])
#
# ERROR:
# NameError: name 'emplyees' is not defined
#
# WHY?
#
# You created:
# employees
#
# But attempted to access:
# emplyees
#
# Python treats these as different variable names.
#
# CORRECT:
#
# print(employees["Ali"]["role"])


# ------------------------------------------------------------
# MISTAKE 3: MISSPELLING AN OUTER KEY
# ------------------------------------------------------------

# Your incorrect code:
#
# print(employees["Sare"]["salary"])
#
# ERROR:
# KeyError: 'Sare'
#
# WHY?
#
# Your outer dictionary contains:
# "Ali"
# "Sara"
#
# But you typed:
# "Sare"
#
# CORRECT:
#
# print(employees["Sara"]["salary"])


# ------------------------------------------------------------
# MISTAKE 4: USING get() AFTER AN INVALID ACCESS
# ------------------------------------------------------------

# Your incorrect code:
#
# print(employees["Sare"].get("salary"))
#
# ERROR:
# KeyError: 'Sare'
#
# WHY?
#
# Python evaluates this from left to right:
#
# STEP 1:
# employees["Sare"]
#
# The key does not exist.
# Python raises KeyError immediately.
#
# STEP 2:
# .get("salary")
#
# This never executes.
#
# CORRECT SAFE VERSION:
#
# print(
#     employees.get("Sare", {}).get("salary", "N/A")
# )
#
# OUTPUT:
# N/A
#
# IMPORTANT:
# Calling get() on the outer dictionary first
# protects the outer lookup.


# ------------------------------------------------------------
# MISTAKE 5: USING THE WRONG DICTIONARY
# ------------------------------------------------------------

# Your incorrect code:
#
# print(employees["alice"]["age"])
#
# ERROR:
# KeyError: 'alice'
#
# WHY?
#
# employees contains:
# "Ali" and "Sara"
#
# users contains:
# "alice" and "bob"
#
# You used the wrong dictionary for the requested data.
#
# CORRECT:
#
# print(users["alice"]["age"])
#
# OUTPUT:
# 25


# ------------------------------------------------------------
# MISTAKE 6: EXPECTING get() TO RETURN "N/A" AUTOMATICALLY
# ------------------------------------------------------------

# Your code:
#
# print(users["alice"].get("email"))
#
# OUTPUT:
# None
#
# WHY?
#
# get() returns None when the key is missing
# and you do not provide another default.
#
# CORRECT:
#
# print(users["alice"].get("email", "N/A"))
#
# OUTPUT:
# N/A


# ============================================================
# MINI PYTHON HINTS
# ============================================================

# HINT 1: CHECK THE OUTER KEYS
#
# print(users.keys())
#
# This displays the first-level keys.


# HINT 2: INSPECT ONE PROFILE
#
# print(users["alice"])
#
# This displays the complete inner dictionary.


# HINT 3: INSPECT INNER KEYS
#
# print(users["alice"].keys())
#
# This displays Alice's inner dictionary keys.


# HINT 4: ACCESS A NESTED VALUE
#
# print(users["alice"]["age"])


# HINT 5: SAFE ACCESS
#
# print(users.get("alice", {}).get("age", "N/A"))


# HINT 6: CHECK THE DATA TYPE
#
# print(type(users))
# print(type(users["alice"]))
#
# Both are dictionaries.


# HINT 7: STORE THE INNER DICTIONARY FIRST
#
# profile = users["alice"]
# print(profile["city"])
#
# This is useful when accessing multiple values
# from the same profile.


# HINT 8: REMEMBER THE DIFFERENCE
#
# users["alice"]
# -> Complete inner dictionary
#
# users["alice"]["age"]
# -> One value from that dictionary
#
# users.get("alice", {})
# -> Inner dictionary or an empty dictionary
#
# users.get("alice", {}).get("age", "N/A")
# -> Inner value or a default


# ============================================================
# BEST WAY ADVICE
# ============================================================

# When working with nested dictionaries:
#
# STEP 1:
# Print the complete dictionary.
#
# STEP 2:
# Identify the outer keys.
#
# STEP 3:
# Print one inner dictionary.
#
# STEP 4:
# Identify the inner keys.
#
# STEP 5:
# Access the required value.
#
# STEP 6:
# Use chained get() when missing keys are possible.
#
# PROFESSIONAL HABIT:
#
# Instead of immediately writing:
#
# users["alice"]["age"]
#
# First inspect:
#
# print(users)
# print(users.keys())
# print(users["alice"])
#
# Understanding the structure prevents incorrect lookups.
#
# Remember:
#
# []       -> Direct access; missing key raises KeyError.
# get()    -> Safe key lookup; missing key returns default.
# len()    -> Counts top-level dictionary entries.
# type()   -> Checks the object's data type.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK: STUDENT PROFILE DATA ANALYZER
#
# Given:

students = {
    "Ali": {
        "age": 20,
        "course": "Data Science",
        "marks": {"Python": 85, "SQL": 90}
    },
    "Sara": {
        "age": 22,
        "course": "Computer Science",
        "marks": {"Python": 95, "SQL": 88}
    },
    "Ahmed": {
        "age": 21,
        "course": "Data Science",
        "marks": {"Python": 72, "SQL": 65}
    }
}

# REQUIREMENTS:
#
# 1. Print the complete students dictionary.
#
# 2. Print the total number of students.
#
# 3. Print Sara's complete profile.
#
# 4. Retrieve Ali's Python marks.
#
# 5. Retrieve Ahmed's course.
#
# 6. Safely retrieve Sara's email with default "N/A".
#
# 7. Safely retrieve Ahmed's Statistics marks
#    with default 0.
#
# 8. Safely retrieve Charlie's age with default "Unknown".
#
# 9. Store Sara's profile in a variable called sara_profile.
#    Then retrieve her SQL marks using that variable.
#
# RULES:
# - Use nested dictionary access.
# - Use chained get() for requirements 6, 7, and 8.
# - Use descriptive variable names.
# - Print every answer with a meaningful label.
#
# THINK:
#
# How many dictionary levels exist before Python marks?
#
# Example:
#
# students["Ali"]["marks"]["Python"]
#
# Outer key -> "Ali"
# Second-level key -> "marks"
# Third-level key -> "Python"
#
# Complete the task independently.