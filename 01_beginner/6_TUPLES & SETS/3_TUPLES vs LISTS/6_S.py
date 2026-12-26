
# ============================================================
# TASK 11: STUDENT RECORDS MANAGEMENT SYSTEM
# ============================================================

students = [
    ("Ali", 20, 85),
    ("Sara", 21, 92),
    ("Ahmed", 19, 78),
    ("Ayesha", 22, 95)
]

# Requirements:
#
# 1. Use a for loop to unpack every student record.
#
# 2. Create a list called student_names containing
#    all student names.
#
# 3. Create a tuple called student_ages containing
#    all student ages.
#
# 4. Create a dictionary called student_marks.
#    Use student names as keys and marks as values.
#
# 5. Update Ali's marks to 90 in student_marks.
#
# 6. Check whether the tuple ("Ali", 20) can be
#    used as a dictionary key.
#
# 7. Explain why a list containing ["Ali", 20]
#    cannot be used as a dictionary key.
#
# 8. Create a function called calculate_average().
#    It should accept a list of marks and return
#    the average as a number.
#
# 9. Call the function using the updated marks.
#
# 10. Print all results.
#
# Expected results:
#
# Student names:
# ['Ali', 'Sara', 'Ahmed', 'Ayesha']
#
# Student ages:
# (20, 21, 19, 22)
#
# Updated marks:
# {'Ali': 90, 'Sara': 92, 'Ahmed': 78, 'Ayesha': 95}
#
# Tuple dictionary key:
# Valid
#
# List dictionary key:
# TypeError
#
# Average marks:
# 88.75
#
# ============================================================
