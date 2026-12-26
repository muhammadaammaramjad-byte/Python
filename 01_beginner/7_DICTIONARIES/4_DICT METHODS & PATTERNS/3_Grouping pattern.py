# ============================================================
# TASK: EMPLOYEE DEPARTMENT GROUPING
# Topic: Dictionary Grouping Pattern
# ============================================================

# STEP 1: Create the employee records.
employees = [
    ("Ali", "IT"),
    ("Sara", "HR"),
    ("Ahmed", "IT"),
    ("Usman", "Finance"),
    ("Ayesha", "HR"),
    ("Hamza", "Finance")
]

# STEP 2: Create an empty dictionary.
departments = {}

# STEP 3: Iterate through employee records.
for name, department in employees:

    # setdefault():
    # If department exists, return its existing list.
    # If department does not exist, create it with [].

    departments.setdefault(department, []).append(name)

# STEP 4: Print the final grouped dictionary.
print("Employee Groups:")
print(departments)

# STEP 5: Display each department separately.
print("\nDepartment Details:")

for department, employee_names in departments.items():
    print(f"{department}: {employee_names}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Employee Groups:
# {
#     'IT': ['Ali', 'Ahmed'],
#     'HR': ['Sara', 'Ayesha'],
#     'Finance': ['Usman', 'Hamza']
# }
#
# Department Details:
# IT: ['Ali', 'Ahmed']
# HR: ['Sara', 'Ayesha']
# Finance: ['Usman', 'Hamza']


# ============================================================
# HOW PYTHON WORKS INTERNALLY: STEP BY STEP
# ============================================================

# First, Python creates:
#
# departments = {}
#
# Current dictionary:
# {}

# ------------------------------------------------------------
# ITERATION 1
# ------------------------------------------------------------

# Current employee:
# ("Ali", "IT")
#
# Tuple unpacking:
# name = "Ali"
# department = "IT"
#
# Execute:
# departments.setdefault("IT", []).append("Ali")
#
# "IT" does not exist.
# setdefault() creates:
# {'IT': []}
#
# append("Ali") adds the employee name.
#
# Result:
# {'IT': ['Ali']}

# ------------------------------------------------------------
# ITERATION 2
# ------------------------------------------------------------

# Current employee:
# ("Sara", "HR")
#
# name = "Sara"
# department = "HR"
#
# "HR" does not exist.
# setdefault() creates:
# {'IT': ['Ali'], 'HR': []}
#
# append("Sara") adds the name.
#
# Result:
# {'IT': ['Ali'], 'HR': ['Sara']}

# ------------------------------------------------------------
# ITERATION 3
# ------------------------------------------------------------

# Current employee:
# ("Ahmed", "IT")
#
# name = "Ahmed"
# department = "IT"
#
# "IT" already exists.
# setdefault() returns the existing list:
# ['Ali']
#
# append("Ahmed") modifies that same list.
#
# Result:
# {'IT': ['Ali', 'Ahmed'], 'HR': ['Sara']}

# ------------------------------------------------------------
# ITERATION 4
# ------------------------------------------------------------

# Current employee:
# ("Usman", "Finance")
#
# "Finance" does not exist.
# A new list is created.
#
# Result:
# {
#     'IT': ['Ali', 'Ahmed'],
#     'HR': ['Sara'],
#     'Finance': ['Usman']
# }

# ------------------------------------------------------------
# ITERATION 5
# ------------------------------------------------------------

# Current employee:
# ("Ayesha", "HR")
#
# "HR" already exists.
# append("Ayesha") adds another name.
#
# Result:
# {
#     'IT': ['Ali', 'Ahmed'],
#     'HR': ['Sara', 'Ayesha'],
#     'Finance': ['Usman']
# }

# ------------------------------------------------------------
# ITERATION 6
# ------------------------------------------------------------

# Current employee:
# ("Hamza", "Finance")
#
# "Finance" already exists.
# append("Hamza") adds another name.
#
# FINAL RESULT:
#
# {
#     'IT': ['Ali', 'Ahmed'],
#     'HR': ['Sara', 'Ayesha'],
#     'Finance': ['Usman', 'Hamza']
# }


# ============================================================
# UNDERSTANDING setdefault() AND append()
# ============================================================

# METHOD 1: setdefault()

example = {}

result = example.setdefault("IT", [])

print(result)
print(example)

# OUTPUT:
# []
# {'IT': []}

# Explanation:
# "IT" was missing.
# Python inserted "IT": [].
# setdefault() returned the newly created list.


# METHOD 2: append()

result.append("Ali")

print(result)
print(example)

# OUTPUT:
# ['Ali']
# {'IT': ['Ali']}

# Explanation:
# result refers to the same list stored inside example.
# append() modifies that list in place.


# METHOD 3: EXISTING KEY

existing_result = example.setdefault("IT", [])

print(existing_result)

# OUTPUT:
# ['Ali']

# Explanation:
# "IT" already exists.
# Python returns its existing list.
# It does not replace the list with a new empty list.


# IMPORTANT:
# setdefault(key, default) returns a value.
# append(value) modifies a list.
#
# Combined:
# dictionary.setdefault(key, []).append(value)
#
# 1. Find or create a key.
# 2. Get its list.
# 3. Add an item to that list.


# ============================================================
# YOUR MISTAKES: REASONS AND CORRECTED VERSIONS
# ============================================================

# MISTAKE 1: USING THE COMPLETE TUPLE AS THE DICTIONARY KEY
#
# Your code:
#
# depart = {}
#
# for emp in employees:
#     depart[emp] = depart.get(emp, 0) + 1
#
# OUTPUT:
#
# {
#     ('Ali', 'IT'): 1,
#     ('Sara', 'HR'): 1,
#     ('Ahmed', 'IT'): 1,
#     ('Usman', 'Finance'): 1,
#     ('Ayesha', 'HR'): 1,
#     ('Hamza', 'Finance'): 1
# }
#
# REASON:
#
# for emp in employees:
#
# Each emp contains the entire tuple:
# emp = ("Ali", "IT")
#
# Therefore:
# depart[emp]
#
# Uses the entire tuple as a dictionary key.
# Every employee tuple is different, so each gets count 1.
#
# This is a counting pattern, not a grouping pattern.
#
# CORRECT:
#
# for name, department in employees:
#     departments.setdefault(department, []).append(name)
#
# WHY IT WORKS:
# name = employee name
# department = department name
#
# Group using department.
# Store name inside that department's list.


# MISTAKE 2: CONFUSING COUNTING AND GROUPING
#
# COUNTING:
#
# counts[item] = counts.get(item, 0) + 1
#
# Example:
# {'IT': 2, 'HR': 2, 'Finance': 2}
#
# GROUPING:
#
# groups.setdefault(key, []).append(item)
#
# Example:
# {
#     'IT': ['Ali', 'Ahmed'],
#     'HR': ['Sara', 'Ayesha'],
#     'Finance': ['Usman', 'Hamza']
# }
#
# Counting stores a number.
# Grouping stores a list of related records.


# MISTAKE 3: NOT UNPACKING THE TUPLE
#
# Your first attempt:
#
# for emp in employees:
#
# This is valid, but emp represents the entire tuple.
#
# Alternative:
#
# for emp in employees:
#     name = emp[0]
#     department = emp[1]
#
#     departments.setdefault(department, []).append(name)
#
# This works too.
#
# BETTER FOR THIS TASK:
#
# for name, department in employees:
#
# Python unpacks the two tuple values directly.
# This makes the code shorter and easier to read.


# ============================================================
# MINI HINTS: PYTHON LANGUAGE MECHANICS
# ============================================================

# HINT 1: TUPLE UNPACKING
#
# employee = ("Ali", "IT")
# name, department = employee
#
# Python assigns:
# name = "Ali"
# department = "IT"
#
# The number of variables must match the number of values.


# HINT 2: DICTIONARY KEYS AND VALUES
#
# departments = {
#     "IT": ["Ali", "Ahmed"],
#     "HR": ["Sara", "Ayesha"]
# }
#
# departments.keys()
# Returns department names.
#
# departments.values()
# Returns employee lists.
#
# departments.items()
# Returns key-value pairs.


# HINT 3: LOOP THROUGH GROUPS
#
# for department, names in departments.items():
#     print(department, names)
#
# .items() provides pairs.
# Python unpacks each pair into two variables.


# HINT 4: LIST APPEND
#
# names = []
# names.append("Ali")
# names.append("Ahmed")
#
# print(names)
#
# OUTPUT:
# ['Ali', 'Ahmed']
#
# append() adds one item to the end of a list.
# It modifies the existing list.


# HINT 5: LIST LENGTH
#
# len(departments)
# Returns the number of departments: 3.
#
# len(departments["IT"])
# Returns the number of IT employees: 2.
#
# len(employees)
# Returns the total number of employee records: 6.


# HINT 6: SETDEFAULT VERSUS GET
#
# data = {}
#
# data.get("IT", [])
# Returns [] but does not insert "IT".
#
# data.setdefault("IT", [])
# Returns [] and inserts "IT": [].
#
# This difference matters when building groups.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. First identify the GROUPING KEY.
#    Here, the grouping key is department.
#
# 2. Identify the VALUE to store.
#    Here, the value is employee name.
#
# 3. Unpack records when possible:
#    for name, department in employees:
#
# 4. Use the standard grouping pattern:
#    departments.setdefault(department, []).append(name)
#
# 5. Use .items() to inspect the completed groups.
#
# 6. Use meaningful variable names:
#    name, department, departments.
#
# 7. Remember:
#    A dictionary can store lists as values.
#    A list can contain multiple employees.
#    The dictionary key identifies each group.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK: COURSE CATEGORY GROUPING ANALYZER
# Topic: Grouping + Nested Data + Dictionary Inspection
# ============================================================

courses = [
    ("Python", "Programming"),
    ("SQL", "Database"),
    ("JavaScript", "Programming"),
    ("PostgreSQL", "Database"),
    ("Statistics", "Mathematics"),
    ("Pandas", "Programming"),
    ("Probability", "Mathematics"),
    ("MySQL", "Database")
]

# REQUIREMENTS:
#
# 1. Create an empty dictionary called course_groups.
#
# 2. Iterate through courses using tuple unpacking.
#
# 3. Group course names by category.
#
# 4. Use setdefault() and append().
#
# 5. Print the final grouped dictionary.
#
# 6. Use .items() to print each category and its courses.
#
# 7. Print the total number of categories.
#
# 8. Print the number of courses in each category.
#
# 9. Find the category with the largest number of courses.
#
# 10. Print the total number of grouped courses using
#     sum(len(course_list) for course_list in course_groups.values()).
#
# RULES:
# - Use a for loop.
# - Use tuple unpacking.
# - Use setdefault() and append().
# - Use .items() and .values().
# - Do not use collections.defaultdict.
# - Do not manually create category lists.
#
# GOAL:
# Build a reusable grouping solution that can organize
# real-world records by category.
#
# ============================================================