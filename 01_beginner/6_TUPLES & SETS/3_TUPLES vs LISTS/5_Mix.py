# Task 10: Build a Data Structure Comparison
# Topic: Mixed collection analysis
#
# Set:
# student_list = ["Ali", 20, "Python"]
# student_tuple = ("Ali", 20, "Python")
#
# Requirements:
# 1. Print the type of both collections.
# 2. Print their lengths.
# 3. Check whether "Ali" exists in both.
# 4. Compare their values using ==.
# 5. Check whether both objects are the same using is.
# 6. Explain the difference between == and is.
#
# Expected output:
# <class 'list'>
# <class 'tuple'>
# 3
# 3
# True
# True
# False
# False
#
# Note:
# == compares values.
# is checks object identity


# ============================================================

student_list = ["Ali", 20, "Python"]
student_tuple = ("Ali", 20, "Python")

# 1. Print the types
print(type(student_list))
print(type(student_tuple))

# 2. Print their lengths
print(len(student_list))
print(len(student_tuple))

# 3. Check whether "Ali" exists in both collections
print("Ali" in student_list)
print("Ali" in student_tuple)

# 4. Compare their values
print(student_list == student_tuple)

# 5. Check whether both are the same object
print(student_list is student_tuple)
