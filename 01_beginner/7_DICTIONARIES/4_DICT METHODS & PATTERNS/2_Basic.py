# ============================================================
# TASK 3: PRODUCT INVENTORY COUNTER
# Topic: Counter Pattern with Dictionary.get()
# ============================================================

# STEP 1: Store the purchased products.
purchased_products = [
    "Laptop", "Mouse", "Keyboard",
    "Mouse", "Laptop", "Monitor",
    "Mouse", "Keyboard", "Laptop"
]

# STEP 2: Create an empty dictionary.
product_count = {}

# STEP 3: Visit each product and update its frequency.
for product in purchased_products:

    # get(product, 0):
    # If product exists, return its current count.
    # If product does not exist, return 0.

    product_count[product] = product_count.get(product, 0) + 1

# STEP 4: Display the frequency dictionary.
print("Product Frequencies:")
print(product_count)

# STEP 5: Count total purchases.
total_purchases = len(purchased_products)

print("Total Purchases:", total_purchases)


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# Product Frequencies:
# {'Laptop': 3, 'Mouse': 3, 'Keyboard': 2, 'Monitor': 1}
# Total Purchases: 9


# ------------------------------------------------------------
# HOW PYTHON WORKS INTERNALLY: STEP BY STEP
# ------------------------------------------------------------

# The loop visits each item in order.
#
# First iteration:
# product = "Laptop"
# product_count.get("Laptop", 0) -> 0
# 0 + 1 -> 1
# Dictionary becomes: {'Laptop': 1}
#
# Second iteration:
# product = "Mouse"
# product_count.get("Mouse", 0) -> 0
# 0 + 1 -> 1
# Dictionary becomes: {'Laptop': 1, 'Mouse': 1}
#
# Third iteration:
# product = "Keyboard"
# product_count.get("Keyboard", 0) -> 0
# 0 + 1 -> 1
# Dictionary becomes:
# {'Laptop': 1, 'Mouse': 1, 'Keyboard': 1}
#
# Fourth iteration:
# product = "Mouse"
# product_count.get("Mouse", 0) -> 1
# 1 + 1 -> 2
# Dictionary becomes:
# {'Laptop': 1, 'Mouse': 2, 'Keyboard': 1}
#
# The same process continues until all 9 products are visited.
#
# FINAL RESULT:
# Laptop   = 3
# Mouse    = 3
# Keyboard = 2
# Monitor  = 1


# ============================================================
# TASK 4: COUNT STUDENT GRADES
# Topic: Frequency Counting + Most Frequent Grade
# ============================================================

# STEP 1: Store the grades.
grades = [
    "A", "B", "A", "C", "B",
    "A", "D", "C", "B", "A"
]

# STEP 2: Create an empty dictionary.
grade_frequency = {}

# STEP 3: Count each grade.
for grade in grades:

    grade_frequency[grade] = grade_frequency.get(grade, 0) + 1

# STEP 4: Print each grade and its frequency.
print("\nGrade Frequencies:")

for grade, frequency in grade_frequency.items():
    print(f"Grade {grade}: {frequency}")

# STEP 5: Find the most frequent grade.
# max() finds the largest frequency.
# key=grade_frequency.get tells Python to compare dictionary values.

most_frequent_grade = max(grade_frequency, key=grade_frequency.get)

print("Most Frequent Grade:", most_frequent_grade)
print("Highest Frequency:", grade_frequency[most_frequent_grade])


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# Grade Frequencies:
# Grade A: 4
# Grade B: 3
# Grade C: 2
# Grade D: 1
# Most Frequent Grade: A
# Highest Frequency: 4


# ------------------------------------------------------------
# HOW PYTHON WORKS INTERNALLY: STEP BY STEP
# ------------------------------------------------------------

# First iteration:
# grade = "A"
# grade_frequency.get("A", 0) -> 0
# 0 + 1 -> 1
#
# Second iteration:
# grade = "B"
# grade_frequency.get("B", 0) -> 0
# 0 + 1 -> 1
#
# Third iteration:
# grade = "A"
# grade_frequency.get("A", 0) -> 1
# 1 + 1 -> 2
#
# Fourth iteration:
# grade = "C"
# grade_frequency.get("C", 0) -> 0
# 0 + 1 -> 1
#
# FINAL DICTIONARY:
# {'A': 4, 'B': 3, 'C': 2, 'D': 1}
#
# max(grade_frequency, key=grade_frequency.get)
#
# Python checks:
# A -> 4
# B -> 3
# C -> 2
# D -> 1
#
# The largest value is 4.
# Therefore, the result is "A".


# ============================================================
# IMPORTANT PYTHON MECHANICS
# ============================================================

# 1. THE COUNTER PATTERN
#
# dictionary[item] = dictionary.get(item, 0) + 1
#
# This is the standard frequency-counting pattern.
#
# 2. VARIABLE CONSISTENCY
#
# for product in purchased_products:
#     product_count[product] = product_count.get(product, 0) + 1
#
# product is the current loop item.
# Use the same variable inside get().
#
# 3. DICTIONARY ACCESS
#
# product_count["Laptop"]
# Returns the value associated with "Laptop".
#
# product_count.get("Laptop", 0)
# Returns the value if found, otherwise 0.
#
# 4. DICTIONARY ITEMS
#
# for key, value in product_count.items():
#     print(key, value)
#
# .items() produces key-value pairs.
# Python unpacks each pair into key and value.
#
# 5. MAXIMUM VALUE
#
# max(grade_frequency.values())
# Returns the highest frequency: 4.
#
# max(grade_frequency, key=grade_frequency.get)
# Returns the key with the highest frequency: "A".
#
# 6. TOTAL ELEMENTS
#
# len(purchased_products)
# Counts all list elements, including repeated products.
#
# len(product_count)
# Counts unique dictionary keys, not total purchases.


# ============================================================
# YOUR MISTAKES: REASONS AND CORRECTED VERSIONS
# ============================================================

# MISTAKE 1: WRONG VARIABLE INSIDE get()
#
# Your code:
#
# for pu in pur:
#     fre[pu] = fre.get(skill, 0) + 1
#
# ERROR:
# NameError: name 'skill' is not defined
#
# REASON:
# You defined the loop variable as pu.
# But you used skill inside get().
# Python cannot find a variable named skill.
#
# CORRECT:
#
# for pu in pur:
#     fre[pu] = fre.get(pu, 0) + 1
#
# RULE:
# Use the current loop variable consistently.


# MISTAKE 2: MISSING COMMA BETWEEN LIST ITEMS
#
# Your attempted code:
#
# pur = [
#     "Laptop", "Mouse", "Keyboard", 1
#     "Mouse", "Laptop", "Monitor",
#     "Mouse", "Keyboard", "Laptop"
# ]
#
# REASON:
# You inserted 1 without a comma after it.
# Adjacent string literals can be joined automatically,
# so this may not produce the list you intended.
#
# CORRECT:
#
# pur = [
#     "Laptop", "Mouse", "Keyboard", 1,
#     "Mouse", "Laptop", "Monitor",
#     "Mouse", "Keyboard", "Laptop"
# ]
#
# NOTE:
# The integer 1 becomes another list element.
# Your counter can count it too, because dictionary keys
# can be integers as well as strings.


# MISTAKE 3: CONFUSING COUNTING WITH GROUPING
#
# You wrote:
#
# employees = [
#     ("Ali", "Data Analyst"),
#     ("Sara", "Developer"),
#     ("Ahmed", "Data Analyst"),
#     ("Usman", "Developer")
# ]
#
# boss = {}
#
# for key, value in employees:
#     boss.setdefault(key, []).append(value)
#
# RESULT:
# {
#     'Ali': ['Data Analyst'],
#     'Sara': ['Developer'],
#     'Ahmed': ['Data Analyst'],
#     'Usman': ['Developer']
# }
#
# REASON:
# You grouped employees by their names.
# Each employee name is unique, so each list has one job title.
#
# Your second loop:
#
# for key, value in employees:
#     boss.setdefault(value, []).append(key)
#
# This groups employees by their job title.
#
# RESULT AFTER THE SECOND LOOP:
# {
#     'Ali': ['Data Analyst'],
#     'Sara': ['Developer'],
#     'Ahmed': ['Data Analyst'],
#     'Usman': ['Developer'],
#     'Data Analyst': ['Ali', 'Ahmed'],
#     'Developer': ['Sara', 'Usman']
# }
#
# BETTER:
# Use a fresh dictionary when you want a separate grouping result.
#
# employees_by_role = {}
#
# for name, role in employees:
#     employees_by_role.setdefault(role, []).append(name)
#
# RESULT:
# {
#     'Data Analyst': ['Ali', 'Ahmed'],
#     'Developer': ['Sara', 'Usman']
# }
#
# IMPORTANT DIFFERENCE:
# Counter pattern:
# counts[item] = counts.get(item, 0) + 1
#
# Grouping pattern:
# groups.setdefault(key, []).append(item)
#
# Counting stores numbers.
# Grouping stores lists of related items.


# MISTAKE 4: JOINING TWO STATEMENTS WITHOUT A NEW LINE
#
# Your attempted code:
#
# ]purchased_products = [
#
# REASON:
# Python expected the list to finish.
# But you immediately started another assignment
# on the same line without a separator.
#
# CORRECT:
#
# employees = [
#     ("Ali", "Data Analyst"),
#     ("Sara", "Developer")
# ]
#
# purchased_products = [
#     "Laptop", "Mouse"
# ]
#
# Put separate statements on separate lines.


# MISTAKE 5: USING list.count() TO CHECK A MISSING VALUE
#
# Your code:
#
# purchased_products.count("House")
#
# OUTPUT:
# 0
#
# EXPLANATION:
# This is valid Python.
# list.count(value) counts how many times a value appears.
# If it does not exist, the result is 0.
#
# However, when counting every unique item in a list,
# a dictionary counter is more useful than repeatedly
# calling list.count().


# ============================================================
# MINI HINTS: HOW TO THINK IN PYTHON
# ============================================================

# HINT 1:
# Before writing a loop, identify:
# - What collection am I visiting?
# - What is one item called?
# - Where should I store the result?
#
# HINT 2:
# For frequency counting, think:
# "Have I counted this item before?"
#
# get(item, 0) answers that question safely.
#
# HINT 3:
# A dictionary assignment updates or creates a key:
#
# counts["Laptop"] = 3
#
# If "Laptop" exists, its value changes.
# If it does not exist, Python creates the key.
#
# HINT 4:
# Do not confuse these:
#
# list.count("A")       # Counts one selected value.
# len(my_list)          # Counts all list elements.
# len(my_dictionary)    # Counts dictionary keys.
# dictionary.get("A", 0) # Safely retrieves a value.
#
# HINT 5:
# When using max(), identify what you want:
#
# max(numbers)                         # Largest number.
# max(dictionary.values())             # Largest dictionary value.
# max(dictionary, key=dictionary.get)  # Key with largest value.
#
# HINT 6:
# Python executes a loop from top to bottom.
# Each iteration updates the dictionary.
# The final print runs after the loop finishes.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Use descriptive variable names:
#    product, product_count, grade_frequency.
#
# 2. Use get() for safe counting.
#
# 3. Use .items() when you need both keys and values.
#
# 4. Use max(dictionary, key=dictionary.get) to find
#    the key associated with the highest value.
#
# 5. Use len(original_list) to count total purchases.
#
# 6. Test your dictionary with a small list first:
#
#    items = ["A", "B", "A"]
#    counts = {}
#
#    for item in items:
#        counts[item] = counts.get(item, 0) + 1
#
#    print(counts)
#
#    Output: {'A': 2, 'B': 1}
#
# This small test makes it easier to understand
# the counter pattern before using larger datasets.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK 5: DATA SCIENCE COURSE ENROLLMENT ANALYZER
# Topic: Frequency Counting + Dictionary Analysis
# ============================================================

enrollments = [
    "Python", "SQL", "Statistics",
    "Python", "Machine Learning",
    "SQL", "Python", "Statistics",
    "Data Visualization", "SQL",
    "Python", "Machine Learning"
]

# REQUIREMENTS:
#
# 1. Create an empty dictionary called course_frequency.
#
# 2. Count each course using the get() counter pattern.
#
# 3. Print the complete frequency dictionary.
#
# 4. Print every course and its enrollment count
#    using .items().
#
# 5. Calculate and print the total number of enrollments.
#
# 6. Calculate and print the number of unique courses.
#
# 7. Find and print the most popular course.
#
# 8. Find and print its enrollment count.
#
# 9. Calculate the total number of enrollments again
#    using sum(course_frequency.values()).
#
# 10. Compare both total calculations using ==.
#
# RULES:
# - Use a for loop.
# - Use dictionary.get().
# - Use .items() and .values().
# - Use max() for the most popular course.
# - Do not use collections.Counter.
# - Do not use list.count().
#
# TESTING GOAL:
# Demonstrate that you understand how to count,
# inspect, and analyze dictionary data independently.
#
# ============================================================


# ============================================================
# TASK: COURSE ENROLLMENT FREQUENCY ANALYZER
# Topic: Dictionary + get() + items() + values() + max()
# ============================================================

enrollments = [
    "Python", "SQL", "Statistics",
    "Python", "Machine Learning",
    "SQL", "Python", "Statistics",
    "Data Visualization", "SQL",
    "Python", "Machine Learning"
]

# 1. Create an empty dictionary.
course_frequency = {}

# 2. Count each course using the get() counter pattern.
for course in enrollments:
    course_frequency[course] = course_frequency.get(course, 0) + 1

# 3. Print the complete frequency dictionary.
print("Course frequency:", course_frequency)

# 4. Print every course and its enrollment count.
print("\nIndividual course enrollments:")

for course, count in course_frequency.items():
    print(course, ":", count)

# 5. Calculate total enrollments using the original list.
total_enrollments = len(enrollments)

print("\nTotal enrollments:", total_enrollments)

# 6. Calculate the number of unique courses.
unique_courses = len(course_frequency)

print("Number of unique courses:", unique_courses)

# 7. Find the most popular course using max().
most_popular_course = max(
    course_frequency,
    key=course_frequency.get
)

# 8. Find its enrollment count.
most_popular_count = course_frequency[most_popular_course]

print("Most popular course:", most_popular_course)
print("Its enrollment count:", most_popular_count)

# 9. Calculate total enrollments using dictionary values.
total_from_values = sum(course_frequency.values())

print("Total using dictionary values:", total_from_values)

# 10. Compare both total calculations.
totals_match = total_enrollments == total_from_values

print("Do both totals match?", totals_match)


# Course frequency: {'Python': 4, 'SQL': 3, 'Statistics': 2, 'Machine Learning': 2, 'Data Visualization': 1}

# Individual course enrollments:
# Python : 4
# SQL : 3
# Statistics : 2
# Machine Learning : 2
# Data Visualization : 1

# Total enrollments: 12
# Number of unique courses: 5
# Most popular course: Python
# Its enrollment count: 4
# Total using dictionary values: 12
# Do both totals match? True