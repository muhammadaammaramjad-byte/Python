
# ============================================================
# TASK 7: COMBINE INDEXING AND LENGTH
# Topic: Positive Indexing + Negative Indexing + len()
# Difficulty: Beginner
# ============================================================

# REQUIREMENTS:
#
# 1. Print the first score.
# 2. Print the last score.
# 3. Print the total number of scores.
# 4. Access and print the middle two scores.


# ------------------------------------------------------------
# SOLUTION
# ------------------------------------------------------------

scores = [45, 67, 89, 92, 76, 55]

# 1. Access the first score.
print("First score:", scores[0])

# 2. Access the last score.
print("Last score:", scores[-1])

# 3. Find the total number of scores.
total_scores = len(scores)
print("Total scores:", total_scores)

# 4. Access the middle two scores.
print("Middle scores:", scores[2], scores[3])


# ------------------------------------------------------------
# EXPECTED OUTPUT
# ------------------------------------------------------------

# First score: 45
# Last score: 55
# Total scores: 6
# Middle scores: 89 92


# ------------------------------------------------------------
# UNDERSTANDING THE LIST INDEXES
# ------------------------------------------------------------

# List:
# scores = [45, 67, 89, 92, 76, 55]
#
# Positive indexes:
#
# Index:       0    1    2    3    4    5
# Value:      45   67   89   92   76   55
#
# Negative indexes:
#
# Index:      -6   -5   -4   -3   -2   -1
# Value:      45   67   89   92   76   55
#
# First score:
# scores[0]  -> 45
#
# Last score:
# scores[-1] -> 55
#
# Middle scores:
# scores[2]  -> 89
# scores[3]  -> 92


# ------------------------------------------------------------
# UNDERSTANDING len()
# ------------------------------------------------------------

# len() counts the total number of items in a list.
#
# total_scores = len(scores)
#
# Result:
# total_scores = 6
#
# Important:
# The list has 6 items, but its positive indexes
# go from 0 to 5.
#
# Last positive index:
# len(scores) - 1
#
# Example:
# scores[len(scores) - 1]  -> 55


# ------------------------------------------------------------
# UNDERSTANDING MIDDLE TWO SCORES
# ------------------------------------------------------------

# Because this list contains 6 items (an even number),
# there are two middle items.
#
# Their indexes are:
# 2 and 3
#
# Direct indexing:
#
# scores[2]  -> 89
# scores[3]  -> 92
#
# You can also use slicing:
#
# scores[2:4]
#
# Result:
# [89, 92]
#
# IMPORTANT:
# The ending index in a slice is excluded.
# Therefore, scores[2:4] includes indexes 2 and 3.


# ------------------------------------------------------------
# UNDERSTANDING YOUR ORIGINAL ATTEMPTS
# ------------------------------------------------------------

# 1. Correct:
#
# scores[0]
# Result: 45
#
# scores[-1]
# Result: 55
#
# len(scores)
# Result: 6
#
# These three attempts were completely correct!


# 2. Incorrect:
#
# scores[-3][2]
#
# Problem:
# scores[-3] returns the integer 92.
# You then tried to access index 2 inside that integer.
#
# Integers cannot be indexed like lists.
#
# Correction:
# scores[-3]
# Result: 92


# 3. Incorrect:
#
# scores[-3:2]
#
# Result:
# []
#
# Problem:
# This is a slice, not a way to combine two indexes.
# It starts at index -3 (position 3) and stops
# before index 2. The start is after the stop,
# so the result is empty.
#
# Correction:
# scores[2:4]
# Result: [89, 92]


# 4. Incorrect:
#
# scores[2][3]
#
# Problem:
# scores[2] returns the integer 89.
# You cannot access index 3 inside an integer.
#
# Correction:
# scores[2]
# Result: 89
#
# scores[3]
# Result: 92


# 5. Incorrect:
#
# scores[2, 3]
#
# Problem:
# This passes a tuple as the index.
# A normal Python list expects an integer or slice.
#
# Correction:
# scores[2], scores[3]
#
# Result:
# 89 92


# 6. Partially correct:
#
# scores[2:3]
#
# Result:
# [89]
#
# Problem:
# The ending index 3 is excluded.
# Therefore, only index 2 is included.
#
# Correction:
# scores[2:4]
# Result:
# [89, 92]


# ------------------------------------------------------------
# COMMON MISTAKES
# ------------------------------------------------------------

# Mistake 1: Forgetting that indexing starts at 0.
#
# scores[1] is 67, not the first score.
#
# Correct:
# scores[0]


# Mistake 2: Confusing indexing and slicing.
#
# scores[2]    -> 89
# scores[2:4]  -> [89, 92]
#
# Indexing returns one item.
# Slicing returns a list of items.


# Mistake 3: Forgetting that slice end is excluded.
#
# scores[2:3] -> [89]
# scores[2:4] -> [89, 92]


# Mistake 4: Trying to index an integer.
#
# scores[2][3]
#
# First, scores[2] returns 89.
# An integer is not a list.


# ------------------------------------------------------------
# BEST PRACTICE
# ------------------------------------------------------------

# Use:
#
# scores[0]                 # First item
# scores[-1]                # Last item
# len(scores)               # Number of items
# scores[2], scores[3]      # Two specific items
# scores[2:4]               # Two items as a new list
#
# Remember:
#
# Indexing  = Access an individual item.
# Slicing   = Extract a range of items.
# len()     = Count the number of items.


# ------------------------------------------------------------
# EXTRA PRACTICE
# ------------------------------------------------------------

# Create:
# temperatures = [18, 22, 25, 29, 31, 35, 38]
#
# REQUIREMENTS:
#
# 1. Print the first temperature.
# 2. Print the last temperature.
# 3. Find the total number of temperatures.
# 4. Print the middle temperature.
# 5. Print the middle three temperatures using slicing.
#
# HINT:
# There are 7 items, so there is only one middle item.
#
# Expected output:
#
# First temperature: 18
# Last temperature: 38
# Total temperatures: 7
# Middle temperature: 29
# Middle three temperatures: [25, 29, 31]
