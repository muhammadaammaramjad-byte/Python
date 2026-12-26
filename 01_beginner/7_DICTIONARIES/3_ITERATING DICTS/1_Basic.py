# ============================================================
# PYTHON DICTIONARY ITERATION
# SESSION: INTERMEDIATE PRACTICE
# TASKS 1-10
# ============================================================


# ============================================================
# TASK 1: DISPLAY ALL DICTIONARY KEYS
# Topic: Iterating keys
# ============================================================

student_marks = {
    "Ali": 85,
    "Sara": 92,
    "Ahmed": 78,
    "Usman": 88
}

# STEP 1: Create a counter.
student_count = 0

# STEP 2: Iterate through dictionary keys.
for name in student_marks:

    # STEP 3: Display each student's name.
    print(name)

    # STEP 4: Increase the counter.
    student_count += 1

# STEP 5: Display total students.
print("Total students:", student_count)

# OUTPUT:
# Ali
# Sara
# Ahmed
# Usman
# Total students: 4


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# for name in student_marks:
#
# A dictionary loop directly iterates over its keys.
#
# First iteration:
# name = "Ali"
#
# Second iteration:
# name = "Sara"
#
# Third iteration:
# name = "Ahmed"
#
# Fourth iteration:
# name = "Usman"
#
# student_count += 1
#
# This means:
# student_count = student_count + 1
#
# Each loop increases the counter by one.


# ============================================================
# TASK 2: CALCULATE TOTAL AND AVERAGE
# Topic: Iterating values
# ============================================================

sales = {
    "Monday": 1200,
    "Tuesday": 1500,
    "Wednesday": 900,
    "Thursday": 1800,
    "Friday": 1600
}

# STEP 1: Initialize total.
total_sales = 0

# STEP 2: Iterate through sales values.
for sale in sales.values():

    # STEP 3: Add each sale to total.
    total_sales += sale

# STEP 4: Calculate number of days.
total_days = len(sales)

# STEP 5: Calculate average.
average_sales = total_sales / total_days

# STEP 6: Display results.
print("\nTask 2:")
print("Total sales:", total_sales)
print("Average daily sales:", average_sales)

# OUTPUT:
# Task 2:
# Total sales: 7000
# Average daily sales: 1400.0


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# sales.values()
#
# Returns the values:
# 1200, 1500, 900, 1800, 1600
#
# Each loop:
# sale = one integer
#
# total_sales += sale
#
# Step-by-step calculation:
#
# Initial total = 0
# First:  0 + 1200 = 1200
# Second: 1200 + 1500 = 2700
# Third:  2700 + 900 = 3600
# Fourth: 3600 + 1800 = 5400
# Fifth:  5400 + 1600 = 7000
#
# Average = 7000 / 5 = 1400.0


# ============================================================
# TASK 3: DISPLAY KEY-VALUE PAIRS
# Topic: .items()
# ============================================================

employee_salaries = {
    "Ali": 45000,
    "Sara": 55000,
    "Ahmed": 40000,
    "Usman": 60000
}

# STEP 1: Iterate through key-value pairs.
for name, salary in employee_salaries.items():

    # STEP 2: Display descriptive information.
    print(f"{name} earns Rs. {salary:,} per month.")

# OUTPUT:
# Ali earns Rs. 45,000 per month.
# Sara earns Rs. 55,000 per month.
# Ahmed earns Rs. 40,000 per month.
# Usman earns Rs. 60,000 per month.


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# employee_salaries.items()
#
# Produces key-value pairs:
#
# ("Ali", 45000)
# ("Sara", 55000)
# ("Ahmed", 40000)
# ("Usman", 60000)
#
# Python automatically unpacks each pair:
#
# name = key
# salary = value
#
# f-string:
# f"{name} earns Rs. {salary:,}"
#
# The comma format adds thousands separators.


# ============================================================
# TASK 4: FILTER DICTIONARY VALUES
# Topic: .items() + if + counter
# ============================================================

student_marks = {
    "Ali": 75,
    "Sara": 92,
    "Ahmed": 48,
    "Usman": 85,
    "Ayesha": 39
}

# STEP 1: Initialize pass counter.
passed_count = 0

# STEP 2: Iterate through key-value pairs.
for name, marks in student_marks.items():

    # STEP 3: Check passing condition.
    if marks >= 50:

        # STEP 4: Display passing students.
        print(f"{name}: {marks} - Passed")

        # STEP 5: Increase pass counter.
        passed_count += 1

# STEP 6: Display total passed students.
print("Total passed:", passed_count)

# OUTPUT:
# Ali: 75 - Passed
# Sara: 92 - Passed
# Usman: 85 - Passed
# Total passed: 3


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# if marks >= 50:
#
# Python checks each student's marks.
#
# Ali:    75 >= 50 -> True
# Sara:   92 >= 50 -> True
# Ahmed:  48 >= 50 -> False
# Usman:  85 >= 50 -> True
# Ayesha: 39 >= 50 -> False
#
# The counter increases ONLY when the condition is True.
#
# IMPORTANT:
# Put passed_count += 1 inside the if block.
# Otherwise, you may count students who failed too.


# ============================================================
# TASK 5: ENUMERATE EMPLOYEE RECORDS
# Topic: enumerate() + .items()
# ============================================================

employees = {
    "Ali": "Data Analyst",
    "Sara": "Python Developer",
    "Ahmed": "ML Engineer",
    "Usman": "Database Administrator"
}

# STEP 1: Use enumerate with a starting number of 1.
for serial_number, (name, job_title) in enumerate(
    employees.items(), start=1
):

    # STEP 2: Display serial number and employee details.
    print(f"{serial_number}. {name}: {job_title}")

# OUTPUT:
# 1. Ali: Data Analyst
# 2. Sara: Python Developer
# 3. Ahmed: ML Engineer
# 4. Usman: Database Administrator


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# employees.items()
#
# Gives pairs:
# ("Ali", "Data Analyst")
# ("Sara", "Python Developer")
# ...
#
# enumerate(..., start=1)
#
# Adds a serial number to each pair.
#
# Conceptually:
#
# (1, ("Ali", "Data Analyst"))
# (2, ("Sara", "Python Developer"))
#
# Python unpacks these into:
#
# serial_number = 1
# name = "Ali"
# job_title = "Data Analyst"
#
# Why parentheses around (name, job_title)?
#
# Because each dictionary item is itself a pair.
# We are unpacking the outer serial-number pair
# and then the inner dictionary pair.


# ============================================================
# TASK 6: SORT DICTIONARY BY KEYS
# Topic: sorted()
# ============================================================

product_prices = {
    "Keyboard": 2500,
    "Monitor": 35000,
    "Mouse": 1200,
    "Laptop": 150000,
    "Headphones": 4500
}

# STEP 1: Sort the dictionary keys alphabetically.
sorted_products = sorted(product_prices.keys())

# STEP 2: Iterate through sorted keys.
for product in sorted_products:

    # STEP 3: Retrieve the corresponding price.
    price = product_prices[product]

    # STEP 4: Display product and price.
    print(f"{product}: Rs. {price:,}")

# OUTPUT:
# Headphones: Rs. 4,500
# Keyboard: Rs. 2,500
# Laptop: Rs. 150,000
# Monitor: Rs. 35,000
# Mouse: Rs. 1,200


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# sorted(product_prices.keys())
#
# Python sorts the keys alphabetically.
#
# Result:
# [
#     "Headphones",
#     "Keyboard",
#     "Laptop",
#     "Monitor",
#     "Mouse"
# ]
#
# product_prices[product]
#
# Uses the current product name as a dictionary key
# to retrieve its price.
#
# IMPORTANT:
# sorted() returns a new sorted list.
# It does not change the original dictionary.


# ============================================================
# TASK 7: FIND THE HIGHEST VALUE
# Topic: Iteration + comparison
# ============================================================

monthly_revenue = {
    "January": 45000,
    "February": 62000,
    "March": 55000,
    "April": 78000,
    "May": 69000
}

# STEP 1: Set initial maximum.
highest_month = None
highest_revenue = 0

# STEP 2: Iterate through key-value pairs.
for month, revenue in monthly_revenue.items():

    # STEP 3: Compare current revenue with maximum.
    if revenue > highest_revenue:

        # STEP 4: Update maximum values.
        highest_revenue = revenue
        highest_month = month

# STEP 5: Display final result.
print("\nTask 7:")
print("Highest month:", highest_month)
print("Highest revenue:", highest_revenue)

# OUTPUT:
# Task 7:
# Highest month: April
# Highest revenue: 78000


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# Initial values:
# highest_month = None
# highest_revenue = 0
#
# Iteration:
#
# January: 45000 > 0     -> True
# Maximum = 45000
#
# February: 62000 > 45000 -> True
# Maximum = 62000
#
# March: 55000 > 62000    -> False
# Maximum remains 62000
#
# April: 78000 > 62000    -> True
# Maximum = 78000
#
# May: 69000 > 78000      -> False
# Maximum remains 78000
#
# Final:
# highest_month = "April"
# highest_revenue = 78000
#
# NOTE:
# None means no month has been selected yet.
# Starting at 0 works here because all revenues are positive.
# For data that might contain negative values, initialize
# from the first dictionary item instead.


# ============================================================
# TASK 8: BUILD A NEW FILTERED DICTIONARY
# Topic: Iteration + dictionary creation
# ============================================================

employee_experience = {
    "Ali": 1,
    "Sara": 5,
    "Ahmed": 2,
    "Usman": 7,
    "Ayesha": 4
}

# STEP 1: Create an empty dictionary.
experienced_employees = {}

# STEP 2: Iterate through key-value pairs.
for name, years in employee_experience.items():

    # STEP 3: Check experience condition.
    if years >= 4:

        # STEP 4: Add selected employee to new dictionary.
        experienced_employees[name] = years

# STEP 5: Display result.
print("\nTask 8:")
print(experienced_employees)

# OUTPUT:
# {
#     'Sara': 5,
#     'Usman': 7,
#     'Ayesha': 4
# }


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# experienced_employees = {}
#
# Creates an empty dictionary.
#
# experienced_employees[name] = years
#
# Adds a new key-value pair to that dictionary.
#
# Sara:   5 >= 4 -> Add
# Usman:  7 >= 4 -> Add
# Ayesha: 4 >= 4 -> Add
#
# Ali and Ahmed are ignored.
#
# IMPORTANT:
# name is a string.
# It does not have an append() method.
#
# For a dictionary, use:
# new_dictionary[key] = value


# ============================================================
# TASK 9: COUNT SKILLS ACROSS EMPLOYEES
# Topic: Nested iteration
# ============================================================

team_skills = {
    "Ali": ["Python", "SQL", "Pandas"],
    "Sara": ["Python", "Excel"],
    "Ahmed": ["SQL", "Python", "NumPy"],
    "Usman": ["Excel", "Power BI"]
}

# STEP 1: Create an empty dictionary for counts.
skill_counts = {}

# STEP 2: Loop through employees and their skill lists.
for employee_name, skills in team_skills.items():

    # STEP 3: Loop through each employee's skills.
    for skill in skills:

        # STEP 4: Check whether skill already exists.
        if skill in skill_counts:

            # If it exists, increase its count.
            skill_counts[skill] += 1

        else:

            # If it is new, start its count at 1.
            skill_counts[skill] = 1

# STEP 5: Display skill counts.
print("\nTask 9:")
print(skill_counts)

# OUTPUT:
# {
#     'Python': 3,
#     'SQL': 2,
#     'Pandas': 1,
#     'Excel': 2,
#     'NumPy': 1,
#     'Power BI': 1
# }


# ------------------------------------------------------------
# INTERNAL PYTHON LOGIC
# ------------------------------------------------------------

# This task uses a nested loop.
#
# OUTER LOOP:
# Visits each employee.
#
# INNER LOOP:
# Visits every skill belonging to that employee.
#
# Example:
#
# Ali -> ["Python", "SQL", "Pandas"]
#
# Inner loop:
# skill = "Python"
# skill = "SQL"
# skill = "Pandas"
#
# Then Python moves to Sara.
#
# COUNTING LOGIC:
#
# if skill in skill_counts:
#     skill_counts[skill] += 1
#
# else:
#     skill_counts[skill] = 1
#
# First appearance:
# "Python" = 1
#
# Second appearance:
# "Python" = 2
#
# Third appearance:
# "Python" = 3
#
# This pattern is commonly used in data processing.


# ============================================================
# TASK 10: SORT RECORDS BY VALUE
# Topic: sorted() + lambda
# ============================================================

student_scores = {
    "Ali": 85,
    "Sara": 92,
    "Ahmed": 78,
    "Usman": 88,
    "Ayesha": 95
}

# STEP 1: Sort dictionary items by their values.
sorted_scores = sorted(
    student_scores.items(),
    key=lambda item: item[1]
)

# STEP 2: Display lowest to highest.
print("\nTask 10: Lowest to highest")

for name, marks in sorted_scores:
    print(f"{name}: {marks}")

# STEP 3: Sort highest to lowest.
descending_scores = sorted(
    student_scores.items(),
    key=lambda item: item[1],
    reverse=True
)

# STEP 4: Display highest to lowest.
print("\nHighest to lowest:")

for name, marks in descending_scores:
    print(f"{name}: {marks}")

# OUTPUT:
# Task 10: Lowest to highest
# Ahmed: 78
# Ali: 85
# Usman: 88
# Sara: 92
# Ayesha: 95
#
# Highest to lowest:
# Ayesha: 95
# Sara: 92
# Usman: 88
# Ali: 85
# Ahmed: 78


# ------------------------------------------------------------
# UNDERSTAND lambda INTERNALLY
# ------------------------------------------------------------

# student_scores.items()
#
# Produces:
# ("Ali", 85)
# ("Sara", 92)
# ("Ahmed", 78)
# ...
#
# Each item is a tuple.
#
# key=lambda item: item[1]
#
# item represents one tuple.
#
# item[0] -> Student name
# item[1] -> Student marks
#
# Python uses item[1] to decide the sorting order.
#
# reverse=False -> Lowest to highest (default)
# reverse=True  -> Highest to lowest


# ============================================================
# SEPARATE MISTAKES: YOUR ERRORS EXPLAINED AND CORRECTED
# ============================================================


# MISTAKE 1: Using semicolon instead of colon in for loop.
#
# WRONG:
# for name, num in student_marks.items();
#
# REASON:
# Python uses a colon to begin an indented code block.
# A semicolon does not start a loop body.
#
# CORRECT:
for name, num in student_marks.items():
    print(name, num)


# MISTAKE 2: Using .items() when you need only values.
#
# WRONG:
# for sale in sales.items():
#     total += sale
#
# REASON:
# .items() returns a tuple containing:
# (key, value)
#
# Therefore sale is a tuple, not an integer.
# Python cannot add an integer and a tuple.
#
# CORRECT:
total = 0

for sale in sales.values():
    total += sale


# MISTAKE 3: Using len() on an integer.
#
# WRONG:
# total / len(value)
#
# REASON:
# value is the current sale amount, such as 1600.
# len() counts elements in a collection.
# An integer is not a collection.
#
# CORRECT:
average = total / len(sales)


# MISTAKE 4: Calling count() as if it were a built-in function.
#
# WRONG:
# print(count(value))
#
# REASON:
# Python has no general built-in count() function.
# You must create a counter variable or use a collection method.
#
# CORRECT:
passed_count = 0

for name, marks in student_marks.items():
    if marks >= 50:
        passed_count += 1


# MISTAKE 5: Starting enumerate() at zero unintentionally.
#
# YOUR CODE:
# enumerate(employees.items())
#
# REASON:
# enumerate() starts at 0 by default.
#
# CORRECT:
for i, (name, job) in enumerate(employees.items(), start=1):
    print(f"{i}. {name}: {job}")


# MISTAKE 6: Using the wrong variable name.
#
# WRONG:
# employee.items()
#
# REASON:
# Your dictionary is named employees.
# employee and employees are different variable names.
#
# CORRECT:
for name, job in employees.items():
    print(name, job)


# MISTAKE 7: Sorting a string instead of dictionary keys.
#
# WRONG:
# for key, value in employees.items():
#     print(sorted(value))
#
# REASON:
# value is a job-title string.
# sorted("Data Analyst") sorts its individual characters.
#
# That is why you received a list of letters.
#
# CORRECT:
for name in sorted(employees.keys()):
    print(name)


# MISTAKE 8: Sorting an integer.
#
# WRONG:
# for key, value in product_prices.items():
#     print(sorted(value))
#
# REASON:
# value is an integer, such as 2500.
# sorted() requires an iterable.
# An integer cannot be iterated over.
#
# CORRECT:
for product, price in sorted(product_prices.items()):
    print(product, price)


# MISTAKE 9: Trying to convert an integer to int() before sorting.
#
# WRONG:
# sorted(int(value))
#
# REASON:
# int(value) is still an integer.
# Converting it to int does not make it iterable.
#
# CORRECT:
sorted_prices = sorted(product_prices.values())
print(sorted_prices)


# MISTAKE 10: Misspelling values().
#
# WRONG:
# monthly_revenue.vales()
#
# REASON:
# The correct dictionary method is values().
#
# CORRECT:
for revenue in monthly_revenue.values():
    print(revenue)


# MISTAKE 11: Calling max() on one integer.
#
# WRONG:
# for value in monthly_revenue.values():
#     print(max(value))
#
# REASON:
# Each value is already one integer.
# max() expects an iterable when it is used this way.
#
# CORRECT:
highest_revenue = max(monthly_revenue.values())
print(highest_revenue)

# OUTPUT:
# 78000


# MISTAKE 12: Iterating over the result of max().
#
# WRONG:
# for value in max(monthly_revenue.values()):
#     print(value)
#
# REASON:
# max() returns one integer.
# An integer cannot be used as an iterable.
#
# CORRECT:
highest_revenue = max(monthly_revenue.values())
print(highest_revenue)


# MISTAKE 13: Using append() on a string.
#
# WRONG:
# ex_experience = []
# key.append(ex_experience)
#
# REASON:
# key is an employee name, such as "Sara".
# Strings do not have an append() method.
#
# Also, append() adds an element to a list.
#
# CORRECT OPTION A: Use a list.
experienced_names = []

for name, years in employee_experience.items():
    if years >= 4:
        experienced_names.append(name)

print(experienced_names)

# OUTPUT:
# ['Sara', 'Usman', 'Ayesha']


# CORRECT OPTION B: Use a dictionary.
experienced_employees = {}

for name, years in employee_experience.items():
    if years >= 4:
        experienced_employees[name] = years

print(experienced_employees)

# OUTPUT:
# {'Sara': 5, 'Usman': 7, 'Ayesha': 4}


# ============================================================
# MINI HINTS: THINKING INTERNALLY IN PYTHON
# ============================================================

# HINT 1: Understand what a loop receives.
#
# for key in data:
#     -> key
#
# for value in data.values():
#     -> value
#
# for key, value in data.items():
#     -> both


# HINT 2: Inspect values before performing operations.
#
# print(type(sales))
# print(type(sales.items()))
# print(type(sales.values()))
#
# Inside a loop:
# print(type(sale))


# HINT 3: Remember the difference between a tuple and an integer.
#
# ("Monday", 1200) -> tuple
# 1200             -> integer
#
# total += 1200    -> valid
# total += ("Monday", 1200) -> TypeError


# HINT 4: Understand the purpose of each built-in function.
#
# len(data)      -> Count elements
# sum(data)      -> Add numeric elements
# max(data)      -> Find largest element
# min(data)      -> Find smallest element
# sorted(data)   -> Return sorted list
# enumerate(data)-> Add an index to each element


# HINT 5: Understand nested loops.
#
# for employee, skills in team_skills.items():
#     for skill in skills:
#         print(employee, skill)
#
# Outer loop = employee
# Inner loop = individual skill


# HINT 6: Understand dictionary insertion.
#
# counts["Python"] = 1
#
# If the key exists:
# counts["Python"] += 1
#
# If it does not exist:
# counts["Python"] = 1


# HINT 7: Understand sorted() and lambda.
#
# sorted(data.items(), key=lambda item: item[1])
#
# item[0] = key
# item[1] = value
#
# lambda tells sorted() which part to compare.


# HINT 8: Learn to read errors.
#
# SyntaxError:
#     Python cannot understand the written syntax.
#
# TypeError:
#     An operation is being used with an unsuitable type.
#
# NameError:
#     A variable or function name is not defined.
#
# AttributeError:
#     The object does not have the requested attribute or method.
#
# KeyError:
#     A dictionary key does not exist.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Before writing a loop, decide what you need:
#    keys, values, or both.
#
# 2. Use .items() when working with key-value pairs.
#
# 3. Use .values() when calculating totals and averages.
#
# 4. Initialize counters and totals before the loop.
#
# 5. Update counters only when the required condition is true.
#
# 6. Use sorted() on the actual data you want to sort.
#
# 7. Use max() on a collection, not on one integer.
#
# 8. For nested data, understand the outer and inner loop.
#
# 9. When building a dictionary, use:
#       new_dict[key] = value
#
# 10. When building a list, use:
#       new_list.append(value)
#
# 11. Test one loop iteration before writing the complete program.
#
# 12. Use print() to inspect variables while debugging.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK 11: DATA ANALYST TEAM PERFORMANCE REPORT
# Level: Intermediate
# ============================================================

team_performance = {
    "Ali": {
        "role": "Data Analyst",
        "experience": 2,
        "skills": ["Python", "SQL", "Excel"],
        "monthly_sales": 45000
    },
    "Sara": {
        "role": "Python Developer",
        "experience": 5,
        "skills": ["Python", "Pandas", "NumPy"],
        "monthly_sales": 62000
    },
    "Ahmed": {
        "role": "ML Engineer",
        "experience": 3,
        "skills": ["Python", "SQL", "Scikit-learn"],
        "monthly_sales": 55000
    },
    "Usman": {
        "role": "Data Engineer",
        "experience": 7,
        "skills": ["SQL", "Python", "Power BI"],
        "monthly_sales": 78000
    }
}

# REQUIREMENTS:
#
# 1. Display every employee's name and role.
#
# 2. Count the total number of employees.
#
# 3. Calculate total monthly sales.
#
# 4. Calculate average monthly sales.
#
# 5. Find the employee with the highest monthly sales.
#
# 6. Build a new dictionary containing employees
#    with at least 4 years of experience.
#
# 7. Count how many times each skill appears
#    across the complete team.
#
# 8. Sort employees by monthly sales:
#    lowest to highest.
#
# 9. Display employee records with serial numbers
#    starting from 1.
#
# 10. Print a final performance report.
#
# TESTING GOAL:
# Practise .items(), .values(), enumerate(),
# sorted(), lambda, max(), counters,
# nested loops, and dictionary creation.
#
# Work through each requirement separately.
# Do not try to write the entire program at once.