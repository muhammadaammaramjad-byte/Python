
# ============================================================
# TASK: CHECK IF ALL ELEMENTS IN A LIST ARE UNIQUE
# Topic: set() + while True + for loop + if + break
# ============================================================


# ============================================================
# 1. POLISHED VERSION
# ============================================================

# STEP 1: CREATE A LIST
items = ["apple", "banana", "mango", "orange", "apple"]

# STEP 2: CREATE AN EMPTY SET
unique_items = set()

# STEP 3: CHECK FOR DUPLICATES
for item in items:

    # STEP 4: CHECK IF ITEM ALREADY EXISTS
    if item in unique_items:

        # STEP 5: DUPLICATE FOUND
        print("Duplicate found:", item)
        break

    # STEP 6: ADD NEW ITEM TO SET
    unique_items.add(item)

else:
    # This else belongs to the FOR loop.
    # It runs only when the loop finishes without break.
    print("All elements are unique!")

# STEP 7: DISPLAY FINAL UNIQUE ITEMS
print("Unique items:", unique_items)


# ============================================================
# 2. OUTPUT
# ============================================================

# Duplicate found: apple
# Unique items: {'orange', 'banana', 'apple', 'mango'}

# Note:
# Set order is not guaranteed.


# ============================================================
# 3. YOUR MISTAKES — SEPARATE EXPLANATIONS & CORRECTIONS
# ============================================================


# MISTAKE 1: SPELLING MISTAKE
# ------------------------------------------------------------

# YOUR CODE:
#
# unqiue_item = set()
#
# if item in unique_item:
#     print("Duplicate:", item)

# PROBLEM:
# You created:
# unqiue_item
#
# But you used:
# unique_item
#
# These are two different variable names.
#
# Python raises:
# NameError: name 'unique_item' is not defined

# CORRECT:
unique_items = set()

# Always use the same spelling everywhere.


# MISTAKE 2: INCORRECT ELSE INDENTATION
# ------------------------------------------------------------

# YOUR CODE:
#
# if item in unique_item:
#     print("Duplicate:", item)
#     break
# unique_item.add(item)
# else:
#     print("try again")

# PROBLEM:
# The else is placed after another statement
# at the same indentation level.
#
# Python does not allow this structure.

# CORRECT IF-ELSE:
#
# if item in unique_items:
#     print("Duplicate:", item)
#     break
# else:
#     unique_items.add(item)

# IMPORTANT:
# This else belongs to IF.


# MISTAKE 3: MISSING ADD OPERATION
# ------------------------------------------------------------

# YOUR FIRST CODE:
#
# if item in unique_items:
#     print("Duplicate:", item)
#     break

# PROBLEM:
# You never added new items to your set.
#
# Without adding items, the set remains empty.
# Therefore, duplicates cannot be detected.

# CORRECT:
#
# if item in unique_items:
#     print("Duplicate:", item)
#     break
#
# unique_items.add(item)

# Now the set remembers previously visited items.


# MISTAKE 4: UNNECESSARY WHILE TRUE
# ------------------------------------------------------------

# YOUR CODE:
#
# while True:
#     for item in items:
#         if item in unique_items:
#             print("Duplicate:", item)
#             break

# PROBLEM:
# The FOR loop already processes every list element.
#
# The WHILE loop repeats the entire FOR loop forever
# if there is no break to stop the WHILE loop.
#
# CORRECT:
#
# for item in items:
#     if item in unique_items:
#         print("Duplicate:", item)
#         break
#     unique_items.add(item)

# BEST ADVICE:
# Use FOR when processing a list.
# Use WHILE when repeating something based on a condition.


# ============================================================
# 4. UNDERSTAND HOW THE SET WORKS
# ============================================================

# Original list:
#
# items = ["apple", "banana", "mango", "orange", "apple"]
#
# Initially:
# unique_items = set()
#
# STEP 1:
# item = "apple"
# "apple" in unique_items? FALSE
# Add apple.
#
# unique_items = {"apple"}
#
# STEP 2:
# item = "banana"
# "banana" in unique_items? FALSE
# Add banana.
#
# unique_items = {"apple", "banana"}
#
# STEP 3:
# item = "mango"
# "mango" in unique_items? FALSE
# Add mango.
#
# unique_items = {"apple", "banana", "mango"}
#
# STEP 4:
# item = "orange"
# "orange" in unique_items? FALSE
# Add orange.
#
# unique_items = {"apple", "banana", "mango", "orange"}
#
# STEP 5:
# item = "apple"
# "apple" in unique_items? TRUE
#
# DUPLICATE FOUND!
#
# print("Duplicate found:", item)
# break
#
# The loop stops immediately.


# ============================================================
# 5. IMPORTANT: FOR-ELSE vs IF-ELSE
# ============================================================

# A) IF-ELSE
#
# if condition:
#     print("Condition is True")
# else:
#     print("Condition is False")
#
# ELSE runs when the IF condition is False.


# B) FOR-ELSE
#
# for item in items:
#     if item in unique_items:
#         print("Duplicate:", item)
#         break
#     unique_items.add(item)
# else:
#     print("All elements are unique!")
#
# ELSE runs when the FOR loop finishes normally.
#
# If BREAK executes, FOR-ELSE does not execute.


# ============================================================
# 6. ALTERNATIVE: CHECK ALL ELEMENTS ARE UNIQUE
# ============================================================

items = ["apple", "banana", "mango", "orange"]

if len(items) == len(set(items)):
    print("All elements are unique!")
else:
    print("Duplicates exist!")

# OUTPUT:
# All elements are unique!

# Explanation:
#
# len(items)       = 4
# len(set(items))  = 4
#
# Both lengths are equal.
# Therefore, all elements are unique.


# ============================================================
# 7. BEST WAY ADVICE
# ============================================================

# 1. Use a SET when you need to remember visited items.
#
# 2. Use 'in' to check whether an item already exists.
#
# 3. Use .add() to save a new item.
#
# 4. Use break when you find the first duplicate.
#
# 5. Use FOR-ELSE when you want to detect whether
#    a loop completed without break.
#
# 6. Do not use while True unnecessarily.
#
# 7. Remember:
#    List = Allows duplicates.
#    Set  = Stores unique elements.


# ============================================================
# 8. YOUR NEXT PRACTICE TASK
# ============================================================

# TASK: FIND ALL DUPLICATES IN A LIST
#
# Given:
#
# items = ["apple", "banana", "apple",
#          "mango", "banana", "orange"]
#
# REQUIREMENTS:
#
# 1. Create an empty set called unique_items.
#
# 2. Create an empty set called duplicate_items.
#
# 3. Use a FOR loop to check every item.
#
# 4. If the item already exists in unique_items:
#       Add it to duplicate_items.
#
# 5. Otherwise:
#       Add it to unique_items.
#
# 6. Do NOT use break.
#
# EXPECTED OUTPUT:
#
# All unique items: {'apple', 'banana', 'mango', 'orange'}
# All duplicate items: {'apple', 'banana'}
#
# BONUS:
# Try solving it without using while True.
#
# ============================================================
# END OF LESSON
# ============================================================
# Topics: for loop + if/else + set + membership operator
# ============================================================

# STEP 1: ORIGINAL LIST
items = ["apple", "banana", "apple",
         "mango", "banana", "orange"]

# STEP 2: CREATE EMPTY SETS
unique_items = set()
duplicate_items = set()

# STEP 3: CHECK EVERY ITEM
for item in items:

    # STEP 4: CHECK IF ITEM ALREADY EXISTS
    if item in unique_items:

        # STEP 5: STORE DUPLICATE
        duplicate_items.add(item)

    else:

        # STEP 6: STORE UNIQUE ITEM
        unique_items.add(item)

# STEP 7: DISPLAY RESULTS
print("All unique items:", unique_items)
print("All duplicate items:", duplicate_items)