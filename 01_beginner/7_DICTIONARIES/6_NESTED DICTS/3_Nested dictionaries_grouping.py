# ============================================================
# TASK: GROUP STUDENTS BY COURSE
# Topic: Nested dictionaries + grouping
# ============================================================

students = {
    "Ali": {"course": "Python", "age": 20},
    "Sara": {"course": "Data Science", "age": 22},
    "Ahmed": {"course": "Python", "age": 21},
    "Usman": {"course": "Data Science", "age": 23},
    "Ayesha": {"course": "Python", "age": 19}
}


# ============================================================
# STEP 1: CREATE AN EMPTY DICTIONARY
# ============================================================

course_groups = {}

# This dictionary will store:
#
# {
#     "Python": [...],
#     "Data Science": [...]
# }
#
# Initially:
# course_groups = {}


# ============================================================
# STEP 2: ITERATE THROUGH STUDENT RECORDS
# ============================================================

for name, details in students.items():

    # name    -> student name (outer dictionary key)
    # details -> student's inner dictionary (value)

    print(name, details)


# OUTPUT:
#
# Ali {'course': 'Python', 'age': 20}
# Sara {'course': 'Data Science', 'age': 22}
# Ahmed {'course': 'Python', 'age': 21}
# Usman {'course': 'Data Science', 'age': 23}
# Ayesha {'course': 'Python', 'age': 19}


# ============================================================
# STEP 3: ACCESS EACH STUDENT'S COURSE
# ============================================================

for name, details in students.items():

    course = details["course"]

    print(f"{name} studies {course}")


# OUTPUT:
#
# Ali studies Python
# Sara studies Data Science
# Ahmed studies Python
# Usman studies Data Science
# Ayesha studies Python


# ============================================================
# STEP 4: GROUP STUDENTS USING setdefault() + append()
# ============================================================

course_groups = {}

for name, details in students.items():

    # Extract the course from the nested dictionary.

    course = details["course"]

    # setdefault():
    #
    # If course exists:
    #     Return its existing list.
    #
    # If course does not exist:
    #     Create the key with an empty list.
    #
    # append():
    #     Add the current student's name to that list.

    course_groups.setdefault(course, []).append(name)


# ============================================================
# STEP 5: DISPLAY THE FINAL GROUPED DICTIONARY
# ============================================================

print("\nGROUPED STUDENTS:")

print(course_groups)


# OUTPUT:
#
# GROUPED STUDENTS:
#
# {
#     'Python': ['Ali', 'Ahmed', 'Ayesha'],
#     'Data Science': ['Sara', 'Usman']
# }


# ============================================================
# STEP 6: DISPLAY EACH GROUP CLEARLY
# ============================================================

for course, names in course_groups.items():

    print(f"\nCourse: {course}")

    for name in names:
        print(f"- {name}")


# OUTPUT:
#
# Course: Python
# - Ali
# - Ahmed
# - Ayesha
#
# Course: Data Science
# - Sara
# - Usman


# ============================================================
# PYTHON INTERNAL MECHANICS: HOW GROUPING WORKS
# ============================================================

# Imagine Python processes the loop one student at a time.

course_groups = {}

# ITERATION 1:
#
# name = "Ali"
# details = {"course": "Python", "age": 20}
# course = "Python"
#
# course_groups.setdefault("Python", [])
# Creates:
# {"Python": []}
#
# .append("Ali")
# Result:
# {"Python": ["Ali"]}


# ITERATION 2:
#
# name = "Sara"
# course = "Data Science"
#
# setdefault("Data Science", [])
# Creates a new empty list.
#
# append("Sara")
#
# Result:
# {
#     "Python": ["Ali"],
#     "Data Science": ["Sara"]
# }


# ITERATION 3:
#
# name = "Ahmed"
# course = "Python"
#
# Python already exists.
# setdefault() returns its existing list.
#
# append("Ahmed")
#
# Result:
# {
#     "Python": ["Ali", "Ahmed"],
#     "Data Science": ["Sara"]
# }


# ITERATION 4:
#
# name = "Usman"
# course = "Data Science"
#
# Data Science already exists.
# append("Usman")
#
# Result:
# {
#     "Python": ["Ali", "Ahmed"],
#     "Data Science": ["Sara", "Usman"]
# }


# ITERATION 5:
#
# name = "Ayesha"
# course = "Python"
#
# Python already exists.
# append("Ayesha")
#
# FINAL RESULT:
#
# {
#     "Python": ["Ali", "Ahmed", "Ayesha"],
#     "Data Science": ["Sara", "Usman"]
# }


# ============================================================
# IMPORTANT MINI HINTS
# ============================================================

# 1. .items() gives key-value pairs.
#
# for name, details in students.items():
#     ...
#
# name = "Ali"
# details = {"course": "Python", "age": 20}


# 2. Access nested dictionary values.
#
# details["course"]  -> "Python"
# details["age"]     -> 20


# 3. setdefault() syntax:
#
# dictionary.setdefault(key, default_value)
#
# Example:
#
# groups.setdefault("Python", [])
#
# If "Python" is missing:
#     Creates "Python": []
#
# If "Python" exists:
#     Returns its existing value.


# 4. append() syntax:
#
# list.append(value)
#
# Example:
#
# groups["Python"].append("Ali")
#
# Adds "Ali" to the existing list.


# 5. Understand the complete grouping pattern:
#
# groups.setdefault(group_key, []).append(item)
#
# group_key -> category used to group data
# item      -> element added to that category


# 6. Dictionary keys must be hashable.
#
# Valid:
# groups["Python"] = []
# groups[20] = []
# groups[("Python", 20)] = []
#
# Invalid:
# groups[{"course": "Python"}] = []
#
# A dictionary cannot be used as another dictionary's key.


# ============================================================
# MISTAKES SECTION: YOUR ACTUAL ERRORS
# ============================================================

# ------------------------------------------------------------
# MISTAKE 1: Square brackets with setdefault()
# ------------------------------------------------------------

# YOUR CODE:
#
# main.setdefault[value, []].append(key)

# ERROR:
# TypeError: 'builtin_function_or_method' object is not subscriptable

# WHY?
#
# setdefault is a method.
#
# Square brackets [] are used for indexing.
# Parentheses () are used to call a method.
#
# Python interpreted:
#
# main.setdefault[value, []]
#
# as an attempt to index the method itself.

# CORRECT:
#
# main.setdefault(value, []).append(key)


# ------------------------------------------------------------
# MISTAKE 2: Using the entire nested dictionary as a key
# ------------------------------------------------------------

# YOUR CODE:
#
# for key, value in students.items():
#     main.setdefault(value, []).append(key)

# ERROR:
# TypeError: cannot use 'dict' as a dict key (unhashable type: 'dict')

# WHY?
#
# value contains the complete inner dictionary:
#
# value = {"course": "Python", "age": 20}
#
# Dictionaries are mutable and unhashable.
# Therefore, they cannot be dictionary keys.
#
# You need the course string, not the complete dictionary.

# CORRECT:
#
# for key, value in students.items():
#     course = value["course"]
#     main.setdefault(course, []).append(key)


# ------------------------------------------------------------
# MISTAKE 3: Not extracting the required nested value
# ------------------------------------------------------------

# YOUR APPROACH:
#
# main.setdefault(value, []).append(key)

# THE PROBLEM:
#
# value is the whole inner dictionary.
#
# But your grouping requirement says:
# Group students by course.
#
# Therefore:
#
# value["course"] -> the actual grouping key.

# CORRECT:
#
# course = value["course"]
# main.setdefault(course, []).append(key)


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Memorize this reusable grouping pattern:

# groups = {}

# for item, details in data.items():

#     category = details["category"]

#     groups.setdefault(category, []).append(item)


# Think through these three questions before coding:
#
# 1. WHAT am I grouping by?
#    -> course
#
# 2. WHAT am I adding to each group?
#    -> student name
#
# 3. WHERE should I store each group?
#    -> a dictionary containing lists
#
# This pattern is useful in data analysis for:
# - Grouping employees by department.
# - Grouping products by category.
# - Grouping students by course.
# - Grouping sales records by region.
# - Grouping transactions by payment type.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# Topic: Group employees by department
# ============================================================

employees = {
    "Ali": {"department": "IT", "salary": 50000},
    "Sara": {"department": "HR", "salary": 45000},
    "Ahmed": {"department": "IT", "salary": 60000},
    "Ayesha": {"department": "Finance", "salary": 55000},
    "Usman": {"department": "HR", "salary": 48000},
    "Zara": {"department": "IT", "salary": 65000}
}

# REQUIREMENTS:
#
# 1. Create an empty dictionary named department_groups.
#
# 2. Iterate through employees using .items().
#
# 3. Extract each employee's department.
#
# 4. Group employee names by department.
#
# 5. Use setdefault() and append().
#
# 6. Print the complete grouped dictionary.
#
# 7. Print each department and its employees.
#
# 8. Count the number of employees in each department
#    using len().
#
# 9. Do not hardcode the department names or employee counts.
#
# ============================================================
# END
# ============================================================