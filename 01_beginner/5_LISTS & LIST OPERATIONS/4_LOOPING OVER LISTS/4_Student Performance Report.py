
# ============================================================
# TASK 11: LOOPING OVER LISTS MASTER CHALLENGE
# Topic: Simple for + enumerate() + zip()
# ============================================================

# Set:
students = ["Ali", "Sara", "Ahmed", "Ayesha", "Usman"]

marks = [75, 92, 48, 85, 35]

subjects = ["Python", "Python", "Python", "Python", "Python"]


# Requirements:
#
# 1. Use a simple for loop to print all student names.
#
# 2. Use enumerate() to print each student's name
#    with their index.
#
# 3. Use enumerate(start=1) to print a numbered
#    student list.
#
# 4. Use zip() to print each student's name and marks.
#
# 5. Use zip() to print each student's name,
#    subject, and marks.
#
# 6. Use a counter to count students who passed.
#    Passing marks are 50 or above.
#
# 7. Calculate the total marks using an accumulator.
#
# 8. Calculate the average marks.
#
# 9. Build a new list called passed_students.
#    Add only the names of students who passed.
#
# 10. Find the highest mark and the name
#     of the student who achieved it.
#
# 11. Print all final results.
#
#
# Expected output:
#
# Student names:
# Ali
# Sara
# Ahmed
# Ayesha
# Usman
#
# Indexed students:
# 0 Ali
# 1 Sara
# 2 Ahmed
# 3 Ayesha
# 4 Usman
#
# Numbered students:
# 1 Ali
# 2 Sara
# 3 Ahmed
# 4 Ayesha
# 5 Usman
#
# Student marks:
# Ali 75
# Sara 92
# Ahmed 48
# Ayesha 85
# Usman 35
#
# Passing students: 3
# Total marks: 335
# Average marks: 67.0
#
# Passed students:
# ['Ali', 'Sara', 'Ayesha']
#
# Top student: Sara
# Highest mark: 92
#
# ============================================================
# END OF MASTER CHALLENGE
# ============================================================

# ============================================================
# STUDENT PERFORMANCE REPORT
# Topics:
# Lists + enumerate() + zip() + conditions
# Accumulator + average + highest mark + append()
# ============================================================

# 1. STUDENT DATA
students = ["Ali", "Sara", "Ahmed", "Ayesha", "Usman"]

marks = [75, 92, 48, 85, 35]

subjects = ["Python", "Python", "Python", "Python", "Python"]


# 2. DISPLAY STUDENT NAMES
print("Student names:")

for student in students:
    print(student)


# 3. DISPLAY INDEXED STUDENTS
print("\nIndexed students:")

for index, student in enumerate(students):
    print(index, student)


# 4. DISPLAY NUMBERED STUDENTS
print("\nNumbered students:")

for index, student in enumerate(students, start=1):
    print(index, student)


# 5. INITIALIZE VARIABLES
passing = []
total_s = 0
total_m = 0

highest_mark = marks[0]
top_student = students[0]


# 6. DISPLAY STUDENT MARKS AND PROCESS RESULTS
print("\nStudent marks:")

for student, mark in zip(students, marks):

    print(student, mark)

    # Calculate total marks.
    total_m += mark

    # Count passing students and save their names.
    if mark >= 50:
        passing.append(student)
        total_s += 1

    # Find the highest mark and its student.
    if mark > highest_mark:
        highest_mark = mark
        top_student = student


# 7. CALCULATE AVERAGE
average = total_m / len(marks)


# 8. DISPLAY FINAL REPORT
print("\nPassing students:", total_s)
print("Total marks:", total_m)
print("Average marks:", average)

print("\nPassed students:")
print(passing)

print("\nTop student:", top_student)
print("Highest mark:", highest_mark)

