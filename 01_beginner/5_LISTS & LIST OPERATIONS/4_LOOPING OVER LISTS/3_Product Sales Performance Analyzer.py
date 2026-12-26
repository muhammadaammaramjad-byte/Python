# ============================================================
# TASK 11: PRODUCT SALES PERFORMANCE ANALYZER
# Topic: zip() + enumerate() + conditions + append()
# ============================================================

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
quantities = [2, 10, 5, 3, 4]
prices = [80000, 1500, 2500, 30000, 12000]


# ------------------------------------------------------------
# STEP 1: INITIALIZE VARIABLES
# ------------------------------------------------------------

total = 0

high_value_products = []
low_value_products = []


# ------------------------------------------------------------
# STEP 2: LOOP THROUGH ALL THREE LISTS
# ------------------------------------------------------------

print("PRODUCT SALES:")

for index, (product, quantity, price) in enumerate(
    zip(products, quantities, prices), start=1
):

    # Calculate individual product revenue.
    revenue = quantity * price

    # Add revenue to the running total.
    total += revenue

    # Display numbered product information.
    print(f"{index}. {product}: {revenue}")

    # --------------------------------------------------------
    # STEP 3: CHECK HIGH-VALUE PRODUCTS
    # --------------------------------------------------------

    if revenue >= 50000:

        high_value_products.append(product)

    # --------------------------------------------------------
    # STEP 4: CHECK LOW-VALUE PRODUCTS
    # --------------------------------------------------------

    elif revenue < 10000:

        low_value_products.append(product)


# ------------------------------------------------------------
# STEP 5: DISPLAY FINAL RESULTS
# ------------------------------------------------------------

print("\nTotal revenue:", total)

print("High-value products:", high_value_products)

print("Low-value products:", low_value_products)


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# PRODUCT SALES:
# 1. Laptop: 160000
# 2. Mouse: 15000
# 3. Keyboard: 12500
# 4. Monitor: 90000
# 5. Printer: 48000
#
# Total revenue: 325500
# High-value products: ['Laptop', 'Monitor']
# Low-value products: []


# ============================================================
# UNDERSTANDING THE LOGIC
# ============================================================

# 1. zip() COMBINES CORRESPONDING VALUES
#
# zip(products, quantities, prices)
#
# First iteration:
# ("Laptop", 2, 80000)
#
# Second iteration:
# ("Mouse", 10, 1500)
#
# Third iteration:
# ("Keyboard", 5, 2500)


# 2. enumerate() ADDS AN INDEX
#
# enumerate(..., start=1)
#
# First iteration:
# (1, ("Laptop", 2, 80000))
#
# Second iteration:
# (2, ("Mouse", 10, 1500))
#
# Third iteration:
# (3, ("Keyboard", 5, 2500))


# 3. MULTIPLICATION CALCULATES REVENUE
#
# quantity * price
#
# Laptop:
# 2 * 80000 = 160000
#
# Mouse:
# 10 * 1500 = 15000


# 4. ACCUMULATOR CALCULATES TOTAL REVENUE
#
# total = 0
#
# total += revenue
#
# After Laptop:   160000
# After Mouse:   175000
# After Keyboard: 187500
# After Monitor:  277500
# After Printer:  325500


# 5. CONDITIONS CLASSIFY PRODUCTS
#
# if revenue >= 50000:
#     high_value_products.append(product)
#
# elif revenue < 10000:
#     low_value_products.append(product)


# ============================================================
# MISTAKES: EXPLANATION AND CORRECTION
# ============================================================

# MISTAKE 1:
# for index, pro in enumerate(pro, start=1):
#
# PROBLEM:
# pro has not been defined.
#
# CORRECT:
# for index, pro in enumerate(products, start=1):
#
# Remember:
# products = list
# pro = individual product


# MISTAKE 2:
# for pro, qua, pri in zip(pro, qua, pri):
#
# PROBLEM:
# You used individual variable names instead of your lists.
#
# CORRECT:
# zip(products, quantities, prices)


# MISTAKE 3:
# if pro >= 50000:
#
# PROBLEM:
# pro contains a string such as "Laptop".
# You cannot compare a string with an integer.
#
# CORRECT:
# if revenue >= 50000:
#
# IMPORTANT:
# Compare the numerical result, not the product name.


# MISTAKE 4:
# if products >= high_value_pro:
#
# PROBLEM:
# products is an entire list.
# high_value_pro is an integer.
#
# You need to compare one product's revenue against
# the numerical threshold.
#
# CORRECT:
# if revenue >= 50000:


# MISTAKE 5:
# high_value_pro = 50000
#
# PROBLEM:
# You used a threshold variable where you needed
# a list to store product names.
#
# CORRECT:
# high_value_threshold = 50000
# high_value_products = []
#
# These variables have different purposes:
# threshold = comparison value
# list = storage for matching products


# MISTAKE 6:
# len(high_value_pro)
#
# PROBLEM:
# len() measures the length of a collection.
# It cannot measure the value of an integer.
#
# CORRECT:
# revenue >= 50000


# MISTAKE 7:
# Nested loops:
#
# for index, pro in enumerate(products):
#     for pro, qua, pri in zip(...):
#
# PROBLEM:
# The inner loop repeats the entire product list
# for every outer-loop iteration.
#
# This causes repeated calculations.
#
# CORRECT:
# Use one loop:
#
# for index, (product, quantity, price) in enumerate(
#     zip(products, quantities, prices), start=1
# ):
#     ...


# ============================================================
# MINI PYTHON HINTS
# ============================================================

# ZIP + ENUMERATE TOGETHER:
#
# for index, (name, mark) in enumerate(
#     zip(students, marks), start=1
# ):
#     print(index, name, mark)


# ACCUMULATOR:
#
# total = 0
# total += revenue


# CONDITIONAL STORAGE:
#
# if revenue >= 50000:
#     result.append(product)


# STRING FORMATTING:
#
# print(f"{index}. {product}: {revenue}")


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Before comparing anything, ask:
#
# What type of value does this variable contain?
#
# product  -> str
# quantity -> int
# price    -> int
# revenue  -> int
#
# Therefore:
#
# product >= 50000   # Incorrect
# revenue >= 50000   # Correct
#
# Professional habit:
# Give variables descriptive names.
# Avoid confusing pro, qua, pri, sub and high_pro
# when working with multiple data sources.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK 12: STUDENT PERFORMANCE CLASSIFIER
# ============================================================

students = ["Ali", "Sara", "Ahmed", "Ayesha", "Usman"]
marks = [85, 92, 58, 95, 72]

# REQUIREMENTS:
#
# 1. Use enumerate() and zip() together.
#
# 2. Print each student with their numbered position
#    and marks.
#
# 3. Calculate total marks using an accumulator.
#
# 4. Create three empty lists:
#
#    excellent_students = []
#    passing_students = []
#    failing_students = []
#
# 5. Classify students:
#
#    Marks >= 90:
#        Excellent
#
#    Marks >= 60 and below 90:
#        Passing
#
#    Marks < 60:
#        Failing
#
# 6. Add student names to the correct lists using append().
#
# 7. Calculate the average marks.
#
# 8. Print all three lists and the average.
#
# EXPECTED OUTPUT:
#
# STUDENT PERFORMANCE:
# 1. Ali: 85
# 2. Sara: 92
# 3. Ahmed: 58
# 4. Ayesha: 95
# 5. Usman: 72
#
# Total marks: 402
# Average marks: 80.4
#
# Excellent students: ['Sara', 'Ayesha']
# Passing students: ['Ali', 'Usman']
# Failing students: ['Ahmed']
#
# RULE:
# Use one loop only. Do not use sum().

# ===========================================================


# ============================================================
# TASK: STUDENT PERFORMANCE ANALYSIS
# Topic: enumerate() + zip() + accumulator + classification
# ============================================================

# 1. STUDENT DATA
students = ["Ali", "Sara", "Ahmed", "Ayesha", "Usman"]
marks = [85, 92, 58, 95, 72]

# 2. CREATE EMPTY CLASSIFICATION LISTS
excellent_students = []
passing_students = []
failing_students = []

# 3. INITIALIZE ACCUMULATOR
total = 0

# 4. DISPLAY STUDENT PERFORMANCE
print("STUDENT PERFORMANCE:")

# 5. LOOP THROUGH STUDENTS AND MARKS TOGETHER
for index, (student, mark) in enumerate(
    zip(students, marks), start=1
):

    # Display numbered student and marks.
    print(f"{index}. {student}: {mark}")

    # Add current mark to the running total.
    total += mark

    # Classify the student.
    if mark >= 90:
        excellent_students.append(student)

    elif mark >= 60:
        passing_students.append(student)

    else:
        failing_students.append(student)

# 6. CALCULATE AVERAGE AFTER THE LOOP
average = total / len(marks)

# 7. DISPLAY FINAL REPORT
print("\nTotal marks:", total)
print("Average marks:", average)

print("Excellent students:", excellent_students)
print("Passing students:", passing_students)
print("Failing students:", failing_students)
