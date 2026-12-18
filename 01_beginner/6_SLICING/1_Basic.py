# ============================================================
# 1. CREATE A LIST
# ============================================================

numbers = [10, 20, 30, 40, 50, 60]


# ============================================================
# 2. BASIC SLICING
# Syntax: list[start:stop]
# The stop index is excluded.
# ============================================================

# Select elements from index 1 to index 3.
print(numbers[1:4])

# OUTPUT:
# [20, 30, 40]


# Select the first three elements.
print(numbers[:3])

# OUTPUT:
# [10, 20, 30]


# Select elements from index 2 to the end.
print(numbers[2:])

# OUTPUT:
# [30, 40, 50, 60]


# Select all elements.
print(numbers[:])

# OUTPUT:
# [10, 20, 30, 40, 50, 60]


# ============================================================
# 3. STEP SLICING
# Syntax: list[start:stop:step]
# ============================================================

# Select every second element.
print(numbers[::2])

# OUTPUT:
# [10, 30, 50]


# Reverse the list.
print(numbers[::-1])

# OUTPUT:
# [60, 50, 40, 30, 20, 10]


# Start at index 1, stop before index 5,
# and select every second element.
print(numbers[1:5:2])

# OUTPUT:
# [20, 40]


# ============================================================
# 4. SLICE ASSIGNMENT — REPLACE ELEMENTS
# ============================================================

numbers[1:3] = [200, 300]

print(numbers)

# OUTPUT:
# [10, 200, 300, 40, 50, 60]


# ============================================================
# 5. SLICE ASSIGNMENT — DELETE ELEMENTS
# ============================================================

numbers[:2] = []

print(numbers)

# OUTPUT:
# [300, 40, 50, 60]


# ============================================================
# 6. ANOTHER SLICING EXAMPLE
# ============================================================

numbers = [10, 20, 30, 40, 50, 60, 70]

print(numbers[1:4])

# OUTPUT:
# [20, 30, 40]