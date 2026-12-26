
# ==========================================
# TASK 11: STUDENT PERFORMANCE ANALYZER
# Topic: Dictionary comprehension master challenge
# ==========================================

student_data = {
    "Ali": {"marks": 85, "attendance": 90, "course": "Python"},
    "Sara": {"marks": 95, "attendance": 98, "course": "Data Science"},
    "Ahmed": {"marks": 45, "attendance": 70, "course": "Python"},
    "Usman": {"marks": 78, "attendance": 85, "course": "Data Science"},
    "Ayesha": {"marks": 65, "attendance": 95, "course": "Python"}
}

# Requirements:

# 1. Extract student marks.
#    Create a dictionary called student_marks.
#    Example: {"Ali": 85, ...}

# 2. Filter passing students.
#    Create passed_students.
#    Include only students with marks >= 50.

# 3. Transform marks.
#    Create bonus_marks.
#    Add 5 marks to every student's marks.

# 4. Generate student grades.
#    Create student_grades using:
#    90+ = "A"
#    80-89 = "B"
#    70-79 = "C"
#    50-69 = "D"
#    Below 50 = "F"

# 5. Filter high-attendance students.
#    Create high_attendance.
#    Include students with attendance >= 90.

# 6. Group course information.
#    Create a dictionary where each course is a key
#    and the value is a list of student names.
#    Hint: This part requires a normal loop with setdefault(),
#    because dictionary comprehension alone is not ideal
#    for accumulating multiple students into lists.

# 7. Invert student grades.
#    Create grade_students.
#    Use grades as keys and student names as values.
#    Consider what happens when multiple students have
#    the same grade.

# 8. Generate squares.
#    Create a dictionary with numbers 1 through 10
#    as keys and their squares as values.

# 9. Create a final performance report.
#    Include:
#    - Total students
#    - Passing students
#    - Average marks
#    - High-attendance students
#    - Student grades
#    - Course groups

# 10. Print all final dictionaries clearly.

# Expected checks:
# Total students: 5
# Passing students: 4
# High-attendance students: 3
# Average marks: 73.6
