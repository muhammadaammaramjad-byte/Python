
# ==========================================
# TASK 11: STUDENT COURSE ENROLLMENT ANALYZER
# ==========================================

python_students = ["Ali", "Sara", "Ahmed", "Ali", "Usman"]
sql_students = ["Sara", "Ahmed", "Ayesha", "Bilal"]
new_enrollments = ["Usman", "Ayesha", "Zain", "Sara"]
withdrawn_students = {"Ali", "Bilal"}

# Requirements:
#
# 1. Convert python_students into a set.
# 2. Convert sql_students into a set.
# 3. Remove duplicate student names automatically.
# 4. Add new_enrollments to the Python course.
# 5. Remove withdrawn_students from both course sets.
# 6. Find students enrolled in both courses.
# 7. Find students enrolled in only Python.
# 8. Find students enrolled in only SQL.
# 9. Find all unique students across both courses.
# 10. Check whether "Zain" is enrolled in Python.
# 11. Print all final results with meaningful labels.
# ==========================================
# Topic: Sets + Loops + Set Operations
# ==========================================

python_students = ["Ali", "Sara", "Ahmed", "Ali", "Usman"]
sql_students = ["Sara", "Ahmed", "Ayesha", "Bilal"]

new_enrollments = ["Usman", "Ayesha", "Zain", "Sara"]
withdrawn_students = {"Ali", "Bilal"}

# 1–3. Convert both course lists into sets.
# Duplicate names are removed automatically.
python_students = set(python_students)
sql_students = set(sql_students)

# 4. Add new enrollments to the Python course.
python_students.update(new_enrollments)

# 5. Remove withdrawn students from both courses.
python_students.difference_update(withdrawn_students)
sql_students.difference_update(withdrawn_students)

# 6. Find students enrolled in both courses.
common_students = python_students.intersection(sql_students)

# 7. Find students enrolled only in Python.
python_only = python_students.difference(sql_students)

# 8. Find students enrolled only in SQL.
sql_only = sql_students.difference(python_students)

# 9. Find all unique students across both courses.
all_students = python_students.union(sql_students)

# 10. Check whether Zain is enrolled in Python.
zain_enrolled = "Zain" in python_students

# 11. Print all final results.
print("Python students:", python_students)
print("SQL students:", sql_students)
print("Common students:", common_students)
print("Python only:", python_only)
print("SQL only:", sql_only)
print("All unique students:", all_students)
print("Is Zain enrolled in Python?", zain_enrolled)
print("Total unique students:", len(all_students))