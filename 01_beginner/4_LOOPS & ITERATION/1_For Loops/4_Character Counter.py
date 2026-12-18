# ============================================================
# TASK 05: ITERATING THROUGH A STRING
# Topic: for loop + String iteration + len()
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Set:
#     word = "Python"
#
# Requirements:
# - Use a for loop to iterate through the string.
# - Print each character on a separate line.
# - Count the total number of characters.
# - Use len() to find the string length.
#
# Expected output:
#
# P
# y
# t
# h
# o
# n
# Total characters: 6


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

word = "Python"

for ch in word:
    print(ch)


# 3. OUTPUT OF YOUR ORIGINAL CODE
# ------------------------------------------------------------

# P
# y
# t
# h
# o
# n


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# GOOD NEWS:
# Your original code has NO syntax mistakes.
# Your original code has NO logical mistakes.
#
# What you did correctly:
#
# 1. Assigned "Python" to word.
# 2. Used a for loop to iterate through the string.
# 3. Used ch to represent each character.
# 4. Used print(ch) to display each character separately.
#
# MISSING REQUIREMENT:
#
# You did not calculate or print the total character count.
#
# Correction:
#     print("Total characters:", len(word))
#
# Explanation:
#     len() returns the number of characters in a string.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

word = "Python"

for ch in word:
    print(ch)

print("Total characters:", len(word))


# 6. CORRECT OUTPUT
# ------------------------------------------------------------

# P
# y
# t
# h
# o
# n
# Total characters: 6


# 7. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Given:
#     word = "Python"
#
# Loop:
#     for ch in word:
#         print(ch)
#
# Iterations:
#
#     First iteration  -> P
#     Second iteration -> y
#     Third iteration  -> t
#     Fourth iteration -> h
#     Fifth iteration  -> o
#     Sixth iteration  -> n
#
# After the loop:
#
#     len(word)
#     len("Python")
#     = 6
#
# Final output:
#     Total characters: 6


# 8. UNDERSTAND len()
# ------------------------------------------------------------

# len() calculates the length of an object.
#
# Examples:
#
# len("Python")       -> 6
# len("Hello")        -> 5
# len("Data Science") -> 12
# len("12345")        -> 5
#
# IMPORTANT:
# Spaces also count as characters.
#
# Example:
# len("Hi there") -> 8


# 9. ALTERNATIVE APPROACH — MANUAL COUNTER
# ------------------------------------------------------------

word = "Python"
count = 0

for ch in word:
    print(ch)
    count += 1

print("Total characters:", count)


# Explanation:
#
# count = 0
#     Starts counting from zero.
#
# count += 1
#     Adds one for every character.
#
# After six iterations:
#     count = 6
#
# This approach teaches you how to count
# items manually using a loop.


# 10. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Use for loops to iterate through strings.
#
# 2. Use meaningful variable names.
#    ch = character (acceptable for short loops).
#
# 3. Use len() when you only need the total length.
#
# 4. Use a manual counter when you want to practise
#    counting with loops.
#
# 5. Keep the final print statement outside the loop.
#    Otherwise, the total may print repeatedly.
#
# BEST PRACTICE:
#
# for ch in word:
#     print(ch)
#
# print("Total characters:", len(word))
#
# Simple, readable and efficient.


# ============================================================
# FINAL RESULT
# ============================================================
#
# Your original code:
# - Correct string iteration.
# - Correct character printing.
# - Missing total character count.
#
# Corrected version:
# - Prints all six characters.
# - Calculates the total using len().
#
# Status: Successfully completed after adding len().
#
# KEY LESSONS:
# for ch in word -> Iterates through each character.
# len(word)      -> Returns the total character count.
# count += 1     -> Manually increments a counter.
# ============================================================