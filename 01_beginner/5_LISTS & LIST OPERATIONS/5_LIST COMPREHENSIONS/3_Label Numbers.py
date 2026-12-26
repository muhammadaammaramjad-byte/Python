# ============================================================
# TASK 5: LABEL NUMBERS
# Topic: Conditional Expression + List Comprehension
# ============================================================

numbers = [10, 15, 22, 31, 40, 47]

# ------------------------------------------------------------
# METHOD 1: LIST COMPREHENSION (RECOMMENDED)
# ------------------------------------------------------------

number_types = [
    "Even" if x % 2 == 0 else "Odd"
    for x in numbers
]

print(number_types)

# OUTPUT:
# ['Even', 'Odd', 'Even', 'Odd', 'Even', 'Odd']


# ------------------------------------------------------------
# METHOD 2: NORMAL FOR LOOP
# ------------------------------------------------------------

number_types = []

for x in numbers:

    if x % 2 == 0:
        number_types.append("Even")

    else:
        number_types.append("Odd")

print(number_types)

# OUTPUT:
# ['Even', 'Odd', 'Even', 'Odd', 'Even', 'Odd']


# ============================================================
# UNDERSTANDING THE LOGIC
# ============================================================

# Even condition:
# x % 2 == 0
#
# Odd condition:
# x % 2 != 0

# Number   Condition       Result
# 10       10 % 2 == 0     Even
# 15       15 % 2 != 0     Odd
# 22       22 % 2 == 0     Even
# 31       31 % 2 != 0     Odd
# 40       40 % 2 == 0     Even
# 47       47 % 2 != 0     Odd


# ============================================================
# UNDERSTANDING CONDITIONAL EXPRESSIONS
# ============================================================

# GENERAL STRUCTURE:
#
# value_if_true if condition else value_if_false
#
# EXAMPLE:
#
# "Even" if x % 2 == 0 else "Odd"


# ============================================================
# YOUR ORIGINAL CODE
# ============================================================

num = ["even" if x % 2 == 0 else "odd" for x in numbers]

# YOUR LOGIC WAS CORRECT.
# Only the variable name and capitalization differed.


# ============================================================
# COMMON MISTAKES
# ============================================================

# MISTAKE 1:
# ["Even" if x % 2 == 0 for x in numbers]
#
# PROBLEM:
# Missing else.
#
# CORRECT:
# ["Even" if x % 2 == 0 else "Odd" for x in numbers]


# MISTAKE 2:
# ["Even" for x in numbers if x % 2 == 0]
#
# PROBLEM:
# This filters the list.
# It includes only even numbers and removes odd numbers.
#
# CORRECT:
# ["Even" if x % 2 == 0 else "Odd" for x in numbers]


# MISTAKE 3:
# x / 2 == 0
#
# PROBLEM:
# Division is not the correct way to test evenness.
#
# CORRECT:
# x % 2 == 0


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Remember the difference:
#
# FILTER:
# [x for x in numbers if x % 2 == 0]
#
# OUTPUT:
# [10, 22, 40]
#
# LABEL:
# ["Even" if x % 2 == 0 else "Odd" for x in numbers]
#
# OUTPUT:
# ['Even', 'Odd', 'Even', 'Odd', 'Even', 'Odd']
#
# Filtering removes items.
# Conditional expressions replace each item with a result.

# ===========================================================

marks = [35, 50, 67, 89, 92, 42, 75]

# REQUIREMENTS:
#
# 1. Use list comprehension.
# 2. If marks >= 80, label "Excellent".
# 3. If marks >= 50 and below 80, label "Pass".
# 4. Otherwise, label "Fail".
# 5. Store results in student_results.
#
# EXPECTED OUTPUT:
#
# ['Fail', 'Pass', 'Pass', 'Excellent',
#  'Excellent', 'Fail', 'Pass']

student_results = ["Excellent" if mark >= 80 else "Pass" if mark >= 50 else "Fail" for mark in marks]
print(student_results)