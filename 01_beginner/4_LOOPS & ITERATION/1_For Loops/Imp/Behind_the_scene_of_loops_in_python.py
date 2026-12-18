
# ============================================================
# BEHIND THE SCENES OF LOOPS IN PYTHON
# ============================================================
#
# TOPICS:
# 1. Reading files line by line
# 2. readline() vs __next__()
# 3. Truthy and Falsy values
# 4. Iterable vs Iterator
# 5. iter() and next()
# 6. StopIteration
# 7. How FOR loops work internally
# 8. Dictionary iteration
# 9. Iterator identity checking
#
# ============================================================


# ============================================================
# 1. READING A FILE LINE BY LINE
# ============================================================

# FILE: testing.py
#
# import time
#
# user = "John Doe"
#
# print(f"Hello, {user}!")
#
# time.sleep(1)
#
# print("Continuing...")


# STEP 1: OPEN A FILE

f = open("testing.py", encoding="utf-8")

# f is a file object.
# A file object is an iterator.


# STEP 2: READ ONE LINE

print(f.readline())

# OUTPUT:
# import time
#
# readline() reads one line at a time.
# The newline character is normally included.


# STEP 3: READ THE NEXT LINE USING __next__()

print(f.__next__())

# OUTPUT:
# user = "John Doe"
#
# __next__() returns the next available line.


# STEP 4: READ THE REST OF THE FILE

for line in f:
    print(line)

# The FOR loop continues from the current file position.
# It does not restart from the beginning.


# IMPORTANT:
# Once a file has been read, its iterator position changes.
# To start again, reopen the file or use f.seek(0).


# ============================================================
# 2. BEST WAY TO READ A FILE
# ============================================================

# YOUR CODE:

for line in open("testing.py"):
    print(line)

# PROBLEM:
# print() adds its own newline.
# The line already contains a newline.
# Therefore, extra blank lines may appear.

# BETTER:

with open("testing.py", encoding="utf-8") as file:
    for line in file:
        print(line, end="")

# OUTPUT:
#
# import time
# user = "John Doe"
# print(f"Hello, {user}!")
# time.sleep(1)
# print("Continuing...")

# WHY USE WITH?
# It automatically closes the file when finished.


# ============================================================
# 3. WHILE LOOP + FILE ITERATOR
# ============================================================

# YOUR CODE:

with open("testing.py", encoding="utf-8") as file:

    while True:

        line = file.readline()

        if not line:
            break

        print(line, end="")

# EXPLANATION:
#
# readline() returns:
# - A string containing the next line.
# - An empty string "" when the file reaches EOF.
#
# if not line:
#     Detects the empty string.
#
# break:
#     Stops the WHILE loop.


# ALTERNATIVE USING next():

with open("testing.py", encoding="utf-8") as file:

    while True:

        line = next(file, None)

        if line is None:
            break

        print(line, end="")

# next(file, None):
# Returns None instead of raising StopIteration
# when the file is exhausted.


# ============================================================
# 4. TRUTHY AND FALSY VALUES
# ============================================================

test = "Doctor"

if not test:
    print("hi", test)

# OUTPUT:
# Nothing

# WHY?
# "Doctor" is a non-empty string.
# Non-empty strings are TRUTHY.
#
# Therefore:
# not "Doctor" = False


# EXAMPLES:

# TRUTHY:
#
# "Doctor"
# "Python"
# [1, 2, 3]
# (1, 2)
# {"a": 1}
# {1, 2}
# 10
# -5


# FALSY:
#
# ""
# []
# ()
# {}
# set()
# 0
# 0.0
# None
# False


# EXAMPLE:

test = ""

if not test:
    print("The value is empty!")

# OUTPUT:
# The value is empty!


# ============================================================
# 5. ITERABLE VS ITERATOR
# ============================================================

# IMPORTANT DEFINITIONS:
#
# ITERABLE:
# An object from which you can get an iterator.
#
# ITERATOR:
# An object that produces values one at a time.
#
# iter() obtains an iterator.
# next() retrieves the next value.


# EXAMPLE: LIST

test1 = [1, 2, 3, 4]

I = iter(test1)

print(I)

# OUTPUT:
# <list_iterator object at ...>

# test1 is an ITERABLE.
# I is an ITERATOR.


# ============================================================
# 6. USING next() TO GET VALUES
# ============================================================

test1 = [1, 2, 3, 4]

I = iter(test1)

print(next(I))
print(next(I))
print(next(I))
print(next(I))

# OUTPUT:
# 1
# 2
# 3
# 4


# NEXT CALL:

# print(next(I))

# OUTPUT:
# StopIteration
#
# WHY?
# There are no more elements to retrieve.
#
# StopIteration tells Python that the iterator is exhausted.


# IMPORTANT:
# next(I) is the normal way to retrieve the next item.
#
# I.__next__() is the direct special-method equivalent.
#
# Prefer next(I) in everyday code.


# ============================================================
# 7. YOUR MISTAKES — EXPLAINED AND CORRECTED
# ============================================================

# MISTAKE 1: readline() ON A LIST ITERATOR
# ------------------------------------------------------------

# YOUR CODE:
#
# test1 = [1, 2, 3, 4]
# I = iter(test1)
# I.readline()

# ERROR:
# AttributeError:
# 'list_iterator' object has no attribute 'readline'

# WHY?
# readline() belongs to file objects.
# A list iterator does not provide readline().

# CORRECT:

I = iter(test1)

print(next(I))

# OUTPUT:
# 1


# MISTAKE 2: WRONG SPECIAL METHOD NAME
# ------------------------------------------------------------

# YOUR CODE:
#
# I.__nextline__()

# ERROR:
# AttributeError

# WHY?
# Python iterator objects use __next__().
# There is no standard __nextline__() method.

# CORRECT:

print(next(I))

# Or:

print(I.__next__())


# MISTAKE 3: MISSING QUOTES IN FILE NAME
# ------------------------------------------------------------

# YOUR CODE:
#
# f = open(testing.py)

# ERROR:
# NameError: name 'testing' is not defined

# WHY?
# Python thinks testing is a variable.
# But you want to provide a filename as a string.

# CORRECT:

f = open("testing.py", encoding="utf-8")

# Filenames should normally be supplied as strings.
# UTF-8 ==> Unicode transformation format 8.
# 8 bits per byte, 1 to 4 bytes per character.

# MISTAKE 4: CONFUSING ITERABLE WITH ITERATOR
# ------------------------------------------------------------

test2 = [1, 2, 3]

print(iter(test2) is test2)

# OUTPUT:
# False

# WHY?
# test2 is a LIST (iterable).
# iter(test2) creates a separate LIST ITERATOR.

# A list is not itself an iterator.


# ============================================================
# 8. ITERABLE VS ITERATOR IDENTITY CHECKING
# ============================================================

# EXAMPLE 1: LIST

test2 = [1, 2, 3]

print(iter(test2) is test2)

# OUTPUT:
# False


# EXAMPLE 2: RANGE

R = range(5)

print(iter(R) is R)

# OUTPUT:
# False

# range is iterable.
# iter(R) produces a range_iterator.


# EXAMPLE 3: FILE

f = open("testing.py", encoding="utf-8")

print(iter(f) is f)

# OUTPUT:
# True

# WHY?
# A file object is both:
# - Iterable
# - Iterator

# iter(f) returns the same file object.


# CLEAN UP:
f.close()


# ============================================================
# 9. DICTIONARY ITERATION
# ============================================================

Dic = {
    "a": 1,
    "b": 2
}


# A. ITERATE THROUGH KEYS

for key in Dic:
    print(key)

# OUTPUT:
# a
# b

# By default, dictionary iteration returns keys.


# B. ITERATE THROUGH VALUES

for value in Dic.values():
    print(value)

# OUTPUT:
# 1
# 2


# C. ITERATE THROUGH KEYS EXPLICITLY

for key in Dic.keys():
    print(key)

# OUTPUT:
# a
# b


# D. ITERATE THROUGH KEY-VALUE PAIRS

for key, value in Dic.items():
    print(key, value)

# OUTPUT:
# a 1
# b 2


# ============================================================
# 10. DICTIONARY ITERATOR USING next()
# ============================================================

Dic = {
    "a": 1,
    "b": 2
}

I = iter(Dic)

print(next(I))
print(next(I))

# OUTPUT:
# a
# b

# NEXT CALL:
#
# next(I)
#
# Raises StopIteration because all keys were consumed.


# ITERATE THROUGH VALUES:

I = iter(Dic.values())

print(next(I))
print(next(I))

# OUTPUT:
# 1
# 2


# ITERATE THROUGH ITEMS:

I = iter(Dic.items())

print(next(I))
print(next(I))

# OUTPUT:
# ('a', 1)
# ('b', 2)


# ============================================================
# 11. ITERABLE AND ITERATOR CHECKER
# ============================================================

# Common Python objects:

my_list = [1, 2, 3]
my_tuple = (1, 2, 3)
my_dict = {"a": 1, "b": 2}
my_set = {1, 2, 3}
my_range = range(5)

my_file = open("testing.py", encoding="utf-8")


# ITERABLE CHECK:

print(iter(my_list) is my_list)
print(iter(my_tuple) is my_tuple)
print(iter(my_dict) is my_dict)
print(iter(my_set) is my_set)
print(iter(my_range) is my_range)
print(iter(my_file) is my_file)

# OUTPUT:
#
# False
# False
# False
# False
# False
# True


# IMPORTANT:
# False does NOT mean the object is not iterable.
#
# It means iter() returns a different object.
#
# The file is an exception because it is also an iterator.


# CLOSE FILE:

my_file.close()


# ============================================================
# 12. CORRECT WAY TO CHECK ITERABLE OR ITERATOR
# ============================================================

# USING iter() AND next():

from collections.abc import Iterable, Iterator

my_list = [1, 2, 3]
my_iterator = iter(my_list)

print(isinstance(my_list, Iterable))
print(isinstance(my_list, Iterator))

print(isinstance(my_iterator, Iterable))
print(isinstance(my_iterator, Iterator))

# OUTPUT:
#
# True
# False
# True
# True


# EXPLANATION:
#
# LIST:
# Iterable = True
# Iterator = False
#
# LIST ITERATOR:
# Iterable = True
# Iterator = True

numbers = [10, 20, 30]

# ============================================================

# 1. ITERABLE
# A list containing multiple values
print(numbers)

# 2. ITERATOR
# Produces values one at a time
my_iterator = iter(numbers)

print(next(my_iterator))  # 10
print(next(my_iterator))  # 20
print(next(my_iterator))  # 30

# 3. ITERATION
# Accessing values one by one using a loop
for number in numbers:
    print(number)

# ============================================================
# 13. HOW FOR LOOPS WORK BEHIND THE SCENES
# ============================================================

numbers = [10, 20, 30]

# NORMAL FOR LOOP:

for number in numbers:
    print(number)

# OUTPUT:
# 10
# 20
# 30


# WHAT PYTHON DOES INTERNALLY:

numbers = [10, 20, 30]

I = iter(numbers)

while True:

    try:
        number = next(I)
        print(number)

    except StopIteration:
        break

# OUTPUT:
# 10
# 20
# 30


# EXPLANATION:
#
# STEP 1:
# iter(numbers)
# Creates an iterator.
#
# STEP 2:
# next(I)
# Retrieves the next element.
#
# STEP 3:
# print(number)
# Processes the element.
#
# STEP 4:
# Repeats until StopIteration.
#
# STEP 5:
# break stops the WHILE loop.


# ============================================================
# 14. COMPLETE CONCEPT SUMMARY
# ============================================================

# ITERABLE:
# An object that can produce an iterator.
#
# Examples:
# list, tuple, string, dictionary, set, range, file.


# ITERATOR:
# An object that produces values one at a time.
#
# Examples:
# list_iterator, tuple_iterator,
# dict_keyiterator, range_iterator, file object.


# iter():
# Gets an iterator from an iterable.


# next():
# Gets the next item from an iterator.


# __iter__():
# Special method used to obtain an iterator.


# __next__():
# Special method used to retrieve the next item.


# StopIteration:
# Signals that an iterator has no more items.


# readline():
# Reads one line from a file.
# It is not a general iterator method.


# ============================================================
# 15. BEST WAY ADVICE
# ============================================================

# 1. Prefer next(I) instead of I.__next__().
#
# 2. Prefer with open(...) instead of open(...) alone.
#
# 3. Use for loops for normal iteration.
#
# 4. Learn iter() and next() to understand
#    what happens internally.
#
# 5. Do not confuse an iterable with an iterator.
#
# 6. Remember that iter(list) creates a new iterator.
#
# 7. Remember that file objects are both iterable
#    and iterators.
#
# 8. StopIteration is normal iterator behavior,
#    not necessarily a programming error.
#
# 9. Use collections.abc to check Iterable and Iterator.
#
# 10. Avoid manually implementing iteration when
#     a normal for loop already solves the problem.


# ============================================================
# 16. YOUR NEXT PRACTICE TASKS
# ============================================================

# TASK 1: ITERABLE VS ITERATOR
#
# Create:
# numbers = [5, 10, 15, 20]
#
# Requirements:
# 1. Create an iterator using iter().
# 2. Print the first item using next().
# 3. Print the second item using next().
# 4. Print the third item using next().
# 5. Print the fourth item using next().
# 6. Explain what happens when you call next() again.
# ===
numbers = [10, 20, 30, 40]

I = iter(numbers)

print(next(I))  # 10
print(next(I))  # 20
print(next(I))  # 30
print(next(I))  # 40

print(next(I))  # StopIteration
# StopIteration works because no more values are available.
# ===

# TASK 2: BUILD YOUR OWN FOR LOOP
#
# numbers = [10, 20, 30, 40]
#
# Requirements:
# 1. Use iter() to create an iterator.
# 2. Use while True.
# 3. Use next() to retrieve values.
# 4. Use try and except StopIteration.
# 5. Print every number.
#
# Goal:
# Reproduce the basic behavior of a FOR loop.
# ===
numbers = [10, 20, 30, 40]

I = iter(numbers)

while True:
    try:
        number = next(I)
        print(number)

    except StopIteration:
        break
# ===

# TASK 3: DICTIONARY ITERATION
#
# student = {
#     "name": "John",
#     "age": 20,
#     "course": "Python"
# }
#
# Requirements:
# 1. Print all keys.
# 2. Print all values.
# 3. Print all key-value pairs.
# 4. Create an iterator from student.items().
# 5. Retrieve items using next().
# ===
student = {
    "name": "John",
    "age": 20,
    "course": "Python"
}

# 1. Print all keys
for key in student.keys():
    print(key)

# 2. Print all values
for value in student.values():
    print(value)

# 3. Print all key-value pairs
for key, value in student.items():
    print(key, value)

# 4. Create an iterator
student_it = iter(student.items())

# 5. Retrieve items using next()
print(next(student_it))
print(next(student_it))
print(next(student_it))
# ===

# TASK 4: FILE ITERATION
#
# Requirements:
# 1. Open testing.py using with.
# 2. Create an iterator from the file.
# 3. Read the first line using next().
# 4. Read the second line using next().
# 5. Continue reading using a for loop.
# 6. Explain why the for loop does not start again
#    from the first line.
# ===
with open("testing.py", "r", encoding="UTF-8") as file:

    # 1. Create an iterator
    file_it = iter(file)

    # 2. Read the first line
    print(next(file_it), end="")

    # 3. Read the second line
    print(next(file_it), end="")

    # 4. Continue reading using for loop
    for line in file_it:
        print(line, end="")
# ===

# ============================================================
# END OF LESSON
# ============================================================
