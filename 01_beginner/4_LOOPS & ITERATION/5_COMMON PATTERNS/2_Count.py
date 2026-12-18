
# ============================================================
# TASK 2: COUNT PASSING STUDENTS
# Topic: Counter + if condition + for loop
# ============================================================

# 1. DATA
marks = [35, 80, 45, 90, 60, 25, 75, 95]

# 2. INITIALIZE COUNTER
count = 0

# 3. CHECK EACH STUDENT'S MARKS
for mark in marks:

    # Count students who scored 50 or above.
    if mark >= 50:
        count += 1

# 4. DISPLAY TOTAL PASSING STUDENTS
print("Total passed:", count)

# Total passed: 5