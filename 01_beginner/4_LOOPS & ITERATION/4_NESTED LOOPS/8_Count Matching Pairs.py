# ============================================================
# TASK 10: COUNT MATCHING PAIRS
# Topic: Nested loops + if condition + counters
# ============================================================


# STEP 1: CREATE TWO LISTS

list1 = [1, 2, 3]
list2 = [2, 3, 4]


# STEP 2: INITIALIZE COUNTERS

match = 0


# STEP 3: COMPARE EVERY VALUE

for i in range(len(list1)):

    for j in range(len(list2)):

        # Compare actual list values.
        if list1[i] == list2[j]:

            match += 1

            # Display the matching value.
            print("Matching value:", list1[i])


# STEP 4: DISPLAY TOTAL MATCHES

print("Total matches:", match)


# ============================================================
# EXPECTED OUTPUT:
# ============================================================

# Matching value: 2
# Matching value: 3
# Total matches: 2


# ============================================================
# UNDERSTANDING THE CODE
# ============================================================

# LIST 1:
# Index 0 -> 1
# Index 1 -> 2
# Index 2 -> 3
#
# LIST 2:
# Index 0 -> 2
# Index 1 -> 3
# Index 2 -> 4
#
#
# WHAT DOES THE OUTER LOOP DO?
#
# for i in range(len(list1)):
#
# It selects each value from list1.
#
#
# WHAT DOES THE INNER LOOP DO?
#
# for j in range(len(list2)):
#
# It compares the selected list1 value
# against every value in list2.
#
#
# COMPARISON TABLE:
#
# list1[i]    list2[j]    Match?
# --------------------------------
#    1           2        No
#    1           3        No
#    1           4        No
#    2           2        Yes
#    2           3        No
#    2           4        No
#    3           2        No
#    3           3        Yes
#    3           4        No
#
# Total comparisons = 3 * 3 = 9
# Total matching values = 2


# ============================================================
# UNDERSTANDING THE COUNTER
# ============================================================

match = 0

# When a matching value is found:
match += 1

# First match:
# match = 0 + 1 = 1
#
# Second match:
# match = 1 + 1 = 2
#
# Final result:
# match = 2


# ============================================================
# MISTAKES SECTION
# ============================================================

# MISTAKE 1: COMPARING INDEXES INSTEAD OF VALUES

# YOUR CODE:
#
# if i == j:
#     match += 1
#     total += 1
#
# WHY IS THIS WRONG?
#
# i and j represent list positions.
# They do not represent the actual numbers.
#
# For example:
#
# i = 0, j = 0
# list1[0] = 1
# list2[0] = 2
#
# i == j is True.
# But 1 == 2 is False.
#
# Therefore, your code counts matching positions,
# not matching values.
#
# CORRECTED:
#
# if list1[i] == list2[j]:
#     match += 1


# MISTAKE 2: USING TWO COUNTERS FOR THE SAME RESULT

# YOUR CODE:
#
# match = 0
# total = 0
#
# if i == j:
#     match += 1
#     total += 1
#
# WHY?
# Both counters increase together.
# They produce the same result.
#
# CORRECTED:
#
# match = 0
#
# if list1[i] == list2[j]:
#     match += 1
#
# One counter is sufficient.


# MISTAKE 3: NOT DISPLAYING THE MATCHING VALUES
#
# The original task asks for the number of matches.
# Printing each matching value is optional,
# but useful for understanding and debugging.
#
# Example:
# print("Matching value:", list1[i])
#
# This displays which value was found.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Remember these three concepts:
#
# 1. INDEX:
#    i and j identify positions.
#
# 2. VALUE:
#    list1[i] and list2[j] retrieve actual numbers.
#
# 3. COUNTER:
#    match += 1 counts each successful comparison.
#
# IMPORTANT:
#
# i == j
# Compares positions.
#
# list1[i] == list2[j]
# Compares actual values.
#
# For this task, always compare the actual values.


# ============================================================
# ONE NEW PRACTICE TASK
# ============================================================

# TASK 11: COUNT MATCHING NAMES
#
# Topic: Nested loops + strings + if + counter
#
# Set:
#
# list1 = ["Ali", "Sara", "Ahmed", "Usman"]
# list2 = ["Sara", "Usman", "Ayesha"]
#
# REQUIREMENTS:
#
# 1. Use nested loops.
# 2. Compare every name in list1 with every name in list2.
# 3. Use an if condition to identify matching names.
# 4. Count the matching values.
# 5. Print each matching name.
# 6. Print the total number of matches.
#
# EXPECTED OUTPUT:
#
# Matching name: Sara
# Matching name: Usman
# Total matches: 2
#
# HINT:
#
# if list1[i] == list2[j]:
#
# Use one counter:
# match += 1
#
# Complete the task yourself.
# ============================================================


# ============================================================
# TASK 11: COUNT MATCHING NAMES
# Topic: Nested loops + strings + if + counter
# ============================================================

# 1. DATA
list1 = ["Ali", "Sara", "Ahmed", "Usman"]
list2 = ["Sara", "Usman", "Ayesha"]

# 2. INITIALIZE COUNTER
match = 0

# 3. COMPARE EVERY NAME
for i in range(len(list1)):

    for j in range(len(list2)):

        # Check whether both names are equal.
        if list1[i] == list2[j]:

            # Increase the counter.
            match += 1

            # Print the matching name.
            print(f"Matching name: {list1[i]}")

# 4. DISPLAY TOTAL MATCHES
print(f"Total matches: {match}")
