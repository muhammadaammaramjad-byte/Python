# ============================================================
# TASK: REVERSE A STRING USING A LOOP
# Topic: for loop + strings + concatenation
# ============================================================

# 1. ORIGINAL STRING
import string


input_str = "Python"

# 2. INITIALIZE EMPTY STRING
input_rev = ""

# 3. LOOP THROUGH EACH CHARACTER
for char in input_str:

    # 4. ADD EACH CHARACTER TO THE BEGINNING
    input_rev = char + input_rev

# 5. DISPLAY FINAL RESULT
print(f"Original string: {input_str}")
print(f"Reversed string: {input_rev}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Original string: Python
# Reversed string: nohtyP


# ============================================================
# 6. YOUR ORIGINAL CODE
# ============================================================

input_str = "Python"
input_rev = ""

for char in input_str:
    re_m = char + input_rev

print(re_m)

# YOUR OUTPUT:
#
# n


# ============================================================
# 7. MISTAKES EXPLAINED & CORRECTED
# ============================================================

# MISTAKE 1: WRONG VARIABLE

# Your code:
re_m = char + input_rev

# Problem:
# You created a separate variable called re_m.
# You never updated input_rev.
#
# Correction:
input_rev = char + input_rev

# Why?
# Every new character must be added to the
# beginning of the previously reversed string.


# MISTAKE 2: NOT UPDATING THE ACCUMULATOR

# Your code:
input_rev = ""

# This initialization is CORRECT!
#
# But inside the loop, you must keep updating it.

# Correct:
input_rev = char + input_rev


# MISTAKE 3: UNDERSTAND VARIABLE UPDATES

# Suppose:
input_str = "Cat"
input_rev = ""

# Iteration 1:
char = "C"
input_rev = "C" + ""
# Result: "C"

# Iteration 2:
char = "a"
input_rev = "a" + "C"
# Result: "aC"

# Iteration 3:
char = "t"
input_rev = "t" + "aC"
# Result: "taC"


# ============================================================
# 8. STEP-BY-STEP EXECUTION
# ============================================================

# Original string: Python

# Character    Reversed string
# ----------------------------
# P            P
# y            yP
# t            tyP
# h            htyP
# o            ohtyP
# n            nohtyP

# Final result:
# nohtyP


# ============================================================
# 9. BEST WAY ADVICE
# ============================================================

# Understand these three concepts:

# A. STRING INITIALIZATION
reversed_text = ""

# B. STRING CONCATENATION
reversed_text = char + reversed_text

# C. ACCUMULATOR UPDATE
# Keep updating the same variable
# during every loop iteration.

# IMPORTANT:
#
# char + reversed_text
# Adds the character at the beginning.
#
# reversed_text + char
# Adds the character at the end.


# ============================================================
# 10. ALTERNATIVE METHOD (FOR COMPARISON)
# ============================================================

# Python slicing can reverse a string directly.

text = "Python"

print(text[::-1])

# Output:
# nohtyP

# Note:
# This is a shortcut.
# Your main practice should be the for-loop method.


# ============================================================
# 11. NEW PRACTICE TASK
# TASK: COUNT VOWELS IN A STRING
# Topic: for loop + if + counting
# ============================================================

# DATA:
text = "programming"

# REQUIREMENTS:
#
# 1. Initialize count = 0.
# 2. Use a for loop to visit each character.
# 3. Check whether the character is a vowel.
# 4. Use if to check: a, e, i, o, u.
# 5. Increase count by 1 for every vowel.
# 6. Print the final vowel count AFTER the loop.
#
# EXPECTED OUTPUT:
#
# Text: programming
# Total vowels: 3
#
# YOUR CHALLENGE:
# Write the solution yourself.
# Don't use count() or other shortcuts.
# ============================================================


# TASK: VOWEL COUNTER
# Topic: for + if + counter

text = "programming"
count = 0
vowels = "aeiou"

for char in text:

    if char in vowels:
        count += 1

print("Text:", text)
print("Total vowels:", count)


# ============================================================
# TASK: VOWEL AND CONSONANT COUNTER
# Topic: for + if / elif + counters

# DATA:
text = "programming"

# REQUIREMENTS:
#
# 1. Initialize:
#    vowel_count = 0
#    consonant_count = 0
#
# 2. Create vowels = "aeiou".
#
# 3. Use a for loop.
#
# 4. If character is a vowel:
#    Increase vowel_count by 1.
#
# 5. Else if character is an alphabet letter:
#    Increase consonant_count by 1.
#
# 6. Print both final counts AFTER the loop.
#
# EXPECTED OUTPUT:
#
# Text: programming
# Total vowels: 3
# Total consonants: 8
#
# YOUR CHALLENGE:
# Use only for + if / elif.
# Don't use count(), sum() or shortcuts.

# ============================================================

# TASK: VOWEL AND CONSONANT COUNTER
# Topic: for + if / elif + counters

# DATA
text = "programming"

# Initialize counters
vowel_count = 0
consonant_count = 0

# Define vowels
vowels = "aeiou"

# Check every character
for char in text:

    if char in vowels:
        vowel_count += 1

    elif char.isalpha():
        consonant_count += 1

# Display final results
print(f"Text: {text}")
print(f"Total vowels: {vowel_count}")
print(f"Total consonants: {consonant_count}")
# ============================================================
# Different

text = "programming"
#text[start : stop : step]

reversed_text = text[::-1]
print(f"Original text: {text}")
print(f"Reversed text: {reversed_text}")

# Output:
# Original text: programming
# Reversed text: gnimmargorp