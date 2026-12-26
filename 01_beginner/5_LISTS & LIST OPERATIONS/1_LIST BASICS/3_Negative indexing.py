
# ============================================================
# TASK 3: ACCESS ITEMS USING NEGATIVE INDEXING
# Topic: Lists + negative indexing
# ============================================================

# 1. CREATE A LIST
languages = ["Python", "Java", "C++", "JavaScript", "SQL"]

# 2. ACCESS THE LAST ITEM
print(languages[-1])

# 3. ACCESS THE SECOND-LAST ITEM
print(languages[-2])

# 4. ACCESS THE THIRD-LAST ITEM
print(languages[-3])


# ============================================================
# EXPECTED OUTPUT
# ============================================================
#
# SQL
# JavaScript
# C++
#
#
# ============================================================
# UNDERSTANDING NEGATIVE INDEXING
# ============================================================
#
# Negative indexing starts from -1.
# It moves from right to left.
#
# List:
# languages = ["Python", "Java", "C++", "JavaScript", "SQL"]
#
# Positive index:    0       1       2          3        4
# Negative index:   -5      -4      -3         -2       -1
# Value:           Python   Java    C++     JavaScript  SQL
#
#
# ============================================================
# INDEXING BREAKDOWN
# ============================================================
#
# languages[-1] -> SQL
# languages[-2] -> JavaScript
# languages[-3] -> C++
# languages[-4] -> Java
# languages[-5] -> Python
#
#
# ============================================================
# POSITIVE vs NEGATIVE INDEXING
# ============================================================
#
# Positive indexing:
# Starts at 0 from the left.
#
# Negative indexing:
# Starts at -1 from the right.
#
# Example:
#
# languages[0]  -> Python
# languages[-1] -> SQL
#
#
# ============================================================
# IMPORTANT CONCEPTS
# ============================================================
#
# 1. -1 accesses the last item.
# 2. -2 accesses the second-last item.
# 3. -3 accesses the third-last item.
# 4. Negative indexing does not start at 0.
#
#
# ============================================================
# MISTAKES TO AVOID
# ============================================================
#
# MISTAKE 1:
# Using languages[-0] to access the last item.
#
# CORRECTION:
# Use languages[-1].
#
# WHY?
# -0 is equal to 0 in Python.
# Therefore, languages[-0] accesses "Python".
#
# MISTAKE 2:
# Using an index outside the list.
#
# Example:
# languages[-6]
#
# RESULT:
# IndexError: list index out of range
#
# MISTAKE 3:
# Confusing positive and negative indexes.
#
# Positive: Left to right.
# Negative: Right to left.
#
#
# ============================================================
# BEST PRACTICE
# ============================================================
#
# Use negative indexing when you need items
# from the end of a list.
#
# languages[-1]  # Last item
# languages[-2]  # Second-last item
# languages[-3]  # Third-last item
#
#
# ============================================================
# EXTRA PRACTICE
# ============================================================
#
# Create:
#
# tools = ["Python", "Pandas", "NumPy",
#          "Matplotlib", "Scikit-learn"]
#
# Print:
# 1. Last item
# 2. Second-last item
# 3. Fourth-last item
#
# Try solving it yourself!
#
# ============================================================
