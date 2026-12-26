
# ============================================================
# TASK 5: CHECK MEMBERSHIP
# Topic: in + not in + List
# Difficulty: Beginner
# ============================================================

# REQUIREMENTS:
#
# 1. Check whether "Python" exists in subjects.
# 2. Check whether "Biology" exists in subjects.
# 3. Check whether "Computer" does not exist in subjects.
# 4. Print all three results.


# ------------------------------------------------------------
# SOLUTION
# ------------------------------------------------------------

subjects = ["Python", "Math", "English", "Statistics"]

# Check whether Python exists.
print("Python" in subjects)

# Check whether Biology exists.
print("Biology" in subjects)

# Check whether Computer does not exist.
print("Computer" not in subjects)


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# True
# False
# True


# ------------------------------------------------------------
# UNDERSTANDING MEMBERSHIP OPERATORS
# ------------------------------------------------------------

# 1. in
#
# Checks whether an item exists in a collection.
#
# Example:
# "Python" in subjects
#
# Result:
# True
#
# Because "Python" exists in the list.


# 2. not in
#
# Checks whether an item does NOT exist in a collection.
#
# Example:
# "Computer" not in subjects
#
# Result:
# True
#
# Because "Computer" does not exist in the list.


# ------------------------------------------------------------
# UNDERSTANDING YOUR ORIGINAL CODE
# ------------------------------------------------------------

# Your incorrect attempt:
#
# "Python" in len(subjects)
#
# Error:
# TypeError: argument of type 'int' is not a container
# or iterable
#
# WHY?
#
# len(subjects) returns an integer.
# Its result is 4.
#
# You cannot use the membership operator "in"
# to search for a string inside an integer.
#
# Incorrect:
# "Python" in len(subjects)
#
# Correct:
# "Python" in subjects


# Your corrected attempts:
#
# "Python" in subjects
# Result: True
#
# "Biology" in subjects
# Result: False
#
# "Computer" not in subjects
# Result: True
#
# All three of your corrected expressions are right!


# ------------------------------------------------------------
# IMPORTANT: TRUE AND FALSE
# ------------------------------------------------------------

# Membership expressions return Boolean values.
#
# True  = The condition is correct.
# False = The condition is not correct.
#
# Examples:
#
# "Math" in subjects
# Result: True
#
# "Biology" in subjects
# Result: False
#
# "English" not in subjects
# Result: False
#
# "Computer" not in subjects
# Result: True


# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------

# Mistake 1: Searching inside len().
#
# "Python" in len(subjects)
#
# Problem:
# len(subjects) returns an integer, not a list.


# Mistake 2: Forgetting quotation marks.
#
# Python in subjects
#
# Problem:
# Python is treated as a variable name.
#
# Correction:
# "Python" in subjects


# Mistake 3: Confusing in and not in.
#
# "Python" not in subjects
#
# Result: False
#
# Because Python actually exists in the list.


# ------------------------------------------------------------
# BEST PRACTICE
# ------------------------------------------------------------

# Use "in" when you want to check whether an item exists.
# Use "not in" when you want to check whether an item is absent.
#
# These operators are useful for:
# - Checking usernames.
# - Searching product lists.
# - Checking available subjects.
# - Validating user input.
# - Filtering data.


# ------------------------------------------------------------
# EXTRA PRACTICE
# ------------------------------------------------------------

# Create:
# languages = ["Python", "Java", "C++", "JavaScript"]
#
# Requirements:
# 1. Check whether "Java" exists.
# 2. Check whether "PHP" exists.
# 3. Check whether "Ruby" does not exist.
# 4. Print all three results.
#
# Expected output:
# True
# False
# True
