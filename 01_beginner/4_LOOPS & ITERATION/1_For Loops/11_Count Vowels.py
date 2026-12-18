
# ==================================================
# TASK 13: COUNT VOWELS
# Topic: String + for loop + if condition
# ==================================================


# 1. ORIGINAL CODE

word = "programming"

for ch in word:
    print(ch)

Vowels = "a", "e", "i", "o", " u"

total = 0

for num, vo in enumerate(Vowels):
    print(f"{num}. {vo}")
    total_values = vo.values()


# ==================================================
# 2. MISTAKES SECTION
# ==================================================

# Mistake 1: Unexpected indentation.
#
# Incorrect:
#  word = "programming"
#
# Problem:
# You added an unnecessary space before word.
#
# Correction:
# word = "programming"
#
# Advice:
# Do not add indentation unless you are inside
# a function, loop, condition, or another block.


# Mistake 2: Defining vowels without quotation marks.
#
# Incorrect:
# Vowels = a, e, i, o, u
#
# Error:
# NameError
#
# Problem:
# Python treats a, e, i, o, u as variable names.
#
# Correction:
# vowels = "aeiou"
#
# Remember:
# Text must be enclosed in quotation marks.


# Mistake 3: Incorrect quotation marks.
#
# Incorrect:
# Vowels = "a", 'e", "i"
#
# Error:
# SyntaxError
#
# Problem:
# You started a string with a single quote
# but ended it with a double quote.
#
# Correction:
# vowels = "aeiou"


# Mistake 4: Unnecessary space before u.
#
# Original:
# Vowels = "a", "e", "i", "o", " u"
#
# Problem:
# " u" contains a leading space.
#
# Correction:
# vowels = "aeiou"


# Mistake 5: Using enumerate() unnecessarily.
#
# Original:
# for num, vo in enumerate(Vowels):
#
# Problem:
# You only need to check whether each character
# is a vowel. You do not need its number.
#
# Correction:
# for ch in word:


# Mistake 6: Using .values() on a string.
#
# Incorrect:
# total_values = vo.values()
#
# Error:
# AttributeError: 'str' object has no attribute 'values'
#
# Problem:
# .values() belongs to dictionaries.
# vo is a string.
#
# Correction:
# Use an if condition to check each character.


# ==================================================
# 3. POLISHED VERSION (BEST)
# Using for loop + if condition
# ==================================================

word = "programming"
vowels = "aeiou"

total = 0

for ch in word:
    if ch in vowels:
        total += 1

print(f"Total vowels: {total}")


# Expected Output:
#
# Total vowels: 3


# ==================================================
# 4. UNDERSTANDING THE CODE
# ==================================================

# word = "programming"
# Stores the word.
#
# vowels = "aeiou"
# Stores all five vowels.
#
# total = 0
# Starts the vowel counter at zero.
#
# for ch in word:
# Checks every character individually.
#
# if ch in vowels:
# Checks whether the current character
# exists inside the vowels string.
#
# total += 1
# Increases the counter when a vowel is found.
#
# print(total)
# Displays the final vowel count.


# ==================================================
# 5. STEP-BY-STEP LOOP ANALYSIS
# ==================================================

# Character     Is vowel?     Total
# ---------------------------------
# p             No            0
# r             No            0
# o             Yes           1
# g             No            1
# r             No            1
# a             Yes           2
# m             No            2
# m             No            2
# i             Yes           3
# n             No            3
# g             No            3
#
# Final total = 3


# ==================================================
# 6. ALTERNATIVE METHOD
# Using a list of vowels
# ==================================================

word = "programming"
vowels = ["a", "e", "i", "o", "u"]

total = 0

for ch in word:
    if ch in vowels:
        total += 1

print(f"Total vowels: {total}")


# Output:
# Total vowels: 3


# ==================================================
# 7. BONUS: HANDLE UPPERCASE LETTERS
# ==================================================

word = "PrOgrAmmIng"

vowels = "aeiou"
total = 0

for ch in word.lower():
    if ch in vowels:
        total += 1

print(f"Total vowels: {total}")


# Output:
# Total vowels: 3


# ==================================================
# 8. IMPORTANT CONCEPTS
# ==================================================

# for ch in word  = Iterates through characters.
# vowels          = Stores vowel characters.
# ch in vowels    = Membership check.
# if              = Checks a condition.
# total += 1      = Counts matching characters.
# .lower()        = Converts text to lowercase.
# enumerate()     = Provides index + item.
# .values()       = Gets values from a dictionary.


# ==================================================
# 9. BEST WAY ADVICE
# ==================================================

# 1. Use meaningful variable names.
# 2. Use "aeiou" to store vowels.
# 3. Use "for ch in word" to inspect characters.
# 4. Use "if ch in vowels" to check membership.
# 5. Use += 1 to count matching characters.
# 6. Use .lower() to handle uppercase letters.
# 7. Do not use enumerate() when numbering is unnecessary.
# 8. Do not use dictionary methods on strings.


# ==================================================
# 10. FINAL CHALLENGE
# ==================================================

# Task 14: Count Consonants
#
# Set:
# word = "programming"
#
# Requirements:
# 1. Use a for loop.
# 2. Use an if condition.
# 3. Count consonants only.
# 4. Ignore vowels.
#
# Expected Output:
#
# Total consonants: 8
#
# Rules:
# - Use vowels = "aeiou".
# - Use if ch not in vowels.
# - Use += 1.
# - Do not use count().
# Task 14: Count Consonants

word = "programming"

total = 0
vowels = "aeiou"

for ch in word:
    if ch not in vowels:
        total += 1

print("Total consonants:", total)

# ==================================================

# Total consonants: 8