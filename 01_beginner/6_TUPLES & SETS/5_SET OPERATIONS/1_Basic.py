# ==========================================================
# PYTHON SETS: TASKS 1–8
# ==========================================================


# ----------------------------------------------------------
# TASK 1: COMBINE COURSE ENROLLMENTS
# Topic: Union (|)
# ----------------------------------------------------------

python_students = {"Ali", "Sara", "Ahmed"}
sql_students = {"Sara", "Usman", "Ayesha"}

# Combine both sets without duplicates.
all_students = python_students.union(sql_students)

print("TASK 1: UNION")
print("All students:", all_students)
print("Total students:", len(all_students))

# Alternative:
all_students_alt = python_students | sql_students


# ----------------------------------------------------------
# TASK 2: FIND COMMON SKILLS
# Topic: Intersection (&)
# ----------------------------------------------------------

developer_skills = {"Python", "SQL", "Git", "HTML"}
analyst_skills = {"Python", "SQL", "Excel", "Power BI"}

# Find skills shared by both professionals.
common_skills = developer_skills.intersection(analyst_skills)

print("\nTASK 2: INTERSECTION")
print("Common skills:", common_skills)
print("Common skill count:", len(common_skills))

# Alternative:
common_skills_alt = developer_skills & analyst_skills


# ----------------------------------------------------------
# TASK 3: FIND COURSE-SPECIFIC STUDENTS
# Topic: Difference (-)
# ----------------------------------------------------------

python_students = {"Ali", "Sara", "Ahmed", "Usman"}
sql_students = {"Sara", "Ahmed", "Ayesha"}

# Students enrolled only in Python.
python_only = python_students - sql_students

# Students enrolled only in SQL.
sql_only = sql_students - python_students

print("\nTASK 3: DIFFERENCE")
print("Python only:", python_only)
print("SQL only:", sql_only)


# ----------------------------------------------------------
# TASK 4: FIND UNIQUE PARTICIPANTS
# Topic: Symmetric Difference (^)
# ----------------------------------------------------------

morning_group = {"Ali", "Sara", "Ahmed", "Usman"}
evening_group = {"Sara", "Ahmed", "Ayesha", "Bilal"}

# Find participants attending exactly one group.
unique_participants = morning_group.symmetric_difference(evening_group)

print("\nTASK 4: SYMMETRIC DIFFERENCE")
print("Unique participants:", unique_participants)
print("Total unique participants:", len(unique_participants))

# Alternative:
unique_participants_alt = morning_group ^ evening_group


# ----------------------------------------------------------
# TASK 5: VALIDATE REQUIRED SKILLS
# Topic: Subset (<=)
# ----------------------------------------------------------

required_skills = {"Python", "SQL"}

candidate_skills = {"Python", "SQL", "Pandas", "Excel"}

# Check whether the candidate has all required skills.
is_qualified = required_skills.issubset(candidate_skills)

print("\nTASK 5: SUBSET")
print("Candidate qualified:", is_qualified)

# Alternative:
is_qualified_alt = required_skills <= candidate_skills

# Test another candidate who knows only Python.
second_candidate = {"Python"}

second_candidate_qualified = required_skills <= second_candidate

print("Second candidate qualified:", second_candidate_qualified)


# ----------------------------------------------------------
# TASK 6: CHECK COMPLETE SKILL COVERAGE
# Topic: Superset (>=)
# ----------------------------------------------------------

company_requirements = {"Python", "SQL", "Statistics"}

employee_skills = {"Python", "SQL", "Statistics", "Git", "Excel"}

# Check whether employee skills include all requirements.
meets_requirements = employee_skills.issuperset(company_requirements)

print("\nTASK 6: SUPERSET")
print("Employee meets requirements:", meets_requirements)

# Alternative:
meets_requirements_alt = employee_skills >= company_requirements


# ----------------------------------------------------------
# TASK 7: CHECK INDEPENDENT GROUPS
# Topic: isdisjoint()
# ----------------------------------------------------------

group_a = {"Ali", "Sara", "Ahmed"}
group_b = {"Usman", "Ayesha", "Bilal"}
group_c = {"Sara", "Zain"}

# Check whether two sets share no elements.
result_ab = group_a.isdisjoint(group_b)
result_ac = group_a.isdisjoint(group_c)

print("\nTASK 7: DISJOINT SETS")
print("Group A and B are disjoint:", result_ab)
print("Group A and C are disjoint:", result_ac)


# ----------------------------------------------------------
# TASK 8: CREATE AN IMMUTABLE SET
# Topic: frozenset()
# ----------------------------------------------------------

database_permissions = ["read", "write", "delete", "read"]

# Convert the list into an immutable set.
fixed_permissions = frozenset(database_permissions)

print("\nTASK 8: FROZENSET")
print("Fixed permissions:", fixed_permissions)
print("Data type:", type(fixed_permissions))

# This would raise AttributeError:
# fixed_permissions.add("admin")

# Why?
# frozenset is immutable.
# It does not support adding or removing elements.


# ==========================================================
# EXPECTED OUTPUT
# ==========================================================

# TASK 1:
# All students: {'Ali', 'Sara', 'Ahmed', 'Usman', 'Ayesha'}
# Total students: 5
#
# TASK 2:
# Common skills: {'Python', 'SQL'}
# Common skill count: 2
#
# TASK 3:
# Python only: {'Ali', 'Usman'}
# SQL only: {'Ayesha'}
#
# TASK 4:
# Unique participants: {'Ali', 'Usman', 'Ayesha', 'Bilal'}
# Total unique participants: 4
#
# TASK 5:
# Candidate qualified: True
# Second candidate qualified: False
#
# TASK 6:
# Employee meets requirements: True
#
# TASK 7:
# Group A and B are disjoint: True
# Group A and C are disjoint: False
#
# TASK 8:
# Fixed permissions: frozenset({'read', 'write', 'delete'})
# Data type: <class 'frozenset'>
#
# IMPORTANT:
# Set display order may vary between runs.
# The elements and results remain the same.


# ==========================================================
# END OF TASKS 1–8
# ==========================================================