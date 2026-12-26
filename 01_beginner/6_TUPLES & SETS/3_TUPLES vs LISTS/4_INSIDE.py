# ==========================================
# TASK 9: MODIFY DATA INSIDE A TUPLE
# Topic: Nested Mutable Objects
# ==========================================


# STEP 1: Create a tuple containing a list

data = ("Python", [10, 20, 30], "SQL")

print("Original Tuple:", data)


# STEP 2: Access the inner list

inner_list = data[1]

print("Inner List:", inner_list)


# STEP 3: Add 40 to the inner list

data[1].append(40)

print("After Adding 40:", data)


# STEP 4: Change 20 to 99

data[1][1] = 99

print("After Updating 20:", data)


# STEP 5: Print the complete tuple

print("\nFinal Tuple:", data)


# STEP 6: Check the data types

print("Outer Type:", type(data))
print("Inner Type:", type(data[1]))


# ==========================================
# EXPECTED OUTPUT
# ==========================================

# Original Tuple: ('Python', [10, 20, 30], 'SQL')
# Inner List: [10, 20, 30]
# After Adding 40: ('Python', [10, 20, 30, 40], 'SQL')
# After Updating 20: ('Python', [10, 99, 30, 40], 'SQL')
#
# Final Tuple: ('Python', [10, 99, 30, 40], 'SQL')
# Outer Type: <class 'tuple'>
# Inner Type: <class 'list'>


# ==========================================
# WHY IS THIS MODIFICATION ALLOWED?
# ==========================================

# The tuple itself is immutable.
# Its elements cannot be replaced or reassigned.
#
# However, the second element is a list.
# Lists are mutable, so their contents can change.
#
# We modify the list, not the tuple structure.