# ==========================================================
# TASK 7: FIND STUDENTS ENROLLED IN BOTH COURSES
# Topic: Set Intersection
# ==========================================================


# STEP 1: Create two sets

python_students = {"Ali", "Sara", "Ahmed", "Usman"}

sql_students = {"Sara", "Ahmed", "Ayesha", "Bilal"}


# STEP 2: Find students enrolled in both courses

common_students = python_students.intersection(sql_students)


# STEP 3: Print the common students

print("Python Students:", python_students)
print("SQL Students:", sql_students)

print("\nStudents enrolled in both courses:", common_students)


# STEP 4: Count the common students

total_common = len(common_students)

print("Total common students:", total_common)


# STEP 5: Alternative method using &

common_students_alt = python_students & sql_students

print("Using & operator:", common_students_alt)


# ==========================================================
# EXPECTED OUTPUT
# ==========================================================

# Students enrolled in both courses:
# {'Sara', 'Ahmed'}
#
# Total common students: 2
#
# Using & operator:
# {'Sara', 'Ahmed'}

# Note: Set display order may differ.