# ============================================================
# TASK: MERGE STUDENT DICTIONARIES
# Topic: Dictionary Merging with the | Operator
# ============================================================

# STEP 1: Create the personal information dictionary.
personal_info = {
    "name": "Sara",
    "age": 21,
    "city": "Multan"
}

# STEP 2: Create the academic information dictionary.
academic_info = {
    "course": "Data Science",
    "semester": 2,
    "age": 22
}

# STEP 3: Merge both dictionaries using |.
student_record = personal_info | academic_info

# STEP 4: Print the merged dictionary.
print("Merged Student Record:")
print(student_record)

# STEP 5: Check which age is stored.
print("\nStored Age:", student_record["age"])

# STEP 6: Confirm the original dictionary is unchanged.
print("\nOriginal Personal Information:")
print(personal_info)


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Merged Student Record:
# {
#     'name': 'Sara',
#     'age': 22,
#     'city': 'Multan',
#     'course': 'Data Science',
#     'semester': 2
# }
#
# Stored Age: 22
#
# Original Personal Information:
# {
#     'name': 'Sara',
#     'age': 21,
#     'city': 'Multan'
# }


# ============================================================
# HOW PYTHON WORKS INTERNALLY: STEP BY STEP
# ============================================================

# STEP 1: UNDERSTAND THE FIRST DICTIONARY
#
# personal_info = {
#     "name": "Sara",
#     "age": 21,
#     "city": "Multan"
# }
#
# It contains three key-value pairs:
#
# name -> Sara
# age  -> 21
# city -> Multan


# STEP 2: UNDERSTAND THE SECOND DICTIONARY
#
# academic_info = {
#     "course": "Data Science",
#     "semester": 2,
#     "age": 22
# }
#
# It also contains three key-value pairs:
#
# course   -> Data Science
# semester -> 2
# age      -> 22


# STEP 3: EXECUTE THE UNION OPERATOR
#
# student_record = personal_info | academic_info
#
# Python creates a NEW dictionary.
#
# First, it copies the key-value pairs from personal_info:
#
# {
#     "name": "Sara",
#     "age": 21,
#     "city": "Multan"
# }
#
# Next, it adds the pairs from academic_info.
#
# "course" does not exist:
# Add "course": "Data Science"
#
# "semester" does not exist:
# Add "semester": 2
#
# "age" already exists:
# Replace 21 with 22.
#
# FINAL RESULT:
#
# {
#     "name": "Sara",
#     "age": 22,
#     "city": "Multan",
#     "course": "Data Science",
#     "semester": 2
# }


# STEP 4: UNDERSTAND KEY CONFLICTS
#
# Both dictionaries contain:
#
# personal_info["age"] = 21
# academic_info["age"] = 22
#
# When merging:
#
# personal_info | academic_info
#
# The RIGHT dictionary wins.
#
# Result:
# student_record["age"] -> 22
#
# IMPORTANT RULE:
# In a | b, values from b overwrite matching keys in a.


# STEP 5: CHECK ORIGINAL DATA
#
# print(personal_info)
#
# OUTPUT:
# {'name': 'Sara', 'age': 21, 'city': 'Multan'}
#
# Why is the age still 21?
#
# Because | creates a new dictionary.
# It does not modify either original dictionary.
#
# Therefore:
#
# personal_info is unchanged.
# academic_info is unchanged.
# student_record contains the merged result.


# ============================================================
# UNDERSTANDING sorted() AND DICTIONARY KEYS
# ============================================================

# YOUR COMMAND:
#
# sorted(com)
#
# OUTPUT:
#
# ['age', 'city', 'course', 'name', 'semester']
#
# WHY?
#
# Iterating over a dictionary directly gives its keys.
# sorted() sorts those keys alphabetically.
#
# It returns a NEW LIST.
# It does not modify the original dictionary.
#
# TRY THESE:

# 1. Sort dictionary keys.
print("\nSorted Keys:")
print(sorted(student_record))

# OUTPUT:
# ['age', 'city', 'course', 'name', 'semester']

# 2. Sort dictionary keys and values as pairs.
print("\nSorted Items:")
print(sorted(student_record.items()))

# OUTPUT:
# [
#     ('age', 22),
#     ('city', 'Multan'),
#     ('course', 'Data Science'),
#     ('name', 'Sara'),
#     ('semester', 2)
# ]

# 3. Display dictionary values.
print("\nDictionary Values:")
print(list(student_record.values()))

# OUTPUT:
# ['Sara', 22, 'Multan', 'Data Science', 2]


# ============================================================
# OTHER WAYS TO MERGE DICTIONARIES
# ============================================================

# METHOD 1: UNION OPERATOR |
#
# result = personal_info | academic_info
#
# Creates a new dictionary.
# Available in Python 3.9 and later.
#
# Recommended for simple dictionary merging.


# METHOD 2: UPDATE()
#
# result = personal_info.copy()
# result.update(academic_info)
#
# copy() creates a separate outer dictionary.
# update() adds new keys and overwrites matching keys.
#
# The original personal_info remains unchanged.


# METHOD 3: DICTIONARY UNPACKING
#
# result = {**personal_info, **academic_info}
#
# Creates a new dictionary.
# The right-hand dictionary wins on duplicate keys.
#
# This is another valid merging approach.


# METHOD 4: DIRECT UPDATE
#
# personal_info.update(academic_info)
#
# CAUTION:
# This modifies personal_info itself.
# Its age would become 22.
#
# Use this only when you intentionally want to
# modify the original dictionary.


# ============================================================
# YOUR MISTAKES / IMPROVEMENTS
# ============================================================

# IMPROVEMENT 1: DIFFERENT VARIABLE NAME
#
# Your code:
#
# com = personal_info | academic_info
#
# This is completely correct.
#
# However, the task requested:
#
# student_record = personal_info | academic_info
#
# WHY CHANGE IT?
#
# student_record describes what the variable contains.
# com does not communicate its purpose clearly.
#
# CORRECT:
#
# student_record = personal_info | academic_info


# IMPROVEMENT 2: SORTED KEYS ARE NOT THE MERGED DICTIONARY
#
# Your code:
#
# sorted(com)
#
# This is valid.
#
# But it returns a list of sorted keys,
# not a sorted dictionary.
#
# CORRECT UNDERSTANDING:
#
# sorted(com)          # Sorted keys.
# sorted(com.items())  # Sorted key-value pairs.
#
# Neither command changes com.


# IMPROVEMENT 3: CHECK THE ORIGINAL DICTIONARY
#
# You printed com twice.
#
# To confirm the original dictionary is unchanged,
# print personal_info separately.
#
# CORRECT:
#
# print(personal_info)
#
# Expected:
# {'name': 'Sara', 'age': 21, 'city': 'Multan'}


# ============================================================
# MINI HINTS: PYTHON LANGUAGE MECHANICS
# ============================================================

# HINT 1: | OPERATOR
#
# dict_a | dict_b
#
# Merges two dictionaries into a new dictionary.


# HINT 2: RIGHT-HAND PRIORITY
#
# {"age": 21} | {"age": 22}
#
# OUTPUT:
# {'age': 22}
#
# The right-hand value wins.


# HINT 3: ORIGINAL OBJECTS
#
# merged = dict_a | dict_b
#
# The new outer dictionary is separate from both inputs.
# However, nested mutable values are not deeply copied.


# HINT 4: CHECK A VALUE
#
# student_record["age"]
#
# Returns:
# 22


# HINT 5: CHECK A KEY
#
# "age" in student_record
#
# Returns:
# True


# HINT 6: CHECK DICTIONARY SIZE
#
# len(student_record)
#
# Returns:
# 5
#
# There are five unique keys after merging.


# HINT 7: INSPECT OBJECT IDENTITY
#
# print(student_record is personal_info)
#
# OUTPUT:
# False
#
# is checks whether two variables refer to the same object.
#
# The merged dictionary is a different outer object.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Use | when you want to merge dictionaries
#    without modifying the originals.
#
# 2. Remember that the right-hand dictionary wins
#    when duplicate keys exist.
#
# 3. Use .copy() + .update() if you prefer a two-step merge.
#
# 4. Use descriptive variable names:
#    personal_info, academic_info, student_record.
#
# 5. Use sorted() when you need ordered keys or pairs.
#
# 6. Always check the original dictionary if your task
#    requires confirming that it remains unchanged.
#
# 7. Important distinction:
#
#    |       -> New merged dictionary.
#    update  -> Modifies the dictionary on which it is called.
#
#    Both perform merging, but their effects differ.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK: MERGE EMPLOYEE RECORDS
# Topic: Dictionary Union + Duplicate Key Analysis
# ============================================================

employee_personal = {
    "name": "Ahmed",
    "age": 25,
    "city": "Lahore",
    "department": "IT"
}

employee_professional = {
    "employee_id": 1042,
    "department": "Data Science",
    "salary": 85000,
    "experience": 3
}

# REQUIREMENTS:
#
# 1. Merge both dictionaries using |.
#
# 2. Store the result in employee_record.
#
# 3. Print the merged dictionary.
#
# 4. Check the final department.
#
# 5. Explain why that department was selected.
#
# 6. Print employee_personal to confirm it is unchanged.
#
# 7. Print employee_professional to confirm it is unchanged.
#
# 8. Print the total number of unique keys.
#
# 9. Print the sorted dictionary keys.
#
# 10. Check whether "salary" exists in employee_record.
#
# RULES:
# - Use the | operator.
# - Do not use update().
# - Do not manually create the merged dictionary.
# - Use len(), sorted(), and the in operator.
#
# GOAL:
# Understand dictionary merging, duplicate-key priority,
# and the difference between new objects and modified objects.
#
# ============================================================