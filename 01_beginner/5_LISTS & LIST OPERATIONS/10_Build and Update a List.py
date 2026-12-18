
# ============================================================
# TASK 10: BUILD AND UPDATE A LIST
# Topic: List Creation + Indexing + Membership + Mutability
# Difficulty: Beginner
# ============================================================

# REQUIREMENTS:
#
# 1. Print the original list.
# 2. Find and print its length using len().
# 3. Check whether "Banana" exists.
# 4. Change "Banana" to "Orange".
# 5. Print the updated list.
# 6. Check whether "Orange" exists.


# ------------------------------------------------------------
# SOLUTION
# ------------------------------------------------------------

# Create the original list.
fruits = ["Apple", "Banana", "Mango"]

# 1. Print the original list.
print("Original:", fruits)

# 2. Find and print the list length.
total_fruits = len(fruits)
print("Length:", total_fruits)

# 3. Check whether Banana exists.
print("Banana exists:", "Banana" in fruits)

# 4. Update Banana to Orange using its index.
fruits[1] = "Orange"

# 5. Print the updated list.
print("Updated:", fruits)

# 6. Check whether Orange exists.
print("Orange exists:", "Orange" in fruits)


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# Original: ['Apple', 'Banana', 'Mango']
# Length: 3
# Banana exists: True
# Updated: ['Apple', 'Orange', 'Mango']
# Orange exists: True


# ------------------------------------------------------------
# UNDERSTANDING THE SOLUTION STEP BY STEP
# ------------------------------------------------------------

# STEP 1: LIST CREATION
#
# fruits = ["Apple", "Banana", "Mango"]
#
# Creates a list containing three fruit names.


# STEP 2: PRINT THE ORIGINAL LIST
#
# print("Original:", fruits)
#
# Displays the list before making any changes.


# STEP 3: FIND THE LIST LENGTH
#
# total_fruits = len(fruits)
#
# len() counts the total number of items.
#
# Result: 3


# STEP 4: CHECK MEMBERSHIP
#
# "Banana" in fruits
#
# Checks whether Banana exists in the list.
#
# Result: True
#
# The "in" operator returns a Boolean value:
# True or False.


# STEP 5: UPDATE A LIST ITEM
#
# fruits[1] = "Orange"
#
# List indexes:
#
# Index:     0         1         2
# Value:   Apple     Banana    Mango
#
# Index 1 contains Banana.
# Assignment replaces Banana with Orange.
#
# Updated list:
# ["Apple", "Orange", "Mango"]


# STEP 6: CHECK THE UPDATED LIST
#
# "Orange" in fruits
#
# Result: True
#
# Orange now exists in the updated list.


# ------------------------------------------------------------
# UNDERSTANDING YOUR ORIGINAL ATTEMPTS
# ------------------------------------------------------------

# 1. Your first attempt:
#
# ruits = ["Apple", "Banana", "Mango"]
#
# Problem:
# You accidentally omitted the letter "f".
#
# Correction:
# fruits = ["Apple", "Banana", "Mango"]
#
# Always use the exact variable name required by the task.


# 2. Your second attempt:
#
# fruits = ["Apple", "Banana", "Mango"]
# print(fruits)
#
# Correct!
#
# Output:
# ['Apple', 'Banana', 'Mango']


# 3. Your third attempt:
#
# print(len(fruits))
#
# Correct!
#
# Output:
# 3
#
# You can improve it by storing the result:
#
# total_fruits = len(fruits)


# 4. Your fourth attempt:
#
# "Banana" in fruits
#
# Correct!
#
# Output:
# True
#
# However, the task asks you to print the result.
#
# Better:
# print("Banana exists:", "Banana" in fruits)


# 5. Your fifth attempt:
#
# fruits[1] = "Orange"
# print(fruits)
#
# Correct!
#
# You successfully updated the list.
#
# Output:
# ['Apple', 'Orange', 'Mango']


# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------

# Mistake 1: Using the wrong index.
#
# fruits[2] = "Orange"
#
# Problem:
# Index 2 contains Mango, not Banana.
#
# Correction:
# fruits[1] = "Orange"


# Mistake 2: Using == instead of =.
#
# fruits[1] == "Orange"
#
# Problem:
# == compares values; it does not update the list.
#
# Correction:
# fruits[1] = "Orange"


# Mistake 3: Forgetting to print the membership result.
#
# "Banana" in fruits
#
# This evaluates to True but does not display it
# as a printed result in a Python script.
#
# Correction:
# print("Banana exists:", "Banana" in fruits)


# Mistake 4: Checking Orange before updating the list.
#
# print("Orange" in fruits)
#
# Before the update, the result is False.
# Update the list first, then check Orange.


# ------------------------------------------------------------
# BEST PRACTICE
# ------------------------------------------------------------

# Follow this order when working with lists:
#
# 1. CREATE       -> Create the list.
# 2. INSPECT      -> Print the original list.
# 3. COUNT        -> Use len() to count items.
# 4. CHECK        -> Use in to check membership.
# 5. UPDATE       -> Use indexing and assignment.
# 6. VERIFY       -> Print and check the updated list.
#
# Important concepts:
#
# len()           -> Counts items.
# in              -> Checks whether an item exists.
# list[index]     -> Accesses an item.
# list[index] = x -> Updates an item.
#
# Lists are mutable, which means their items can be
# changed after the list has been created.


# ------------------------------------------------------------
# EXTRA PRACTICE
# ------------------------------------------------------------

# Create:
# cities = ["Lahore", "Karachi", "Islamabad"]
#
# REQUIREMENTS:
#
# 1. Print the original list.
# 2. Find and print its length.
# 3. Check whether "Karachi" exists.
# 4. Change "Karachi" to "Multan".
# 5. Print the updated list.
# 6. Check whether "Multan" exists.
#
# EXPECTED OUTPUT:
#
# Original: ['Lahore', 'Karachi', 'Islamabad']
# Length: 3
# Karachi exists: True
# Updated: ['Lahore', 'Multan', 'Islamabad']
# Multan exists: True
