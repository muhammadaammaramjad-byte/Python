
# ==========================================
# TASK 11: DATA SCIENCE STUDENT MANAGEMENT
# Topic: Complete nested dictionary challenge
# ==========================================

students = {
    "ST001": {
        "name": "Ali",
        "course": "Python",
        "city": "Multan",
        "marks": [85, 90, 88],
        "attendance": 92
    },
    "ST002": {
        "name": "Sara",
        "course": "Data Science",
        "city": "Lahore",
        "marks": [95, 92, 98],
        "attendance": 98
    },
    "ST003": {
        "name": "Ahmed",
        "course": "Python",
        "city": "Multan",
        "marks": [65, 70, 72],
        "attendance": 78
    },
    "ST004": {
        "name": "Usman",
        "course": "Data Science",
        "city": "Lahore",
        "marks": [88, 85, 90],
        "attendance": 89
    },
    "ST005": {
        "name": "Ayesha",
        "course": "Python",
        "city": "Karachi",
        "marks": [92, 95, 90],
        "attendance": 96
    }
}

# Requirements:

# 1. Inspect the complete nested dictionary.
#    Display all student IDs and their profiles.

# 2. Access nested information.
#    Display Ali's course and Sara's attendance.

# 3. Safe access.
#    Try retrieving ST006's name with get().
#    Use "Unknown" as the default.

# 4. Update student records.
#    Change Ahmed's attendance to 85.
#    Add a new field called "status" to Ahmed.

# 5. Calculate student averages.
#    Calculate each student's average marks.
#    Store results in student_averages.

# 6. Identify high performers.
#    Select students with average marks >= 90.
#    Store their names and averages in high_performers.

# 7. Group students by course.
#    Store student names in course_groups.
#    Use setdefault() and append().

# 8. Group students by city.
#    Store student names in city_groups.
#    Use setdefault() and append().

# 9. Calculate class statistics.
#    Calculate:
#    - Total students
#    - Overall average marks
#    - Average attendance
#    - Highest-scoring student

# 10. Generate a final report.
#     Display:
#     - Student averages
#     - High performers
#     - Course groups
#     - City groups
#     - Class statistics

# Expected checks:
# Total students: 5
# Python students: 3
# Data Science students: 2
# High performers: 2
# Highest-scoring student: Sara
