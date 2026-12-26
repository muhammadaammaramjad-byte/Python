# ============================================================
# PYTHON LIST METHODS — PRACTICAL LESSON
#
# Topics:
# 1. index()
# 2. count()
# 3. sort()
# 4. reverse()
# 5. sorted()
# 6. Assignment vs copy
# 7. Shallow copy
# 8. Deep copy
# 9. Membership: in / not in
# 10. insert() and append()
# ============================================================


# ------------------------------------------------------------
# 1. index() — FIND THE FIRST POSITION
# ------------------------------------------------------------

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

position = fruits.index("Apple")

print(position)

# OUTPUT:
# 0

# EXPLANATION:
# index(value) returns the position of the first matching item.
#
# Apple  -> index 0
# Banana -> index 1
# Mango  -> index 2
# Orange -> index 3
# Grapes -> index 4
#
# IMPORTANT:
# Python indexing starts from 0, not 1.


# ------------------------------------------------------------
# 2. count() — COUNT OCCURRENCES
# ------------------------------------------------------------

numbers = [10, 20, 10, 30, 10, 40, 20, 10]

result = numbers.count(20)

print(result)

# OUTPUT:
# 2

# EXPLANATION:
# count(value) tells you how many times a value appears.
#
# 10 appears 4 times.
# 20 appears 2 times.
# 30 appears 1 time.
# 40 appears 1 time.


# ------------------------------------------------------------
# 3. sort() — SORT IN ASCENDING ORDER
# ------------------------------------------------------------

numbers = [45, 12, 89, 23, 67, 10]

numbers.sort()

print(numbers)

# OUTPUT:
# [10, 12, 23, 45, 67, 89]

# EXPLANATION:
# sort() changes the original list.
#
# Ascending means:
# Smallest -> Largest
#
# IMPORTANT:
# sort() returns None.
# It modifies the list directly.


# ------------------------------------------------------------
# 4. sort(reverse=False) — ASCENDING ORDER
# ------------------------------------------------------------

scores = [75, 92, 60, 88, 45, 99]

scores.sort(reverse=False)

print(scores)

# OUTPUT:
# [45, 60, 75, 88, 92, 99]

# EXPLANATION:
# reverse=False means ascending order.
#
# False is also the default:
# scores.sort()
# scores.sort(reverse=False)
#
# Both produce the same result.


# ------------------------------------------------------------
# 5. sort(reverse=True) — DESCENDING ORDER
# ------------------------------------------------------------

scores.sort(reverse=True)

print(scores)

# OUTPUT:
# [99, 92, 88, 75, 60, 45]

# EXPLANATION:
# Descending means:
# Largest -> Smallest
#
# reverse=True sorts the list in descending order.


# ------------------------------------------------------------
# 6. reverse() — REVERSE THE CURRENT ORDER
# ------------------------------------------------------------

scores = [45, 60, 75, 88, 92, 99]

scores.reverse()

print(scores)

# OUTPUT:
# [99, 92, 88, 75, 60, 45]

# EXPLANATION:
# reverse() reverses the existing order.
#
# IMPORTANT DIFFERENCE:
#
# sort(reverse=True)
# -> Sorts values from largest to smallest.
#
# reverse()
# -> Reverses the current sequence.
#
# reverse() does not sort values.


# ------------------------------------------------------------
# 7. sorted() — CREATE A NEW SORTED LIST
# ------------------------------------------------------------

numbers = [45, 12, 89, 23, 67, 10]

new_numbers = sorted(numbers)

print("Original:", numbers)
print("Sorted:", new_numbers)

# OUTPUT:
# Original: [45, 12, 89, 23, 67, 10]
# Sorted: [10, 12, 23, 45, 67, 89]

# EXPLANATION:
# sorted() returns a NEW sorted list.
# The original list stays unchanged.
#
# Compare:
# numbers.sort()   -> changes original list.
# sorted(numbers)  -> returns a new sorted list.


# Descending using sorted():

descending_numbers = sorted(numbers, reverse=True)

print(descending_numbers)

# OUTPUT:
# [89, 67, 45, 23, 12, 10]


# ------------------------------------------------------------
# 8. ASSIGNMENT — TWO VARIABLES, ONE LIST
# ------------------------------------------------------------

a = [10, 20, 30, 40]

b = a

b[0] = 11

print("a:", a)
print("b:", b)

# OUTPUT:
# a: [11, 20, 30, 40]
# b: [11, 20, 30, 40]

# EXPLANATION:
# b = a does NOT create a new list.
#
# Both variables refer to the SAME list.
#
# a --------\
#            > [11, 20, 30, 40]
# b --------/
#
# Therefore, changing b also affects a.


# ------------------------------------------------------------
# 9. copy() — SHALLOW COPY
# ------------------------------------------------------------

a = [10, 20, 30, 40]

copy_a = a.copy()

copy_a[1] = 22

print("Original:", a)
print("Copied:", copy_a)

# OUTPUT:
# Original: [10, 20, 30, 40]
# Copied: [10, 22, 30, 40]

# EXPLANATION:
# copy() creates a separate outer list.
#
# Changing an item in copy_a does not change a.
#
# a and copy_a are different list objects.


# ------------------------------------------------------------
# 10. SLICING — ANOTHER SHALLOW COPY
# ------------------------------------------------------------

a = [10, 20, 30, 40]

b = a[:]

b[1] = 22

print("Original:", a)
print("Copied:", b)

# OUTPUT:
# Original: [10, 20, 30, 40]
# Copied: [10, 22, 30, 40]

# EXPLANATION:
# a[:] creates a shallow copy.
#
# These two approaches both create shallow copies:
#
# b = a.copy()
# b = a[:]
#
# For a simple list, both work as expected.


# ------------------------------------------------------------
# 11. SHALLOW COPY — THE NESTED LIST TRAP
# ------------------------------------------------------------

original = [[1, 2], [3, 4]]

shallow_copy = original.copy()

shallow_copy[0][0] = 99

print("Original:", original)
print("Shallow copy:", shallow_copy)

# OUTPUT:
# Original: [[99, 2], [3, 4]]
# Shallow copy: [[99, 2], [3, 4]]

# EXPLANATION:
# The outer list is copied.
# But the inner lists are still shared.
#
# original --------\
#                   > [ [1, 2], [3, 4] ]
# shallow_copy ----/
#
# Both outer lists refer to the same inner list objects.
#
# Therefore, changing an inner list affects both.


# ------------------------------------------------------------
# 12. deepcopy() — DEEP COPY
# ------------------------------------------------------------

import copy

original = [[1, 2], [3, 4]]

deep_copy = copy.deepcopy(original)

deep_copy[0][0] = 99

print("Original:", original)
print("Deep copy:", deep_copy)

# OUTPUT:
# Original: [[1, 2], [3, 4]]
# Deep copy: [[99, 2], [3, 4]]

# EXPLANATION:
# deepcopy() creates an independent copy of the nested structure.
#
# Changing the inner list in deep_copy
# does not affect original.
#
# IMPORTANT:
# First import the copy module:
#
# import copy
#
# Then use:
#
# copy.deepcopy(original)


# ------------------------------------------------------------
# 13. MEMBERSHIP — in
# ------------------------------------------------------------

products = [
    "Laptop",
    "Mouse",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Mouse"
]

print("Mouse" in products)
print("Keyboard" in products)
print("House" in products)

# OUTPUT:
# True
# True
# False

# EXPLANATION:
# in checks whether an exact item exists in the list.
#
# "Mouse" exists -> True
# "Keyboard" exists -> True
# "House" does not exist -> False


# ------------------------------------------------------------
# 14. MEMBERSHIP — not in
# ------------------------------------------------------------

print("House" not in products)
print("Mouse" not in products)

# OUTPUT:
# True
# False

# EXPLANATION:
# not in checks whether an item does NOT exist.
#
# House is missing -> True
# Mouse exists -> False


# ------------------------------------------------------------
# 15. CASE SENSITIVITY
# ------------------------------------------------------------

products = ["Laptop", "Mouse", "Keyboard"]

print("Keyboard" in products)
print("keyboard" in products)

# OUTPUT:
# True
# False

# EXPLANATION:
# Python string comparisons are case-sensitive.
#
# "Keyboard" and "keyboard" are different strings.
#
# Uppercase K != lowercase k.


# ------------------------------------------------------------
# 16. index() AND count() TOGETHER
# ------------------------------------------------------------

products = [
    "Laptop", "Mouse", "Keyboard",
    "Mouse", "Monitor", "Mouse"
]

target = "Mouse"

if target in products:
    print("First position:", products.index(target))
    print("Occurrences:", products.count(target))
else:
    print("Product not found!")

# OUTPUT:
# First position: 1
# Occurrences: 3

# EXPLANATION:
# Step 1: in checks whether Mouse exists.
# Step 2: index() finds its first position.
# Step 3: count() counts every occurrence.
#
# This is a useful searching pattern.


# ------------------------------------------------------------
# 17. insert() — INSERT AT A SPECIFIC POSITION
# ------------------------------------------------------------

products = ["Laptop", "Keyboard", "Monitor"]

products.insert(1, "Mouse")

print(products)

# OUTPUT:
# ['Laptop', 'Mouse', 'Keyboard', 'Monitor']

# EXPLANATION:
# insert(index, value)
#
# 1 = insertion position.
# "Mouse" = value to insert.
#
# Existing items move to the right.


# ------------------------------------------------------------
# 18. append() — ADD TO THE END
# ------------------------------------------------------------

products.append("Mouse")

print(products)

# OUTPUT:
# ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Mouse']

# EXPLANATION:
# append(value) adds one item at the end.
#
# insert() -> adds at a chosen position.
# append() -> adds at the end.


# ------------------------------------------------------------
# 19. CHECKING A LIST INSIDE ANOTHER LIST
# ------------------------------------------------------------

products = ["Laptop", "Mouse", "Keyboard"]

target = ["keyboard"]

print(target in products)

# OUTPUT:
# False

# EXPLANATION:
# target is a LIST containing "keyboard".
# products contains STRING items.
#
# Python checks whether the entire list ["keyboard"]
# is an element inside products.
#
# It does not search for the word inside that list.
#
# CORRECT WAY TO CHECK THE STRING:
#
# target = "Keyboard"
# print(target in products)
#
# OUTPUT:
# True


# ============================================================
# MISTAKES SECTION — EXPLAINED AND CORRECTED
# ============================================================


# MISTAKE 1: WRONG VARIABLE NAME
#
# WRONG:
# fruits = ["Apple", "Banana", "Mango"]
# fruit.index("Apple")
#
# ERROR:
# NameError: name 'fruit' is not defined
#
# WHY?
# You created a variable called fruits.
# But you tried to use fruit.
#
# CORRECT:
# fruits.index("Apple")


# MISTAKE 2: index() VALUE DOES NOT EXIST
#
# WRONG:
# products.index(1)
#
# ERROR:
# ValueError: 1 is not in list
#
# WHY?
# index() searches for the exact value.
# Your list contains product names, not integer 1.
#
# CORRECT:
# products.index("Laptop")
#
# SAFER APPROACH:
# if "Laptop" in products:
#     print(products.index("Laptop"))
# else:
#     print("Product not found!")


# MISTAKE 3: count() NEEDS A VALUE
#
# WRONG:
# products.count()
#
# ERROR:
# TypeError: list.count() takes exactly one argument
#
# WHY?
# count() needs to know which value to count.
#
# CORRECT:
# products.count("Mouse")


# MISTAKE 4: count() IS A LIST METHOD
#
# WRONG:
# count(products)
#
# ERROR:
# NameError: name 'count' is not defined
#
# WHY?
# count() is not a standalone built-in function
# for counting list occurrences.
#
# CORRECT:
# products.count("Mouse")


# MISTAKE 5: sort() DOES NOT ACCEPT A POSITIONAL ARGUMENT
#
# WRONG:
# scores.sort(True)
#
# ERROR:
# TypeError: sort() takes no positional arguments
#
# WHY?
# reverse is a keyword-only argument.
#
# CORRECT:
# scores.sort(reverse=True)
#
# Remember:
# Use the argument name: reverse=


# MISTAKE 6: reverse() TAKES NO ARGUMENTS
#
# WRONG:
# scores.reverse(False)
#
# ERROR:
# TypeError: list.reverse() takes no arguments
#
# WHY?
# reverse() simply reverses the current list.
#
# CORRECT:
# scores.reverse()


# MISTAKE 7: deepcopy() IS NOT A LIST METHOD
#
# WRONG:
# b = a.deepcopy()
#
# ERROR:
# AttributeError: 'list' object has no attribute 'deepcopy'
#
# WHY?
# deepcopy() belongs to the copy module.
#
# CORRECT:
# import copy
# b = copy.deepcopy(a)


# MISTAKE 8: FORGOT TO IMPORT copy
#
# WRONG:
# b = copy.deepcopy(a)
#
# ERROR:
# NameError: name 'copy' is not defined
#
# WHY?
# Python does not automatically import the copy module.
#
# CORRECT:
# import copy
# b = copy.deepcopy(a)


# MISTAKE 9: deepcopy() IS NOT A METHOD OF b
#
# WRONG:
# b.deepcopy(a)
#
# WHY?
# b is a list, not the copy module.
#
# CORRECT:
# b = copy.deepcopy(a)


# MISTAKE 10: WRONG MEMBERSHIP TARGET
#
# WRONG:
# target = ["keyboard"]
# print(target in products)
#
# WHY?
# target is a list, but products contains strings.
# Also, "keyboard" has a lowercase k.
#
# CORRECT:
# target = "Keyboard"
# print(target in products)


# ============================================================
# MINI PYTHON LANGUAGE HINTS
# ============================================================

# HINT 1:
# Use object.method() when a method belongs to an object.
#
# Example:
# fruits.index("Apple")
# fruits.count("Apple")
# fruits.sort()
#
# HINT 2:
# Use module.function() when a function belongs to a module.
#
# Example:
# import copy
# copy.deepcopy(fruits)
#
# HINT 3:
# Use in before index() when a value might not exist.
#
# HINT 4:
# Remember that index() returns the FIRST matching position.
#
# HINT 5:
# sort() and reverse() modify the original list.
#
# HINT 6:
# sorted() returns a new list.
#
# HINT 7:
# b = a creates another reference, not a copy.
#
# HINT 8:
# copy() and [:] create shallow copies.
#
# HINT 9:
# deepcopy() independently copies nested objects.
#
# HINT 10:
# Python strings are case-sensitive.


# ============================================================
# BEST WAY TO REMEMBER THESE METHODS
# ============================================================

# SEARCHING:
# index(x)       -> first position of x
# count(x)       -> number of occurrences
# x in list      -> existence check
#
# SORTING:
# sort()         -> modify original, ascending
# sort(reverse=True) -> modify original, descending
# sorted(list)   -> return a new sorted list
#
# REVERSING:
# reverse()      -> reverse existing order
#
# COPYING:
# b = a          -> same list reference
# b = a.copy()   -> shallow copy
# b = a[:]       -> shallow copy
# copy.deepcopy(a) -> deep copy
#
# ADDING:
# insert(i, x)   -> add x at position i
# append(x)      -> add x at the end

