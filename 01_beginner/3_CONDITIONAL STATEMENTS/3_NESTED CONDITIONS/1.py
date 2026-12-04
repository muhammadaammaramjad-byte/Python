# ============================================================
# NESTED CONDITIONS
# Topic: if inside if
# ============================================================


# ============================================================
# TASK 01: Age and ID Verification
# Topic: Nested if-else
# ============================================================

age = 20
has_id = True

# First check whether age is 18 or above.
# If True, check whether the person has an ID.

if age >= 18:
    if has_id:
        print("Entry allowed.")
    else:
        print("ID required.")
else:
    print("Underage.")

# Output:
# Entry allowed.


# ============================================================
# TASK 02: Username and Password
# Topic: Nested conditions
# ============================================================

correct_username = "admin"
correct_password = "password"

username = input("Enter your username: ")
password = input("Enter your password: ")

# First check the username.
# If correct, check the password.

if username == correct_username:
    if password == correct_password:
        print("Login successful.")
    else:
        print("Incorrect password.")
else:
    print("Incorrect username.")

# Output:
# Enter your username: admin
# Enter your password: password
# Login successful.


# ============================================================
# TASK 03: Driving Eligibility
# Topic: Dependent conditions
# ============================================================

age = int(input("Enter your age: "))

# First check whether age is 18 or above.
# If eligible, ask whether the person has a driving license.

if age >= 18:
    has_license = input(
        "Do you have a driving license? (yes/no): "
    ).strip().lower()

    if has_license == "yes":
        print("You can drive.")
    else:
        print("License required.")
else:
    print("You are too young.")

# Output:
# Enter your age: 19
# Do you have a driving license? (yes/no): yes
# You can drive.


# ============================================================
# TASK 04: Exam Eligibility
# Topic: Nested conditions
# ============================================================

attendance_percentage = float(
    input("Enter attendance percentage: ")
)

exam_fee_paid = input(
    "Has the exam fee been paid? (yes/no): "
).strip().lower()

# First check whether attendance is at least 75%.
# If sufficient, check whether the exam fee is paid.

if attendance_percentage >= 75:
    if exam_fee_paid == "yes":
        print("Eligible for exam.")
    else:
        print("Pay your exam fee.")
else:
    print("Attendance too low.")

# Output:
# Enter attendance percentage: 78
# Has the exam fee been paid? (yes/no): yes
# Eligible for exam.