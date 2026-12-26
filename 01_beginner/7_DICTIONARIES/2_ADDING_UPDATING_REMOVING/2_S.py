
# ==========================================
# TASK 11: EMPLOYEE RECORDS MANAGEMENT SYSTEM
# ==========================================

import copy

employee = {
    "name": "Ali",
    "age": 24,
    "department": "IT",
    "skills": ["Python", "SQL"],
    "salary": 50000
}

new_information = {
    "salary": 60000,
    "city": "Multan",
    "experience": 2
}

# Requirements:
#
# 1. Add a new key "email" with value
#    "ali@example.com".
#
# 2. Update the employee's age to 25.
#
# 3. Merge new_information into employee.
#
# 4. Use setdefault() to add a missing
#    "employment_status" with value "Active".
#
# 5. Use setdefault() to try setting salary
#    to 70000. Check whether the salary changes.
#
# 6. Remove "experience" using pop().
#    Store its returned value.
#
# 7. Remove the last inserted item using popitem().
#
# 8. Create a shallow copy called shallow_employee.
#    Add "Pandas" to its skills list.
#
# 9. Create a deep copy called deep_employee.
#    Add "NumPy" to its skills list.
#
# 10. Compare employee, shallow_employee,
#     and deep_employee.
#
# 11. Print all dictionaries and meaningful labels.
