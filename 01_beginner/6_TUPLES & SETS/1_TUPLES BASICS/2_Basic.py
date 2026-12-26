# ============================================================
# TASK 7: DEMONSTRATE TUPLE IMMUTABILITY
# Topic: TypeError + Tuple Limitations
# ============================================================


# STEP 1: ORIGINAL TUPLE

numbers = (10, 20, 30, 40)

print("Original tuple:", numbers)


# STEP 2: TRY TO CHANGE THE FIRST ELEMENT

# Uncomment this line to observe the error:
#
# numbers[0] = 99

# ERROR:
# TypeError: 'tuple' object does not support item assignment

# EXPLANATION:
# Tuples are immutable.
# Immutable means their elements cannot be reassigned,
# added, or removed after creation.
#
# Python does not allow:
# numbers[0] = 99


# STEP 3: CREATE A NEW TUPLE USING SLICING + CONCATENATION

new_numbers = (99,) + numbers[1:]

print("New tuple:", new_numbers)

# Output:
# New tuple: (99, 20, 30, 40)


# STEP 4: UNDERSTAND THE OPERATIONS

# numbers[1:] gives:
# (20, 30, 40)

# (99,) creates a single-item tuple:
# (99,)

# + joins two tuples:
# (99,) + (20, 30, 40)

# Final result:
# (99, 20, 30, 40)


# STEP 5: VERIFY THE ORIGINAL TUPLE

print("Original remains unchanged:", numbers)

# Output:
# Original remains unchanged: (10, 20, 30, 40)


# ============================================================
# TASK 8: TUPLE CONTAINING A MUTABLE LIST
# Topic: Mutability Inside Tuples
# ============================================================


# STEP 1: CREATE THE TUPLE

data = ("Python", [10, 20, 30], "Data Science")

print("\nOriginal data:", data)


# STEP 2: ACCESS THE LIST INSIDE THE TUPLE

# Index 0 -> "Python"
# Index 1 -> [10, 20, 30]
# Index 2 -> "Data Science"

inner_list = data[1]

print("Inner list:", inner_list)

# Output:
# Inner list: [10, 20, 30]


# STEP 3: ADD 40 TO THE INNER LIST

inner_list.append(40)

print("After append:", data)

# Output:
# ('Python', [10, 20, 30, 40], 'Data Science')


# STEP 4: CHANGE THE SECOND LIST ELEMENT TO 99

# List indexing starts at zero:
#
# inner_list[0] -> 10
# inner_list[1] -> 20
# inner_list[2] -> 30
# inner_list[3] -> 40

inner_list[1] = 99

print("After modification:", data)

# Expected output:
# ('Python', [10, 99, 30, 40], 'Data Science')


# STEP 5: VERIFY THE TYPES

print("\nOuter object type:", type(data))
print("Inner object type:", type(data[1]))

# Output:
# Outer object type: <class 'tuple'>
# Inner object type: <class 'list'>


# ============================================================
# STEP 6: UNDERSTAND THE MOST IMPORTANT CONCEPT
# ============================================================

# A tuple cannot have its elements reassigned.

# Example:
#
# data[0] = "Java"
#
# This causes TypeError.


# However, a list stored inside a tuple is mutable.

# Example:
#
# data[1].append(50)
#
# This works because data[1] is a list.


# Remember:
#
# Tuple -> Immutable
# List  -> Mutable
#
# The tuple's reference to the list remains unchanged.
# The contents of the list can still be modified.


# ============================================================
# STEP 7: YOUR MISTAKES — EXPLAINED AND CORRECTED
# ============================================================


# MISTAKE 1: Direct tuple assignment

# Your code:
#
# num[0] = 99

# Problem:
# Tuples do not support item assignment.

# Correct:
numbers = (10, 20, 30, 40)

new_numbers = (99,) + numbers[1:]

print("\nCorrected tuple:", new_numbers)


# ------------------------------------------------------------
# MISTAKE 2: Adding an integer directly to a tuple
# ------------------------------------------------------------

# Your code:
#
# num + 99

# Problem:
# Tuple concatenation requires another tuple.
# You cannot concatenate an integer directly.

# Correct:
new_numbers = (99,) + numbers[1:]

# Another valid example:
combined = numbers + (50,)

print("Combined tuple:", combined)

# Output:
# (10, 20, 30, 40, 50)


# ------------------------------------------------------------
# MISTAKE 3: Using append() on a tuple
# ------------------------------------------------------------

# Your code:
#
# num.append(99)

# Problem:
# Tuples do not have an append() method.
# append() belongs to lists.

# Correct:
number_list = list(numbers)
number_list.append(99)
new_numbers = tuple(number_list)

print("Using list conversion:", new_numbers)

# Output:
# (10, 20, 30, 40, 99)

# NOTE:
# This creates a new tuple.
# It does not modify the original tuple.


# ------------------------------------------------------------
# MISTAKE 4: Using insert() on a tuple
# ------------------------------------------------------------

# Your code:
#
# num.insert(99)

# Problem:
# Tuples do not support insert().
# insert() is a list method and requires an index and a value.

# Correct:
number_list = list(numbers)
number_list.insert(0, 99)

new_numbers = tuple(number_list)

print("After insertion:", new_numbers)

# Output:
# (99, 10, 20, 30, 40)


# ------------------------------------------------------------
# MISTAKE 5: Calling append() on the entire tuple
# ------------------------------------------------------------

# Your code:
#
# data.append(40)

# Problem:
# data is a tuple, not a list.
# append() cannot be called on the tuple.

# Correct:
data = ("Python", [10, 20, 30], "Data Science")

data[1].append(40)

print("Correct inner list:", data)

# Output:
# ('Python', [10, 20, 30, 40], 'Data Science')


# ------------------------------------------------------------
# MISTAKE 6: Selecting the wrong tuple index
# ------------------------------------------------------------

# Your code:
#
# data[2].append(40)

# Problem:
# data[2] contains "Data Science".
# It is a string, not a list.
#
# Strings do not have append().

# Correct:
data[1].append(40)

# Remember:
#
# data[0] -> "Python"
# data[1] -> [10, 20, 30]
# data[2] -> "Data Science"


# ============================================================
# STEP 8: MINI PYTHON HINTS
# ============================================================


# HINT 1: Tuple indexing

sample = ("Python", [10, 20, 30], "Data Science")

print(sample[0])  # Python
print(sample[1])  # [10, 20, 30]
print(sample[2])  # Data Science


# HINT 2: Access a nested list element

print(sample[1][0])  # 10
print(sample[1][1])  # 20
print(sample[1][2])  # 30


# HINT 3: Modify a nested list element

sample[1][1] = 99

print(sample)

# Output:
# ('Python', [10, 99, 30], 'Data Science')


# HINT 4: Append to a nested list

sample[1].append(40)

print(sample)

# Output:
# ('Python', [10, 99, 30, 40], 'Data Science')


# HINT 5: Create a new tuple with concatenation

original = (10, 20, 30)

updated = (99,) + original[1:]

print(updated)

# Output:
# (99, 20, 30)


# HINT 6: Convert between list and tuple

my_list = [10, 20, 30]

my_tuple = tuple(my_list)

print(my_tuple)

# Output:
# (10, 20, 30)


# ============================================================
# STEP 9: BEST WAY ADVICE
# ============================================================

# 1. Do not try to modify tuple elements directly.
#
# 2. Use slicing and concatenation to create a new tuple.
#
# 3. Remember that append() and insert() are list methods.
#
# 4. When a tuple contains a list, access the list
#    using the correct tuple index.
#
# 5. Use nested indexing when accessing an element
#    inside a list stored in a tuple.
#
# Example:
#
# data[1]     -> Access the inner list
# data[1][1]  -> Access its second element
#
# 6. Always check the object type when you encounter
#    an AttributeError.
#
# PROFESSIONAL TIP:
# A tuple can contain mutable objects.
# The tuple itself remains immutable, but those
# mutable objects can still change internally.


# ============================================================
# STEP 10: ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK 9: STUDENT RECORD MODIFICATION ANALYZER
#
# Topic:
# Tuple Immutability + Nested List Modification
#
# DATA:

student = ("Ali", [75, 80, 85], "Data Science")

# REQUIREMENTS:
#
# 1. Access the marks list inside the tuple.
#    Store it in student_marks.
#
# 2. Add 90 to the marks list using append().
#
# 3. Change the second mark from 80 to 95.
#
# 4. Create a NEW tuple named updated_student.
#    Its first element must be "Ahmed".
#    Keep the updated marks list.
#    Keep the original course name.
#
# 5. Print both tuples.
#
# EXPECTED OUTPUT:
#
# Original student:
# ('Ali', [75, 95, 85, 90], 'Data Science')
#
# Updated student:
# ('Ahmed', [75, 95, 85, 90], 'Data Science')
#
# RULE:
# Do not directly assign a new value to a tuple element.
# Use list operations and tuple concatenation.
#
# YOUR TURN:
# Solve the task independently.

# ============================================================

# 1. Original student record
student = ("Ali", [75, 80, 85], "Data Science")

# 2. Access the marks list inside the tuple
student_marks = student[1]

# 3. Add a new mark
student_marks.append(90)

# 4. Change the second mark from 80 to 95
student_marks[1] = 95

# 5. Create a new tuple using tuple concatenation
updated_student = ("Ahmed",) + student[1:]

# 6. Display both tuples
print("Original student:")
print(student)

print("\nUpdated student:")
print(updated_student)
