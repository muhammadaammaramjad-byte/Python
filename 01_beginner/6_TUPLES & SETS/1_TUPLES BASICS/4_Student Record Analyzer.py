# ==========================================
# TASK 10: STUDENT RECORD ANALYZER
# Topic: Mixed Tuple Operations
# ==========================================

# Step 1: Create the student record
student = ("Ali", 20, "Computer Science", 85, 90, 85, 78)


# Step 2: Extract the student's name
name = student[0]


# Step 3: Extract the student's age
age = student[1]


# Step 4: Extract all marks using slicing
marks = student[3:]


# Step 5: Count how many times 85 appears
count_85 = marks.count(85)


# Step 6: Find the highest mark
highest_mark = max(marks)


# Step 7: Calculate the total tuple elements
record_length = len(student)


# Step 8: Display the results
print("Name:", name)
print("Age:", age)
print("Marks:", marks)
print("85 appears:", count_85)
print("Highest mark:", highest_mark)
print("Record length:", record_length)


# ==========================================
# EXPECTED OUTPUT
# ==========================================

# Name: Ali
# Age: 20
# Marks: (85, 90, 85, 78)
# 85 appears: 2
# Highest mark: 90
# Record length: 7


# ==========================================
# 2. UNDERSTAND TUPLE INDEXING
# ==========================================

# Student record:
#
# Index:  0     1    2                    3   4   5   6
# Value:  Ali   20   Computer Science     85  90  85  78
#
# Python indexing starts from 0.

name = student[0]
age = student[1]

# Your original mistake:
# age = student[2]
#
# student[2] contains "Computer Science",
# not the student's age.


# ==========================================
# 3. UNDERSTAND SLICING
# ==========================================

# student[3:]
#
# Start at index 3.
# Continue until the end of the tuple.

marks = student[3:]

# Result:
# (85, 90, 85, 78)

# Important:
# Your task says "all three marks",
# but the provided record contains FOUR marks:
# 85, 90, 85, 78.
#
# Therefore, student[3:] correctly extracts all
# four marks.


# ==========================================
# 4. YOUR MISTAKES: EXPLAINED AND CORRECTED
# ==========================================

# MISTAKE 1: Using the wrong index

# Incorrect:
# age = student[2]

# Correct:
age = student[1]

# Reason:
# Index 1 contains the integer 20.


# MISTAKE 2: Assigning print() to a variable

# Your original approach:
# name = print("Name:", student[0])

# It displays the name, but name becomes None.
#
# Why?
# print() displays information and returns None.

# Better approach:
name = student[0]
print("Name:", name)

# Rule:
# Store the value first.
# Print the value separately.


# MISTAKE 3: Calling max() as a tuple method

# Incorrect:
# student.max()

# Reason:
# Tuples do not have a .max() method.

# Correct:
highest_mark = max(student[3:])

# max() is a built-in Python function.


# MISTAKE 4: Applying max() to a mixed tuple

# Incorrect:
# max(student)

# Reason:
# The tuple contains strings and integers.
# Python cannot compare these mixed values
# to determine one maximum.

# Correct:
max(student[3:])

# Extract numeric marks first, then calculate max.


# ==========================================
# 5. MINI HINTS: PYTHON INTERNAL LOGIC
# ==========================================

# Indexing:
# tuple[index] -> extracts one element.

# Slicing:
# tuple[start:stop] -> extracts multiple elements.
# The stop index is excluded.

# Counting:
# tuple.count(value) -> counts occurrences.

# Maximum:
# max(iterable) -> returns the largest value.

# Length:
# len(iterable) -> counts the elements.

# Example:
numbers = (10, 20, 30, 20)

print(numbers[0])       # 10
print(numbers[1:3])     # (20, 30)
print(numbers.count(20)) # 2
print(max(numbers))     # 30
print(len(numbers))     # 4


# ==========================================
# 6. BEST WAY ADVICE
# ==========================================

# For mixed tuples:
#
# 1. Identify the data structure.
# 2. Check the index positions.
# 3. Extract the correct data type.
# 4. Apply the appropriate operation.
#
# Example:
#
# Mixed tuple -> extract marks -> max(marks)
#
# Avoid applying numerical functions directly
# to tuples containing unrelated data types.


# ==========================================
# 7. PROFESSIONAL TESTING TASK
# ==========================================

# TASK: DATA SCIENCE STUDENT PERFORMANCE ANALYZER
#
# Set:
#
# student = (
#     "Sara",
#     21,
#     "Data Science",
#     92,
#     85,
#     92,
#     76,
#     88
# )
#
# Requirements:
#
# 1. Extract the student's name and age.
# 2. Extract all marks using slicing.
# 3. Count how many times 92 appears.
# 4. Find the highest mark using max().
# 5. Find the lowest mark using min().
# 6. Calculate the total marks using sum().
# 7. Calculate the record length using len().
#
# Expected output:
#
# Name: Sara
# Age: 21
# Marks: (92, 85, 92, 76, 88)
# 92 appears: 2
# Highest mark: 92
# Lowest mark: 76
# Total marks: 433
# Record length: 8
#
# Complete this task independently.