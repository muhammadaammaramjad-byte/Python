# ==========================================
# TASK 8: FUNCTION RETURNS
# Topic: Tuple return vs List return
# ==========================================


# STEP 1: Return student information as a tuple

def get_student_info():
    name = "Ali"
    age = 20
    course = "Python"

    return name, age, course


# STEP 2: Return student marks as a list

def get_student_marks():
    marks = [85, 90, 78]

    return marks


# STEP 3: Call the first function

student = get_student_info()

print("Student:", student)
print("Student type:", type(student))


# STEP 4: Unpack the returned tuple

name, age, course = get_student_info()

print("\nStudent Details:")
print("Name:", name)
print("Age:", age)
print("Course:", course)


# STEP 5: Call the second function

marks = get_student_marks()

print("\nOriginal Marks:", marks)


# STEP 6: Update one mark

marks[1] = 95

print("Updated Marks:", marks)
print("Marks type:", type(marks))


# ==========================================
# EXPECTED OUTPUT
# ==========================================

# Student: ('Ali', 20, 'Python')
# Student type: <class 'tuple'>
#
# Student Details:
# Name: Ali
# Age: 20
# Course: Python
#
# Original Marks: [85, 90, 78]
# Updated Marks: [85, 95, 78]
# Marks type: <class 'list'>
# =====================================

# EMPLOYEE PERFORMANCE ANALYZER
#
# Topics:
# Functions + Tuple Return + List Return + Unpacking
#
# REQUIREMENTS:
#
# 1. Create a function called get_employee_info().
#    Return a tuple containing:
#    - Employee ID: 1001
#    - Name: "Sara"
#    - Department: "Data Science"
#
# 2. Create a function called get_employee_scores().
#    Return a list containing:
#    - 88
#    - 92
#    - 76
#
# 3. Store the returned tuple in employee.
#
# 4. Unpack the tuple into:
#    employee_id, name, department
#
# 5. Store the returned list in scores.
#
# 6. Update the second score to 96.
#
# 7. Calculate the highest score using max().
#
# 8. Print the employee information, updated scores,
#    highest score, and both return types.
#
# EXPECTED OUTPUT:
#
# Employee: (1001, 'Sara', 'Data Science')
# Employee ID: 1001
# Name: Sara
# Department: Data Science
# Updated Scores: [88, 96, 76]
# Highest Score: 96
# Employee Type: <class 'tuple'>
# Scores Type: <class 'list'>

# =========================


# ============================================================
# TASK: EMPLOYEE INFORMATION AND SCORES
# Topics: Functions + return + tuple unpacking + lists
# ============================================================

# 1. Function returning employee information as a tuple
def get_employee_info():
    employee_id = 1001
    name = "Sara"
    department = "Data Science"

    return employee_id, name, department


# 2. Function returning employee scores as a list
def get_employee_scores():
    scores = [88, 92, 76]

    return scores


# 3. Store the returned tuple
employee = get_employee_info()

# 4. Unpack the tuple
employee_id, name, department = employee

# 5. Store the returned list
scores = get_employee_scores()

# 6. Update the second score
scores[1] = 96

# 7. Calculate the highest score
highest_score = max(scores)

# 8. Display all results
print("Employee:", employee)
print("Employee ID:", employee_id)
print("Name:", name)
print("Department:", department)
print("Updated Scores:", scores)
print("Highest Score:", highest_score)
print("Employee Type:", type(employee))
print("Scores Type:", type(scores))
