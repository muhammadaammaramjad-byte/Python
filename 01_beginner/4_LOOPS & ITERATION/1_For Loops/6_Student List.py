# ==================================================
# TASK 7: STUDENT LIST
# Topic: enumerate()
# ==================================================


# 1. YOUR ORIGINAL CODE
students = ["Ali", "Sara", "Ahmed", "Ayesha"]

for i in range(0, 3):
    print(f"{i} : {students}")


# ==================================================
# 2. MISTAKES SECTION
# ==================================================

# Mistake 1: range(0, 3)
# Problem: Generates only 0, 1, 2.
# Correction: Use range(0, 4) for four students.

# Mistake 2: {students}
# Problem: Prints the complete list repeatedly.
# Correction: Use {students[i]} to print one student.

# Mistake 3: range(0, 4, 0)
# Problem: Step cannot be zero.
# Error: ValueError
# Correction: Use range(0, 4, 1).

# Mistake 4: Reusing the variable name 'students'
# Problem: You overwrite your list reference.
# Correction: Use a different loop variable, such as i.


# ==================================================
# 3. POLISHED VERSION 1
# Using range() and indexing
# ==================================================

students = ["Ali", "Sara", "Ahmed", "Ayesha"]

for i in range(0, 4):
    print(f"{i + 1}. {students[i]}")


# Expected Output:
# 1. Ali
# 2. Sara
# 3. Ahmed
# 4. Ayesha


# ==================================================
# 4. POLISHED VERSION 2 (BEST)
# Using enumerate()
# ==================================================

students = ["Ali", "Sara", "Ahmed", "Ayesha"]

for number, name in enumerate(students, start=1):
    print(f"{number}. {name}")


# Expected Output:
# 1. Ali
# 2. Sara
# 3. Ahmed
# 4. Ayesha


# ==================================================
# 5. UNDERSTANDING enumerate()
# ==================================================

# enumerate() returns index + item.

students = ["Ali", "Sara", "Ahmed", "Ayesha"]

print(list(enumerate(students, start=1)))


# Output:
# [(1, 'Ali'), (2, 'Sara'), (3, 'Ahmed'), (4, 'Ayesha')]


# ==================================================
# 6. THREE LOOP METHODS
# ==================================================

# Method 1: enumerate()
for number, name in enumerate(students, start=1):
    print(f"{number}. {name}")


# Method 2: range() + indexing
for i in range(len(students)):
    print(f"{i + 1}. {students[i]}")


# Method 3: Normal for loop
for name in students:
    print(name)


# ==================================================
# 7. IMPORTANT CONCEPTS
# ==================================================

# students       = Complete list
# students[i]    = Individual student
# i              = Current index
# i + 1          = Human-friendly numbering
# len(students)  = Total number of students
# enumerate()    = Gets index and item together


# ==================================================
# 8. BEST WAY ADVICE
# ==================================================

# 1. Use enumerate() when you need number + item.
# 2. Use a normal for loop when you only need items.
# 3. Use range(len()) when you specifically need indexes.
# 4. Avoid hardcoding the list length.
# 5. Use meaningful variable names.
# 6. Never print the complete list inside an item loop
#    when you need individual elements.


# ==================================================
# 9. FINAL CHALLENGE
# ==================================================

# Task:
# Create a list of 5 favourite programming languages.
#
# Print each language with its number.
#
# Expected Output:
# 1. Python
# 2. JavaScript
# 3. Java
# 4. C++
# 5. SQL
#
# Rules:
# 1. Use enumerate().
# 2. Start numbering from 1.
# 3. Use an f-string.
# 4. Do not use range().