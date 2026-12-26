# ============================================================
# 1. BASIC LIST SLICING
# ============================================================

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

# Select the first three elements.
print("First three:", fruits[:3])

# OUTPUT:
# First three: ['Apple', 'Banana', 'Mango']


# Select elements from index 2 to the end.
print("From index 2:", fruits[2:])

# OUTPUT:
# From index 2: ['Mango', 'Orange', 'Grapes']


# ============================================================
# 2. COPYING A LIST
# ============================================================

original = [10, 20, 30, 40, 50]

copied = original.copy()

print("Original:", original)
print("Copied:", copied)

# OUTPUT:
# Original: [10, 20, 30, 40, 50]
# Copied: [10, 20, 30, 40, 50]


# Modify the copied list.
copied[0] = 100

print("Modified copy:", copied)
print("Original:", original)

# OUTPUT:
# Modified copy: [100, 20, 30, 40, 50]
# Original: [10, 20, 30, 40, 50]

# copy() creates a separate outer list.


# ============================================================
# 3. STEP SLICING
# ============================================================

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Select every second element.
print(numbers[::2])

# OUTPUT:
# [1, 3, 5, 7, 9]


# ============================================================
# 4. REVERSE A LIST USING SLICING
# ============================================================

letters = ["A", "B", "C", "D", "E"]

print(letters[::-1])

# OUTPUT:
# ['E', 'D', 'C', 'B', 'A']


# ============================================================
# 5. START, STOP AND STEP
# ============================================================

numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(numbers[1:6:2])

# OUTPUT:
# [20, 40, 60]

# Start: index 1
# Stop: index 6 (excluded)
# Step: 2


# ============================================================
# 6. SLICE ASSIGNMENT — REPLACE ELEMENTS
# ============================================================

numbers = [10, 20, 30, 40, 50]

numbers[1:3] = [200, 300]

print(numbers)

# OUTPUT:
# [10, 200, 300, 40, 50]

# Replace indexes 1 and 2 with two new values.


# ============================================================
# 7. SLICE ASSIGNMENT — DELETE ELEMENTS
# ============================================================

fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

fruits[:2] = []

print(fruits)

# OUTPUT:
# ['Mango', 'Orange', 'Grapes']

# Remove the first two elements.


# ============================================================
# 8. STEP SLICING WITH SUBJECTS
# ============================================================

subjects = [
    "Python",
    "Math",
    "English",
    "Statistics",
    "Computer",
    "Physics"
]

print(subjects[::2])

# OUTPUT:
# ['Python', 'English', 'Computer']


# ============================================================
# 9. LIST LENGTH
# ============================================================

numbers = [10, 20, 30, 40, 50, 60]

print(len(numbers))

# OUTPUT:
# 6


# ============================================================
# 10. CHAINED SLICING
# ============================================================

print(numbers[:3])

# OUTPUT:
# [10, 20, 30]

print(numbers[3:])

# OUTPUT:
# [40, 50, 60]


# Apply another slice to the result of the first slice.
print(numbers[:3][3:])

# OUTPUT:
# []

print(len(numbers[:3][3:]))

# OUTPUT:
# 0