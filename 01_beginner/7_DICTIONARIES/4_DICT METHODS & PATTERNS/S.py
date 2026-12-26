
# ==========================================
# TASK 11: DATA SCIENCE TRAINING ANALYZER
# Topic: Dictionary analysis master challenge
# ==========================================

python_students = {
    "Ali": {
        "course": "Python",
        "score": 85,
        "city": "Multan",
        "skills": ["Python", "SQL"]
    },
    "Sara": {
        "course": "Python",
        "score": 95,
        "city": "Lahore",
        "skills": ["Python", "Pandas"]
    },
    "Ahmed": {
        "course": "Python",
        "score": 72,
        "city": "Multan",
        "skills": ["Python", "NumPy"]
    }
}

data_students = {
    "Usman": {
        "course": "Data Science",
        "score": 90,
        "city": "Lahore",
        "skills": ["Python", "Statistics"]
    },
    "Ayesha": {
        "course": "Data Science",
        "score": 88,
        "city": "Multan",
        "skills": ["SQL", "Pandas"]
    }
}

# Requirements:

# 1. Inspect dictionary views.
#    Display keys(), values(), and items() of python_students.

# 2. Count records.
#    Display the number of students in each dictionary.

# 3. Merge both dictionaries using |.
#    Store the result in all_students.

# 4. Use safe access with get().
#    Retrieve each student's score and city safely.
#    Use suitable defaults for missing information.

# 5. Count students by course.
#    Store the results in course_counts.

# 6. Group students by city.
#    Store student names in city_groups.
#    Use setdefault() and append().

# 7. Count all student skills.
#    Store the frequency of each skill in skill_counts.

# 8. Find the highest-scoring student.
#    Store the student's name and score.

# 9. Calculate the average score.
#    Use dictionary iteration.

# 10. Display a final report.
#     Include:
#     - Total students
#     - Course frequency
#     - City groups
#     - Skill frequencies
#     - Highest scorer
#     - Average score

# Expected final analysis:
# Total students: 5
# Python students: 3
# Data Science students: 2
# Multan students: 3
# Lahore students: 2
# Highest scorer: Sara (95)
# Average score: 86.0
