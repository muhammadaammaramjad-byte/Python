# ==========================================================
# PYTHON DICTIONARIES: INTERNAL LOGIC + STEP-BY-STEP GUIDE
# ==========================================================


# ----------------------------------------------------------
# TASK 1: CREATE A DICTIONARY
# ----------------------------------------------------------

go = {
    "uncle": "Young",
    "noun": "he",
    "age": 19
}

print("TASK 1")
print(go)
print(type(go))

# INTERNAL PYTHON LOGIC:
#
# Step 1: Python sees { } and recognizes a dictionary.
# Step 2: It reads each key-value pair.
# Step 3: It stores the key and its associated value.
# Step 4: It assigns the dictionary object to the variable go.
#
# Concept:
# go is a variable referring to a dictionary object.
#
# Dictionary structure:
#
# KEY       VALUE
# ----------------
# uncle     Young
# noun      he
# age       19
#
# IMPORTANT:
# Keys must be hashable.
# Values can be different data types, including lists and dictionaries.

# OUTPUT:
# {'uncle': 'Young', 'noun': 'he', 'age': 19}
# <class 'dict'>


# ----------------------------------------------------------
# TASK 2: ACCESS VALUES
# ----------------------------------------------------------

uncle_name = go["uncle"]
pronoun = go.get("noun")
missing_value = go.get("nouni")

print("\nTASK 2")
print(uncle_name)
print(pronoun)
print(missing_value)

# STEP-BY-STEP:
#
# 1. go["uncle"]
#    Python searches for the key "uncle".
#    It finds the key and returns "Young".
#
# 2. go.get("noun")
#    Python searches for "noun".
#    It finds the key and returns "he".
#
# 3. go.get("nouni")
#    Python cannot find the key.
#    get() returns None by default.
#
# INTERNAL HINT:
#
# [] means: Retrieve this key; raise KeyError if missing.
# get() means: Retrieve this key safely; return a default if missing.

# OUTPUT:
# Young
# he
# None

# COMMON MISTAKE:
#
# go["nouni"]       # KeyError
#
# WHY?
# Square brackets require the key to exist.
#
# SAFER:
# go.get("nouni", "Not found")


# ----------------------------------------------------------
# TASK 3: UPDATE AN EXISTING VALUE
# ----------------------------------------------------------

go["age"] = 22

print("\nTASK 3")
print(go)

# INTERNAL LOGIC:
#
# Step 1: Python evaluates go["age"].
# Step 2: It identifies the existing key.
# Step 3: It replaces the old value, 19, with 22.
#
# IMPORTANT:
# If the key already exists -> update its value.
# If the key does not exist -> create a new key-value pair.

# OUTPUT:
# {'uncle': 'Young', 'noun': 'he', 'age': 22}


# ----------------------------------------------------------
# TASK 4: LOOP THROUGH A DICTIONARY
# ----------------------------------------------------------

print("\nTASK 4")

for key in go:
    print("Key:", key)

print("\nKey-value pairs:")

for key, value in go.items():
    print(key, ":", value)

# STEP-BY-STEP:
#
# for key in go:
#     Python gives one dictionary key to key on each iteration.
#
# Iteration 1: key = "uncle"
# Iteration 2: key = "noun"
# Iteration 3: key = "age"
#
# Now:
#
# go.items()
# Returns a view of the dictionary's key-value pairs.
#
# for key, value in go.items():
#     Python unpacks each pair into two variables.
#
# Example:
# ("uncle", "Young")
# key = "uncle"
# value = "Young"
#
# INTERNAL HINT:
# A dictionary loop directly produces keys, not values or pairs.

# OUTPUT:
# Key: uncle
# Key: noun
# Key: age
#
# Key-value pairs:
# uncle : Young
# noun : he
# age : 22

# COMMON MISTAKE:
#
# for key, value in go:
#     print(key, value)
#
# WHY?
# Python tries to unpack each dictionary key into two variables.
# A string such as "uncle" contains more than two characters.
# This causes a ValueError.
#
# CORRECTION:
# for key, value in go.items():
#     print(key, value)


# ----------------------------------------------------------
# TASK 5: MEMBERSHIP AND LENGTH
# ----------------------------------------------------------

print("\nTASK 5")

if "uncle" in go:
    print("Key exists")

print("Length:", len(go))

# INTERNAL LOGIC:
#
# "uncle" in go
# Checks dictionary KEYS by default.
#
# len(go)
# Counts the number of top-level key-value pairs.
#
# It does not count the characters in keys or values.

# OUTPUT:
# Key exists
# Length: 3

# EXTRA HINT:
#
# "Young" in go.values()  # Checks values.
# "uncle" in go.keys()    # Checks keys.


# ----------------------------------------------------------
# TASK 6: ADD A NEW KEY-VALUE PAIR
# ----------------------------------------------------------

go["game"] = "Snake"

print("\nTASK 6")
print(go)

# STEP-BY-STEP:
#
# Step 1: Python evaluates go["game"].
# Step 2: It checks whether "game" already exists.
# Step 3: The key is missing.
# Step 4: Python inserts the new key and value.
#
# OUTPUT:
# {'uncle': 'Young', 'noun': 'he', 'age': 22, 'game': 'Snake'}

# COMMON MISTAKE:
#
# go.append("game": "Snake")
#
# WHY?
# Dictionaries do not have an append() method.
# append() is commonly used with lists.
#
# CORRECTION:
# go["game"] = "Snake"


# ----------------------------------------------------------
# TASK 7: REMOVE DICTIONARY ITEMS
# ----------------------------------------------------------

removed_value = go.pop("game")

print("\nTASK 7")
print("Removed value:", removed_value)
print("Current dictionary:", go)

removed_pair = go.popitem()

print("Removed pair:", removed_pair)
print("Current dictionary:", go)

del go["noun"]

print("After del:", go)

# INTERNAL LOGIC:
#
# pop("game")
# 1. Searches for the key.
# 2. Retrieves its value.
# 3. Removes the key-value pair.
# 4. Returns the removed value.
#
# popitem()
# Removes and returns the last inserted pair.
#
# del go["noun"]
# Removes the specified key-value pair.
# It does not return the removed value.
#
# EXECUTION TRACE:
#
# Before pop:
# uncle, noun, age, game
#
# After pop("game"):
# uncle, noun, age
#
# After popitem():
# uncle, noun
#
# After del go["noun"]:
# uncle

# OUTPUT:
# Removed value: Snake
# Current dictionary: {'uncle': 'Young', 'noun': 'he', 'age': 22}
# Removed pair: ('age', 22)
# Current dictionary: {'uncle': 'Young', 'noun': 'he'}
# After del: {'uncle': 'Young'}

# COMMON MISTAKES:
#
# go.remove("noun")    # AttributeError
# go.pop("gamer")      # KeyError if key is missing
#
# SAFER:
# go.pop("gamer", None)
#
# This returns None instead of raising KeyError.


# ----------------------------------------------------------
# TASK 8: COPY A DICTIONARY
# ----------------------------------------------------------

go_copy = go.copy()

print("\nTASK 8")
print("Original:", go)
print("Copy:", go_copy)

# INTERNAL LOGIC:
#
# go.copy() creates a new dictionary object.
#
# go and go_copy are separate outer dictionaries.
#
# IMPORTANT:
# This is a SHALLOW COPY.
# If the original contains nested lists or dictionaries,
# those inner objects are still shared.
#
# Example:
#
# original = {"marks": [80, 90]}
# copied = original.copy()
#
# copied["marks"].append(100)
#
# Both dictionaries will show [80, 90, 100].
#
# OUTPUT:
# Original: {'uncle': 'Young'}
# Copy: {'uncle': 'Young'}


# ----------------------------------------------------------
# TASK 9: NESTED DICTIONARIES
# ----------------------------------------------------------

house = {
    "room": {
        "bed": {
            "bathroom": "big"
        }
    },
    "room1": {
        "bed": {
            "bathroom": "medium"
        }
    },
    "room3": {
        "bed1": {
            "bathroom": "small"
        }
    }
}

print("\nTASK 9")

print(house["room"]["bed"]["bathroom"])
print(house["room1"]["bed"]["bathroom"])
print(house["room3"]["bed1"]["bathroom"])

print("Top-level items:", len(house))

# STEP-BY-STEP:
#
# Consider:
# house["room"]["bed"]["bathroom"]
#
# Step 1:
# house["room"]
# Returns {"bed": {"bathroom": "big"}}
#
# Step 2:
# ["bed"]
# Returns {"bathroom": "big"}
#
# Step 3:
# ["bathroom"]
# Returns "big"
#
# INTERNAL HINT:
# Each pair of square brackets moves one level deeper.
#
# OUTPUT:
# big
# medium
# small
# Top-level items: 3

# COMMON MISTAKE:
#
# house["room"]["bathroom"]
#
# WHY?
# "bathroom" is not directly inside "room".
# It is inside "bed".
#
# CORRECTION:
# house["room"]["bed"]["bathroom"]


# ----------------------------------------------------------
# TASK 10: DICTIONARY COMPREHENSION
# ----------------------------------------------------------

squares = {
    x: x ** 2
    for x in range(6)
}

print("\nTASK 10")
print("Squares:", squares)

squares.clear()

print("Cleared:", squares)

# INTERNAL LOGIC:
#
# range(6) generates:
# 0, 1, 2, 3, 4, 5
#
# For each x:
#
# x = 0 -> 0 ** 2 = 0
# x = 1 -> 1 ** 2 = 1
# x = 2 -> 2 ** 2 = 4
# x = 3 -> 3 ** 2 = 9
# x = 4 -> 4 ** 2 = 16
# x = 5 -> 5 ** 2 = 25
#
# Python creates a dictionary:
# {key: value for item in iterable}
#
# Here:
# key = x
# value = x ** 2
#
# clear() removes every item from the dictionary.

# OUTPUT:
# Squares: {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
# Cleared: {}

# COMMON MISTAKE:
#
# squares = [x: x**2 for x in range(6)]
#
# WHY?
# [] creates a list comprehension.
# Dictionary comprehension requires {}.
#
# CORRECTION:
# squares = {x: x**2 for x in range(6)}


# ----------------------------------------------------------
# TASK 11: ZIP() + DICT()
# ----------------------------------------------------------

keys = ["boss", "boss1", "boss2"]
values = ["danger", "safe", "unknown"]

new_dictionary = dict(zip(keys, values))

print("\nTASK 11")
print(new_dictionary)

# INTERNAL LOGIC:
#
# zip(keys, values) pairs corresponding positions.
#
# Pair 1: ("boss", "danger")
# Pair 2: ("boss1", "safe")
# Pair 3: ("boss2", "unknown")
#
# dict() converts those pairs into a dictionary.
#
# VISUAL:
#
# keys:   boss     boss1    boss2
#         |        |        |
# values: danger   safe     unknown
#
# RESULT:
# {"boss": "danger", "boss1": "safe", "boss2": "unknown"}
#
# IMPORTANT:
# zip() stops when the shortest iterable ends.

# OUTPUT:
# {'boss': 'danger', 'boss1': 'safe', 'boss2': 'unknown'}

# COMMON MISTAKES:
#
# zip{keys, values}       # SyntaxError
# zip[keys, values]       # TypeError
#
# WHY?
# Functions are called with parentheses ().
#
# CORRECTION:
# zip(keys, values)


# ----------------------------------------------------------
# TASK 12: DICT.FROMKEYS()
# ----------------------------------------------------------

default_dictionary = dict.fromkeys(keys, "danger")

print("\nTASK 12")
print(default_dictionary)

# INTERNAL LOGIC:
#
# dict.fromkeys(iterable, value)
#
# It creates a dictionary using:
# - Every item in keys as a dictionary key.
# - The same supplied value for every key.
#
# RESULT:
# {
#     "boss": "danger",
#     "boss1": "danger",
#     "boss2": "danger"
# }

# OUTPUT:
# {'boss': 'danger', 'boss1': 'danger', 'boss2': 'danger'}


# ----------------------------------------------------------
# TASK 13: SHARED MUTABLE VALUES
# ----------------------------------------------------------

shared_dictionary = dict.fromkeys(keys, [])

shared_dictionary["boss"].append("test")

print("\nTASK 13")
print("Shared:", shared_dictionary)

separate_dictionary = {
    key: []
    for key in keys
}

separate_dictionary["boss"].append("test")

print("Separate:", separate_dictionary)

# IMPORTANT INTERNAL PYTHON CONCEPT:
# OBJECT REFERENCES
#
# dict.fromkeys(keys, [])
#
# Python creates ONE list.
# Every dictionary key refers to that SAME list.
#
# Visual:
#
# boss  --------\
# boss1 ---------> [ "test" ]
# boss2 --------/
#
# Therefore, changing one list affects all three keys.
#
# DICTIONARY COMPREHENSION:
#
# {key: [] for key in keys}
#
# Python evaluates [] separately for each iteration.
# Therefore, each key receives a different list object.
#
# Visual:
#
# boss  -------> []
# boss1 -------> []
# boss2 -------> []
#
# OUTPUT:
# Shared: {'boss': ['test'], 'boss1': ['test'], 'boss2': ['test']}
# Separate: {'boss': ['test'], 'boss1': [], 'boss2': []}


# ==========================================================
# ADDITIONAL PYTHON INTERNAL HINTS
# ==========================================================

# 1. VARIABLES AND OBJECTS
#
# x = {"name": "Ali"}
#
# x is a variable referring to a dictionary object.
# The variable is not the dictionary itself.


# 2. KEYS AND VALUES
#
# data = {"name": "Ali", "marks": 90}
#
# Keys:
# data.keys()
#
# Values:
# data.values()
#
# Key-value pairs:
# data.items()


# 3. MUTABLE VS IMMUTABLE
#
# Dictionary: Mutable
# List: Mutable
# Set: Mutable
# Tuple: Immutable outer structure
# String: Immutable
# Integer: Immutable
#
# A dictionary can be modified after creation.


# 4. KEY UNIQUENESS
#
# data = {
#     "name": "Ali",
#     "name": "Sara"
# }
#
# The second value replaces the first.
#
# Output:
# {'name': 'Sara'}


# 5. HASHING
#
# Python dictionaries use hash-based key lookup.
# A hash helps Python locate where a key belongs internally.
#
# Common valid keys:
# Strings, integers, tuples containing hashable values.
#
# Invalid keys:
# Lists, dictionaries, sets.
#
# Example:
#
# data = {[1, 2]: "value"}  # TypeError
#
# WHY?
# Lists are mutable and unhashable.


# ==========================================================
# PROFESSIONAL DEBUGGING CHECKLIST
# ==========================================================

# When your dictionary code fails, ask:
#
# 1. Does the key exist?
# 2. Am I accessing the correct nesting level?
# 3. Am I using a dictionary method or a list method?
# 4. Am I unpacking the correct number of values?
# 5. Am I using () to call a function?
# 6. Am I accidentally sharing a mutable object?
# 7. Am I checking keys or values?
#
# DEBUGGING EXAMPLE:
#
# data = {"name": "Ali", "marks": 90}
#
# print(data.keys())
# print(data.values())
# print(data.items())
#
# These three lines help inspect the dictionary's structure.


# ==========================================================
# ONE PROFESSIONAL TESTING TASK
# ==========================================================

# TASK: STUDENT PERFORMANCE ANALYZER
#
# Dataset:

students = {
    "Ali": 85,
    "Sara": 92,
    "Ahmed": 78,
    "Ayesha": 95
}

# Requirements:
#
# 1. Access Sara's marks using [].
# 2. Safely access Bilal's marks using get().
#    Return 0 if Bilal does not exist.
# 3. Update Ahmed's marks to 88.
# 4. Add Usman with 90 marks.
# 5. Loop through all students using items().
# 6. Create passed_students using dictionary comprehension.
#    Passing marks must be >= 80.
# 7. Find the highest marks using max().
# 8. Count students using len().
# 9. Create a copy using copy().
#
# Expected final dictionary:
#
# {
#     'Ali': 85,
#     'Sara': 92,
#     'Ahmed': 88,
#     'Ayesha': 95,
#     'Usman': 90
# }
#
# Expected passed_students:
#
# {
#     'Ali': 85,
#     'Sara': 92,
#     'Ahmed': 88,
#     'Ayesha': 95,
#     'Usman': 90
# }
#
# Highest marks: 95
# Total students: 5
#
# HINT:
# Solve one requirement at a time.
# Print intermediate results to inspect your work.
# Do not write everything at once.
#
# ==========================================================
# END
# ==========================================================

# ==========================================================
# TASK: STUDENT PERFORMANCE ANALYZER
# Topic: Dictionary + Loops + Conditions + Comprehension
# Level: Beginner to Intermediate
# ==========================================================


# ----------------------------------------------------------
# STEP 1: CREATE THE DATASET
# ----------------------------------------------------------

students = {
    "Ali": 85,
    "Sara": 92,
    "Ahmed": 78,
    "Ayesha": 95
}

print("STEP 1: ORIGINAL DATASET")
print(students)
print("Data type:", type(students))


# INTERNAL PYTHON LOGIC:
#
# Python creates a dictionary object.
#
# Keys       Values
# -----------------
# Ali        85
# Sara       92
# Ahmed      78
# Ayesha     95
#
# students is a variable referring to this dictionary.
#
# Remember:
# Dictionary = {key: value}


# OUTPUT:
# {'Ali': 85, 'Sara': 92, 'Ahmed': 78, 'Ayesha': 95}
# <class 'dict'>


# ----------------------------------------------------------
# STEP 2: ACCESS SARA'S MARKS
# Topic: [] vs get()
# ----------------------------------------------------------

sara_marks = students["Sara"]

print("\nSTEP 2: ACCESS SARA")
print("Sara's marks:", sara_marks)


# INTERNAL PYTHON LOGIC:
#
# students["Sara"]
#
# 1. Python receives the key "Sara".
# 2. It looks for that key in the dictionary.
# 3. It finds the associated value.
# 4. It returns 92.
#
# Think:
# INPUT  -> "Sara"
# SEARCH -> Dictionary key
# OUTPUT -> 92


# OUTPUT:
# Sara's marks: 92


# ----------------------------------------------------------
# STEP 3: SAFELY ACCESS BILAL'S MARKS
# Topic: get()
# ----------------------------------------------------------

bilal_marks = students.get("Bilal", 0)

print("\nSTEP 3: ACCESS BILAL")
print("Bilal's marks:", bilal_marks)


# INTERNAL PYTHON LOGIC:
#
# students.get("Bilal", 0)
#
# 1. Python searches for "Bilal".
# 2. The key does not exist.
# 3. Python returns the default value 0.
#
# IMPORTANT:
# get(key, default)
#
# If key exists:
#     Return its value.
#
# If key is missing:
#     Return the default value.


# OUTPUT:
# Bilal's marks: 0


# ----------------------------------------------------------
# STEP 4: UPDATE AHMED'S MARKS
# Topic: Dictionary assignment
# ----------------------------------------------------------

students["Ahmed"] = 88

print("\nSTEP 4: UPDATE AHMED")
print(students)


# INTERNAL PYTHON LOGIC:
#
# Before:
# "Ahmed": 78
#
# Python executes:
# students["Ahmed"] = 88
#
# After:
# "Ahmed": 88
#
# The existing key is retained.
# Its value is replaced.
#
# IMPORTANT:
# Existing key -> Update.
# Missing key  -> Add.


# OUTPUT:
# {'Ali': 85, 'Sara': 92, 'Ahmed': 88, 'Ayesha': 95}


# ----------------------------------------------------------
# STEP 5: ADD USMAN
# Topic: Adding a key-value pair
# ----------------------------------------------------------

students["Usman"] = 90

print("\nSTEP 5: ADD USMAN")
print(students)


# INTERNAL PYTHON LOGIC:
#
# Python checks whether "Usman" exists.
# It does not.
#
# Therefore, Python adds:
# "Usman": 90
#
# Dictionary insertion order is preserved.


# OUTPUT:
# {'Ali': 85, 'Sara': 92, 'Ahmed': 88, 'Ayesha': 95, 'Usman': 90}


# ----------------------------------------------------------
# STEP 6: LOOP THROUGH THE DICTIONARY
# Topic: items() + unpacking
# ----------------------------------------------------------

print("\nSTEP 6: ALL STUDENTS")

for name, marks in students.items():
    print("Student:", name, "| Marks:", marks)


# INTERNAL PYTHON LOGIC:
#
# students.items() provides key-value pairs.
#
# First iteration:
# name = "Ali"
# marks = 85
#
# Second iteration:
# name = "Sara"
# marks = 92
#
# Third iteration:
# name = "Ahmed"
# marks = 88
#
# Fourth iteration:
# name = "Ayesha"
# marks = 95
#
# Fifth iteration:
# name = "Usman"
# marks = 90
#
# Python repeats the loop until all pairs are processed.
#
# This is called ITERATION.
#
# Unpacking:
# name, marks = ("Ali", 85)


# OUTPUT:
# Student: Ali | Marks: 85
# Student: Sara | Marks: 92
# Student: Ahmed | Marks: 88
# Student: Ayesha | Marks: 95
# Student: Usman | Marks: 90


# ----------------------------------------------------------
# STEP 7: CHECK PASS OR FAIL
# Topic: if/else + comparison operators
# ----------------------------------------------------------

print("\nSTEP 7: PASS OR FAIL")

for name, marks in students.items():

    if marks >= 80:
        print(name, "-> PASS")

    else:
        print(name, "-> FAIL")


# INTERNAL PYTHON LOGIC:
#
# Python checks each student's marks.
#
# Ali:
# 85 >= 80 -> True -> PASS
#
# Sara:
# 92 >= 80 -> True -> PASS
#
# Ahmed:
# 88 >= 80 -> True -> PASS
#
# Ayesha:
# 95 >= 80 -> True -> PASS
#
# Usman:
# 90 >= 80 -> True -> PASS
#
# IMPORTANT:
# >= means greater than OR equal to.
#
# The condition produces a Boolean:
# True or False.


# OUTPUT:
# Ali -> PASS
# Sara -> PASS
# Ahmed -> PASS
# Ayesha -> PASS
# Usman -> PASS


# ----------------------------------------------------------
# STEP 8: CREATE PASSED STUDENTS
# Topic: Dictionary comprehension
# ----------------------------------------------------------

passed_students = {
    name: marks
    for name, marks in students.items()
    if marks >= 80
}

print("\nSTEP 8: PASSED STUDENTS")
print(passed_students)


# INTERNAL PYTHON LOGIC:
#
# Dictionary comprehension structure:
#
# {
#     key: value
#     for item in iterable
#     if condition
# }
#
# Break it down:
#
# name: marks
#     What should Python store?
#
# for name, marks in students.items()
#     Where should Python get the data?
#
# if marks >= 80
#     Which records should Python keep?
#
# STEP-BY-STEP:
#
# Ali, 85   -> True -> Include
# Sara, 92  -> True -> Include
# Ahmed, 88 -> True -> Include
# Ayesha, 95 -> True -> Include
# Usman, 90 -> True -> Include
#
# Each passing student becomes a key-value pair.
#
# IMPORTANT:
# Dictionary comprehension uses { }.
# List comprehension uses [ ].


# OUTPUT:
# {
#     'Ali': 85,
#     'Sara': 92,
#     'Ahmed': 88,
#     'Ayesha': 95,
#     'Usman': 90
# }


# ----------------------------------------------------------
# STEP 9: FIND THE HIGHEST MARKS
# Topic: max() + values()
# ----------------------------------------------------------

highest_marks = max(students.values())

print("\nSTEP 9: HIGHEST MARKS")
print("Highest marks:", highest_marks)


# INTERNAL PYTHON LOGIC:
#
# students.values()
#
# Produces the dictionary values:
# 85, 92, 88, 95, 90
#
# max() compares these numbers.
#
# Comparison:
# 85 vs 92 -> 92
# 92 vs 88 -> 92
# 92 vs 95 -> 95
# 95 vs 90 -> 95
#
# Final answer = 95
#
# IMPORTANT:
# max() is a built-in Python function.
# It is not a dictionary method.


# OUTPUT:
# Highest marks: 95


# ----------------------------------------------------------
# STEP 10: FIND THE STUDENT WITH THE HIGHEST MARKS
# Topic: max() + dictionary values
# ----------------------------------------------------------

top_student = max(students, key=students.get)

print("\nSTEP 10: TOP STUDENT")
print("Top student:", top_student)
print("Marks:", students[top_student])


# INTERNAL PYTHON LOGIC:
#
# max(students, key=students.get)
#
# 1. max() iterates over dictionary keys.
# 2. key=students.get tells Python how to evaluate each key.
# 3. Python compares the marks associated with each name.
# 4. It returns the name with the highest marks.
#
# Result:
# Ayesha -> 95
#
# IMPORTANT DIFFERENCE:
#
# max(students)
# Returns the greatest KEY.
#
# max(students.values())
# Returns the greatest VALUE.
#
# max(students, key=students.get)
# Returns the KEY with the greatest VALUE.


# OUTPUT:
# Top student: Ayesha
# Marks: 95


# ----------------------------------------------------------
# STEP 11: COUNT STUDENTS
# Topic: len()
# ----------------------------------------------------------

total_students = len(students)

print("\nSTEP 11: TOTAL STUDENTS")
print("Total students:", total_students)


# INTERNAL PYTHON LOGIC:
#
# len() counts top-level dictionary entries.
#
# Ali, Sara, Ahmed, Ayesha, Usman
#
# Total = 5


# OUTPUT:
# Total students: 5


# ----------------------------------------------------------
# STEP 12: CREATE A COPY
# Topic: copy()
# ----------------------------------------------------------

students_copy = students.copy()

print("\nSTEP 12: DICTIONARY COPY")
print("Original:", students)
print("Copy:", students_copy)

# INTERNAL PYTHON LOGIC:
#
# .copy() creates a separate outer dictionary.
#
# students and students_copy are different dictionaries.
#
# Example:
#
# students_copy["Ali"] = 100
#
# This does not change students["Ali"].
#
# IMPORTANT:
# copy() is a shallow copy.
# For this dataset, the values are integers, so a shallow
# copy is sufficient.


# OUTPUT:
# Original: {'Ali': 85, 'Sara': 92, 'Ahmed': 88, 'Ayesha': 95, 'Usman': 90}
# Copy: {'Ali': 85, 'Sara': 92, 'Ahmed': 88, 'Ayesha': 95, 'Usman': 90}


# ----------------------------------------------------------
# STEP 13: CALCULATE AVERAGE MARKS
# Topic: sum() + len()
# ----------------------------------------------------------

average_marks = sum(students.values()) / len(students)

print("\nSTEP 13: AVERAGE MARKS")
print("Average:", average_marks)


# INTERNAL PYTHON LOGIC:
#
# sum() adds all values:
#
# 85 + 92 + 88 + 95 + 90 = 450
#
# len() counts students:
#
# 5
#
# Division:
#
# 450 / 5 = 90.0
#
# This is a common data analysis calculation.


# OUTPUT:
# Average: 90.0


# ----------------------------------------------------------
# STEP 14: COMPLETE SUMMARY
# ----------------------------------------------------------

print("\n" + "=" * 45)
print("STUDENT PERFORMANCE SUMMARY")
print("=" * 45)

print("Total students:", len(students))
print("Highest marks:", max(students.values()))
print("Top student:", max(students, key=students.get))
print("Average marks:", average_marks)
print("Passed students:", len(passed_students))

print("=" * 45)


# OUTPUT:
#
# =============================================
# STUDENT PERFORMANCE SUMMARY
# =============================================
# Total students: 5
# Highest marks: 95
# Top student: Ayesha
# Average marks: 90.0
# Passed students: 5
# =============================================


# ==========================================================
# MISTAKES SECTION: YOUR ORIGINAL CODE
# REASONS + CORRECTED VERSIONS
# ==========================================================


# MISTAKE 1: INCORRECT LIST COMPREHENSION

# YOUR CODE:
#
# pass_s = [x "pass" if x >= 80 else "fail" for x in students]

# WHY IT FAILS:
#
# Python expects an expression before the conditional.
# You placed x and "pass" beside each other without an operator.
#
# Also, for x in students iterates over dictionary keys.
# Your keys are names, not marks.
#
# CORRECT VERSION: CREATE A PASS/FAIL LIST
#
# pass_s = [
#     "PASS" if marks >= 80 else "FAIL"
#     for marks in students.values()
# ]
#
# OUTPUT:
# ['PASS', 'PASS', 'PASS', 'PASS', 'PASS']
#
# BETTER VERSION: KEEP STUDENT NAMES AND MARKS
#
# passed_students = {
#     name: marks
#     for name, marks in students.items()
#     if marks >= 80
# }


# MISTAKE 2: USING students.max()

# YOUR CODE:
#
# students.max()

# WHY IT FAILS:
#
# A dictionary does not have a .max() method.
# max() is a built-in Python function.
#
# CORRECT:
#
# max(students.values())


# MISTAKE 3: max(students)

# YOUR CODE:
#
# max(students)

# WHY THE RESULT IS 'Usman':
#
# Iterating directly over a dictionary gives its keys.
#
# Your keys are:
# Ali, Sara, Ahmed, Ayesha, Usman
#
# max() compares these strings alphabetically.
# It does not compare the marks.
#
# CORRECT:
#
# max(students.values())             # 95
# max(students, key=students.get)    # Ayesha


# MISTAKE 4: max(value) INSIDE A LOOP

# YOUR CODE:
#
# for key, value in students.items():
#     print(max(value))

# WHY IT FAILS:
#
# value is an integer.
#
# Example:
# value = 85
#
# max(85) does not work because max() expects an iterable
# when it receives a single positional argument.
#
# CORRECT:
#
# print(max(students.values()))
#
# OR:
#
# for key, value in students.items():
#     print(key, value)


# MISTAKE 5: students[3]

# YOUR CODE:
#
# students[3]

# WHY IT FAILS:
#
# Dictionaries use keys, not numeric positions.
#
# Your dictionary has keys:
# "Ali", "Sara", "Ahmed", "Ayesha", "Usman"
#
# There is no key 3.
#
# CORRECT:
#
# students["Ali"]
#
# To access the third item by insertion order:
#
# third_item = list(students.items())[2]
# print(third_item)
#
# OUTPUT:
# ('Ahmed', 88)
#
# NOTE:
# This converts dictionary items into a list first.
# It is not the normal way to access a dictionary.


# MISTAKE 6: COMPARISON DIRECTION

# YOUR CODE:
#
# 80 >= students["Ali"]
#
# WHY IT RETURNS FALSE:
#
# Python evaluates:
#
# 80 >= 85
#
# This means:
# Is 80 greater than or equal to 85?
#
# Answer: False
#
# CORRECT:
#
# students["Ali"] >= 80
#
# Python evaluates:
#
# 85 >= 80
#
# Answer: True
#
# REMEMBER:
#
# marks >= passing_marks
#
# Not:
# passing_marks >= marks


# MISTAKE 7: USING A LOOP WHEN YOU ONLY NEED A MAXIMUM

# YOUR APPROACH:
#
# for key, value in students.items():
#     print(max(value))

# WHY IT IS UNNECESSARY:
#
# You are already receiving one mark at a time.
# But max() is designed to find the maximum from a collection.
#
# BETTER:
#
# highest_marks = max(students.values())
#
# Use a loop when you need to process every student.
# Use max() when you only need the highest value.


# ==========================================================
# MINI HINTS: HOW TO THINK IN PYTHON
# ==========================================================

# HINT 1: IDENTIFY THE DATA TYPE
#
# Before choosing a method, ask:
#
# Is this a dictionary?
# Is this a list?
# Is this a string?
# Is this an integer?
#
# Example:
#
# type(students)          # dict
# type(students["Ali"])   # int


# HINT 2: UNDERSTAND WHAT A LOOP RETURNS
#
# for item in students:
#     print(item)
#
# Returns dictionary keys.
#
# for item in students.values():
#     print(item)
#
# Returns dictionary values.
#
# for item in students.items():
#     print(item)
#
# Returns key-value tuples.


# HINT 3: UNDERSTAND FUNCTION INPUTS
#
# max(students.values())
#
# Input  -> numbers
# Process -> compare numbers
# Output -> highest number
#
# len(students)
#
# Input  -> dictionary
# Process -> count entries
# Output -> integer


# HINT 4: READ CONDITIONS AS QUESTIONS
#
# if marks >= 80:
#
# Ask:
# Are the marks greater than or equal to 80?
#
# Python answers:
# True or False.


# HINT 5: TRACE EACH ITERATION
#
# Instead of guessing, write:
#
# Ali   -> 85 -> PASS
# Sara  -> 92 -> PASS
# Ahmed -> 88 -> PASS
#
# This makes the program's logic visible.


# HINT 6: UNDERSTAND COMPREHENSIONS
#
# Dictionary:
# {key: value for item in data if condition}
#
# List:
# [value for item in data if condition]
#
# Conditional expression:
# "PASS" if marks >= 80 else "FAIL"
#
# These are related but different structures.


# ==========================================================
# BEST WAY TO DEBUG YOUR PYTHON CODE
# ==========================================================

# When something fails:
#
# 1. Read the error type.
# 2. Read the line number.
# 3. Identify the object receiving the operation.
# 4. Check its data type.
# 5. Check whether the method exists for that type.
# 6. Test the smallest corrected expression.
#
# Example:
#
# print(type(students))
# print(type(students["Ali"]))
# print(students.keys())
# print(students.values())
#
# These inspection commands help you understand your data
# before changing your program.


# ==========================================================
# ONE PROFESSIONAL TESTING TASK
# ==========================================================

# TASK: STUDENT PERFORMANCE REPORT
#
# Dataset:

student_marks = {
    "Ali": 67,
    "Sara": 91,
    "Ahmed": 78,
    "Ayesha": 96,
    "Usman": 81,
    "Bilal": 54
}

# REQUIREMENTS:
#
# 1. Access Sara's marks.
# 2. Safely access Zain's marks; return 0 if missing.
# 3. Update Ahmed's marks to 82.
# 4. Add Zain with 89 marks.
# 5. Print every student's name and marks using items().
# 6. Create a dictionary called passed_students.
#    Passing marks must be >= 80.
# 7. Create a dictionary called failed_students.
#    Failing marks must be < 80.
# 8. Find the highest marks.
# 9. Find the student with the highest marks.
# 10. Calculate average marks.
# 11. Count total students.
# 12. Create a copy of the original updated dictionary.
#
# EXPECTED RESULTS AFTER UPDATES:
#
# Total students: 7
# Highest marks: 96
# Top student: Ayesha
# Average marks: 79.71428571428571
#
# Passed students:
# Sara: 91
# Ahmed: 82
# Ayesha: 96
# Usman: 81
# Zain: 89
#
# Failed students:
# Ali: 67
# Bilal: 54
#
# HINT:
# Use .items(), .values(), max(), len(), sum(),
# dictionary comprehension, and .copy().
#
# Work through each requirement separately.
# Print intermediate results before moving to the next step.
#
# ==========================================================
# END OF PRACTICE
# ==========================================================