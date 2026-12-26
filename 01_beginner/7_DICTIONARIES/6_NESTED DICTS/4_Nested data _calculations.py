# ============================================================
# TASK: EMPLOYEE PERFORMANCE ANALYSIS
# Topic: Nested dictionaries + aggregation + max()
# ============================================================

employees = {
    "Ali": {
        "projects": [85, 90, 88],
        "salary": 50000
    },
    "Sara": {
        "projects": [95, 92, 98],
        "salary": 85000
    },
    "Ahmed": {
        "projects": [70, 75, 80],
        "salary": 45000
    }
}


# ============================================================
# STEP 1: CREATE EMPTY VARIABLES
# ============================================================

performance_averages = {}

total_salary = 0

# These variables will help us find the best performer.

highest_average = 0
top_employee = None


# ============================================================
# STEP 2: ITERATE THROUGH EMPLOYEES
# ============================================================

for name, details in employees.items():

    # name    -> employee name
    # details -> inner dictionary

    # Extract project scores and salary.

    project_scores = details["projects"]
    salary = details["salary"]

    # --------------------------------------------------------
    # STEP 3: CALCULATE EACH EMPLOYEE'S AVERAGE
    # --------------------------------------------------------

    project_total = sum(project_scores)

    project_count = len(project_scores)

    average = project_total / project_count

    # Store the employee's average.

    performance_averages[name] = average

    # --------------------------------------------------------
    # STEP 4: CALCULATE TOTAL SALARY
    # --------------------------------------------------------

    total_salary += salary

    # --------------------------------------------------------
    # STEP 5: FIND THE HIGHEST AVERAGE
    # --------------------------------------------------------

    if average > highest_average:

        highest_average = average

        top_employee = name

    # --------------------------------------------------------
    # STEP 6: DISPLAY EMPLOYEES WITH AVERAGE >= 85
    # --------------------------------------------------------

    if average >= 85:

        print(f"{name}: {average:.2f} - Excellent performance")


# ============================================================
# STEP 7: DISPLAY PERFORMANCE AVERAGES
# ============================================================

print("\nEMPLOYEE PERFORMANCE AVERAGES:")

for name, average in performance_averages.items():

    print(f"{name}: {average:.2f}")


# ============================================================
# STEP 8: DISPLAY THE HIGHEST PERFORMER
# ============================================================

print("\nHIGHEST PERFORMER:")

print(f"Employee: {top_employee}")

print(f"Average: {highest_average:.2f}")


# ============================================================
# STEP 9: DISPLAY TOTAL SALARY
# ============================================================

print("\nTOTAL SALARY:")

print(f"{total_salary:,}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Ali: 87.67 - Excellent performance
# Sara: 95.00 - Excellent performance
#
# EMPLOYEE PERFORMANCE AVERAGES:
# Ali: 87.67
# Sara: 95.00
# Ahmed: 75.00
#
# HIGHEST PERFORMER:
# Employee: Sara
# Average: 95.00
#
# TOTAL SALARY:
# 180,000


# ============================================================
# PYTHON INTERNAL MECHANICS: STEP-BY-STEP
# ============================================================

# 1. ITERATING THROUGH A NESTED DICTIONARY
#
# for name, details in employees.items():
#
# First iteration:
#
# name = "Ali"
#
# details = {
#     "projects": [85, 90, 88],
#     "salary": 50000
# }
#
# Access nested values:
#
# details["projects"] -> [85, 90, 88]
# details["salary"]   -> 50000


# 2. SUM() AND LEN()
#
# project_scores = [85, 90, 88]
#
# sum(project_scores) -> 263
# len(project_scores) -> 3
#
# average = 263 / 3
# average = 87.66666666666667
#
# Display:
# print(f"{average:.2f}")
#
# Output:
# 87.67


# 3. STORING RESULTS IN A DICTIONARY
#
# performance_averages = {}
#
# performance_averages[name] = average
#
# First iteration:
# {"Ali": 87.66666666666667}
#
# Second iteration:
# {
#     "Ali": 87.66666666666667,
#     "Sara": 95.0
# }
#
# Third iteration:
# {
#     "Ali": 87.66666666666667,
#     "Sara": 95.0,
#     "Ahmed": 75.0
# }


# 4. RUNNING TOTAL
#
# total_salary = 0
#
# First iteration:
# total_salary = 0 + 50000
# total_salary = 50000
#
# Second iteration:
# total_salary = 50000 + 85000
# total_salary = 135000
#
# Third iteration:
# total_salary = 135000 + 45000
# total_salary = 180000


# 5. FINDING THE HIGHEST VALUE
#
# highest_average = 0
# top_employee = None
#
# Ali:
# 87.67 > 0
# Update highest_average = 87.67
# Update top_employee = "Ali"
#
# Sara:
# 95 > 87.67
# Update highest_average = 95
# Update top_employee = "Sara"
#
# Ahmed:
# 75 > 95 -> False
# No update.
#
# Final:
# top_employee = "Sara"
# highest_average = 95


# 6. UNDERSTANDING THE CONDITIONAL
#
# if average >= 85:
#     print(name)
#
# Ali   -> 87.67 -> True
# Sara  -> 95.00 -> True
# Ahmed -> 75.00 -> False
#
# Only Ali and Sara are printed.


# ============================================================
# IMPORTANT MINI HINTS
# ============================================================

# HINT 1: Use sum() for a list of numbers.
#
# sum([85, 90, 88]) -> 263


# HINT 2: Use len() to count list elements.
#
# len([85, 90, 88]) -> 3


# HINT 3: Average formula.
#
# average = sum(numbers) / len(numbers)


# HINT 4: Use += for accumulating values.
#
# total += value
#
# Equivalent to:
# total = total + value


# HINT 5: Store calculated values using dictionary assignment.
#
# performance_averages[name] = average


# HINT 6: Find the maximum dictionary value.
#
# max(performance_averages.values())
#
# Output:
# 95.0
#
# Find the corresponding employee:
#
# max(performance_averages, key=performance_averages.get)
#
# Output:
# Sara


# HINT 7: Format numbers with commas.
#
# salary = 180000
# print(f"{salary:,}")
#
# Output:
# 180,000


# HINT 8: Format decimals.
#
# average = 87.666666
# print(f"{average:.2f}")
#
# Output:
# 87.67


# ============================================================
# MISTAKES SECTION: YOUR ACTUAL CODE
# ============================================================

# ------------------------------------------------------------
# MISTAKE 1: Adding project totals to total_s
# ------------------------------------------------------------

# YOUR CODE:
#
# total_s = 0
#
# for key, value in employees.items():
#     p_scores = value["projects"]
#     e_total = sum(p_scores)
#     total_s += e_total
#
# PROBLEM:
#
# You named the variable total_s, which suggests salary,
# but you added project scores to it.
#
# Actual result:
# 263 + 285 + 225 = 773
#
# CORRECT:
#
# total_salary = 0
#
# for name, details in employees.items():
#     total_salary += details["salary"]


# ------------------------------------------------------------
# MISTAKE 2: Overwriting total_p inside the loop
# ------------------------------------------------------------

# YOUR CODE:
#
# total_p = len(p_scores)
#
# PROBLEM:
#
# The = operator replaces the previous value.
#
# Each employee has 3 projects.
# So total_p becomes 3 on every iteration.
#
# It does not accumulate project counts.
#
# CORRECT OPTION 1: Count projects across all employees.
#
# total_projects = 0
#
# for name, details in employees.items():
#     total_projects += len(details["projects"])
#
# Result:
# 9
#
# CORRECT OPTION 2: Count employees.
#
# employee_count = len(employees)
#
# Result:
# 3


# ------------------------------------------------------------
# MISTAKE 3: Calculating the wrong average
# ------------------------------------------------------------

# YOUR CODE:
#
# average = total_s / total_p
#
# Your variables contained:
#
# total_s = 773
# total_p = 3
#
# Result:
# 257.6666666666667
#
# WHY IS THIS WRONG?
#
# You divided the combined project score by the number
# of projects belonging to only one employee.
#
# You need to count all projects if calculating an
# overall project average.
#
# CORRECT OVERALL PROJECT AVERAGE:
#
# total_project_score = 0
# total_project_count = 0
#
# for name, details in employees.items():
#
#     scores = details["projects"]
#
#     total_project_score += sum(scores)
#
#     total_project_count += len(scores)
#
# overall_average = (
#     total_project_score / total_project_count
# )
#
# OUTPUT:
# 86.0
#
# This is different from the average of employee averages
# if employees have different numbers of projects.


# ------------------------------------------------------------
# MISTAKE 4: Not calculating averages separately
# ------------------------------------------------------------

# YOUR APPROACH:
#
# You calculated a total for each employee,
# but you did not calculate and store each employee's
# individual average.
#
# CORRECT:
#
# average = sum(p_scores) / len(p_scores)
#
# performance_averages[key] = average
#
# This creates a separate result for each employee.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Before coding, separate the problem into five operations:
#
# 1. EXTRACT:
#    Read project scores and salary.
#
# 2. CALCULATE:
#    Find the employee's project average.
#
# 3. STORE:
#    Save the average in performance_averages.
#
# 4. COMPARE:
#    Find the highest average and check >= 85.
#
# 5. ACCUMULATE:
#    Add each employee's salary to total_salary.
#
# IMPORTANT DIFFERENCE:
#
# total += value
#     Accumulates values.
#
# total = value
#     Replaces the previous value.
#
# Also, keep different measurements in different variables:
#
# total_project_score
# total_project_count
# total_salary
# highest_average
# passing_count


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# Topic: Employee Performance and Salary Analysis
# ============================================================

test_employees = {
    "Ayesha": {
        "projects": [90, 95, 92, 88],
        "salary": 75000
    },
    "Bilal": {
        "projects": [65, 70, 75, 80],
        "salary": 50000
    },
    "Hassan": {
        "projects": [85, 90, 87, 93],
        "salary": 68000
    },
    "Zara": {
        "projects": [98, 96, 94, 99],
        "salary": 95000
    }
}

# REQUIREMENTS:
#
# 1. Create an empty dictionary named performance_averages.
#
# 2. Calculate each employee's average project score.
#
# 3. Store each average in performance_averages.
#
# 4. Find the employee with the highest average.
#
# 5. Print employees whose average is >= 85.
#
# 6. Calculate the total salary.
#
# 7. Calculate the total number of projects.
#
# 8. Calculate the overall average across all project scores.
#
# 9. Display all averages to two decimal places.
#
# 10. Do not hardcode employee names, averages, or totals.
#
# ============================================================
# END
# ============================================================